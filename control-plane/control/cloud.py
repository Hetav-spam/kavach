"""Company servers on Oracle Cloud: one Ampere A1 VM per company, in its own compartment, with a reserved public IP
and an A record <slug>.<cell domain> in an OCI DNS zone.

Every call is a small idempotent step: `ensure_server` and `destroy` look at the provider ids saved so far (`refs`),
do the next missing step and return. The worker calls them again on its next tick until they report done, so a
crash or an Oracle "out of host capacity" in the middle never leaves a half-made server untracked.

Stopping a VM stops Oracle's compute billing; the boot volume (the company's data) is kept and still billed.
"""
from __future__ import annotations

import base64
import logging
from dataclasses import dataclass
from datetime import datetime
from typing import Protocol

from .config import Settings

log = logging.getLogger("control.cloud")
SHAPE = "VM.Standard.A1.Flex"


@dataclass(frozen=True)
class ServerSpec:
    company_id: str
    slug: str
    hostname: str
    ocpus: int
    memory_gb: int
    disk_gb: int
    user_data: str


class Cloud(Protocol):
    name: str

    def ensure_server(self, spec: ServerSpec, refs: dict) -> tuple[dict, bool, str]:
        """Do the next step. Returns (refs, ready, public_ip)."""

    def state(self, refs: dict) -> str:
        """running | starting | stopping | stopped | terminated | unknown"""

    def start(self, refs: dict) -> None: ...

    def stop(self, refs: dict) -> None: ...

    def resize(self, refs: dict, ocpus: int, memory_gb: int) -> None: ...

    def destroy(self, refs: dict) -> tuple[dict, bool]:
        """Do the next teardown step. Returns (refs, done)."""

    def backup_upload_url(self, obj: str, expires: datetime) -> tuple[str, str]:
        """A write-only link for one object in the backup bucket. Returns (url, link id)."""

    def backup_link_delete(self, link_id: str) -> None: ...

    def backup_delete(self, obj: str) -> None:
        """Delete one backup object; deleting one that is already gone is fine."""


_STATE = {"RUNNING": "running", "STARTING": "starting", "PROVISIONING": "starting", "STOPPING": "stopping",
          "STOPPED": "stopped", "TERMINATING": "stopping", "TERMINATED": "terminated"}


class OracleCloud:
    name = "oracle"

    def __init__(self, s: Settings):
        import oci  # imported here so tests and the web process don't need an Oracle config

        missing = [k for k in ("oci_config_file", "oci_parent_compartment", "oci_availability_domain",
                               "oci_subnet_id", "oci_image_id", "oci_dns_zone") if not getattr(s, k)]
        if missing:
            raise RuntimeError(f"Oracle Cloud is not configured: {', '.join('CP_' + m.upper() for m in missing)}")
        self.oci, self.s = oci, s
        cfg = oci.config.from_file(s.oci_config_file, s.oci_profile)
        self.identity = oci.identity.IdentityClient(cfg)
        self.compute = oci.core.ComputeClient(cfg)
        self.network = oci.core.VirtualNetworkClient(cfg)
        self.dns = oci.dns.DnsClient(cfg)

    # -- provisioning -------------------------------------------------------------------------------------------
    def ensure_server(self, spec: ServerSpec, refs: dict) -> tuple[dict, bool, str]:
        m = self.oci.core.models
        refs = dict(refs)
        if "compartment" not in refs:
            c = self.identity.create_compartment(self.oci.identity.models.CreateCompartmentDetails(
                compartment_id=self.s.oci_parent_compartment, name=f"vaqard-{spec.slug}",
                description=f"Vaqard company server {spec.company_id}",
                freeform_tags={"vaqard_company": spec.company_id})).data
            refs["compartment"] = c.id
            return refs, False, ""
        if self.identity.get_compartment(refs["compartment"]).data.lifecycle_state != "ACTIVE":
            return refs, False, ""
        if "instance" not in refs:
            inst = self.compute.launch_instance(m.LaunchInstanceDetails(
                availability_domain=self.s.oci_availability_domain, compartment_id=refs["compartment"],
                display_name=f"vaqard-{spec.slug}", shape=SHAPE,
                shape_config=m.LaunchInstanceShapeConfigDetails(ocpus=spec.ocpus, memory_in_gbs=spec.memory_gb),
                source_details=m.InstanceSourceViaImageDetails(image_id=self.s.oci_image_id,
                                                               boot_volume_size_in_gbs=max(50, spec.disk_gb)),
                create_vnic_details=m.CreateVnicDetails(subnet_id=self.s.oci_subnet_id, assign_public_ip=False),
                metadata={"user_data": base64.b64encode(spec.user_data.encode()).decode()},
                freeform_tags={"vaqard_company": spec.company_id})).data
            refs["instance"] = inst.id
            return refs, False, ""
        if self.state(refs) != "running":
            return refs, False, ""
        if "public_ip" not in refs:
            att = self.compute.list_vnic_attachments(refs["compartment"], instance_id=refs["instance"]).data
            if not att:
                return refs, False, ""
            priv = [p for p in self.network.list_private_ips(vnic_id=att[0].vnic_id).data if p.is_primary][0]
            ip = self.network.create_public_ip(m.CreatePublicIpDetails(
                compartment_id=refs["compartment"], lifetime="RESERVED", private_ip_id=priv.id,
                display_name=f"vaqard-{spec.slug}")).data
            refs["public_ip"], refs["ip"] = ip.id, ip.ip_address
            return refs, False, ip.ip_address
        if "dns" not in refs:
            self._dns(spec.hostname, refs["ip"], "ADD")
            refs["dns"] = spec.hostname
        return refs, True, refs["ip"]

    def _dns(self, host: str, ip: str, op: str) -> None:
        d = self.oci.dns.models
        self.dns.patch_zone_records(self.s.oci_dns_zone, d.PatchZoneRecordsDetails(items=[
            d.RecordOperation(operation=op, domain=host, rtype="A", rdata=ip, ttl=300)]))

    # -- power ---------------------------------------------------------------------------------------------------
    def state(self, refs: dict) -> str:
        if "instance" not in refs:
            return "unknown"
        try:
            return _STATE.get(self.compute.get_instance(refs["instance"]).data.lifecycle_state, "unknown")
        except self.oci.exceptions.ServiceError as exc:
            if exc.status == 404:
                return "terminated"
            raise

    def start(self, refs: dict) -> None:
        self.compute.instance_action(refs["instance"], "START")

    def stop(self, refs: dict) -> None:
        self.compute.instance_action(refs["instance"], "SOFTSTOP")  # ACPI shutdown: containers stop cleanly

    def resize(self, refs: dict, ocpus: int, memory_gb: int) -> None:
        m = self.oci.core.models
        self.compute.update_instance(refs["instance"], m.UpdateInstanceDetails(
            shape_config=m.UpdateInstanceShapeConfigDetails(ocpus=ocpus, memory_in_gbs=memory_gb)))

    # -- deletion ------------------------------------------------------------------------------------------------
    def destroy(self, refs: dict) -> tuple[dict, bool]:
        refs = dict(refs)
        if refs.get("dns"):
            self._dns(refs["dns"], refs.get("ip", ""), "REMOVE")
            refs.pop("dns")
            return refs, False
        if refs.get("public_ip"):
            self.network.delete_public_ip(refs.pop("public_ip"))
            return refs, False
        if refs.get("instance"):
            st = self.state(refs)
            if st != "terminated":
                if st not in ("stopping",):
                    self.compute.terminate_instance(refs["instance"], preserve_boot_volume=False)
                return refs, False
            refs.pop("instance")
            return refs, False
        if refs.get("compartment"):
            try:
                self.identity.delete_compartment(refs["compartment"])
            except self.oci.exceptions.ServiceError as exc:
                if exc.status != 404:
                    raise
            refs.pop("compartment")
        return refs, True

    # -- backups (Object Storage in the backup region) ------------------------------------------------------------
    def _store(self):  # noqa: ANN202
        if not (self.s.oci_backup_bucket and self.s.oci_backup_namespace):
            raise RuntimeError("Backups are not configured: CP_OCI_BACKUP_BUCKET, CP_OCI_BACKUP_NAMESPACE")
        if not hasattr(self, "_os"):
            cfg = {**self.oci.config.from_file(self.s.oci_config_file, self.s.oci_profile),
                   "region": self.s.oci_backup_region}
            self._os = self.oci.object_storage.ObjectStorageClient(cfg)
        return self._os

    def backup_upload_url(self, obj: str, expires: datetime) -> tuple[str, str]:
        par = self._store().create_preauthenticated_request(
            self.s.oci_backup_namespace, self.s.oci_backup_bucket,
            self.oci.object_storage.models.CreatePreauthenticatedRequestDetails(
                name=f"backup {obj}", object_name=obj, access_type="ObjectWrite", time_expires=expires)).data
        url = getattr(par, "full_path", None) or (
            f"https://objectstorage.{self.s.oci_backup_region}.oraclecloud.com{par.access_uri}")
        return url, par.id

    def backup_link_delete(self, link_id: str) -> None:
        try:
            self._store().delete_preauthenticated_request(self.s.oci_backup_namespace, self.s.oci_backup_bucket,
                                                          link_id)
        except self.oci.exceptions.ServiceError as exc:
            if exc.status != 404:
                raise

    def backup_delete(self, obj: str) -> None:
        try:
            self._store().delete_object(self.s.oci_backup_namespace, self.s.oci_backup_bucket, obj)
        except self.oci.exceptions.ServiceError as exc:
            if exc.status != 404:
                raise
