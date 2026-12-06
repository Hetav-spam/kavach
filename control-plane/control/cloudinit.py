"""cloud-init for a new company server: Docker, the Vaqard app, the cell agent and Caddy (HTTPS), all from images.

The document is built as a Python dict and written as JSON (which YAML parsers read), so no customer-supplied text
can break out of a field. Secrets in here (setup code, provisioning token, registry pull token) are readable only from
the VM's own metadata service; the setup code is single-use and the provisioning token is burnt on first contact.

Keep CELL_COMPOSE in step with the repository's docker-compose.yml when the app's services change.
"""
from __future__ import annotations

import json

from .config import Settings

CELL_COMPOSE = """\
# Vaqard company server. Written by the Harkeswanen control plane at provisioning; do not edit by hand.
services:
  keygen:
    image: ${INSTALL_IMAGE}
    user: "0:0"
    command: ["sh", "-c", "python scripts/init_secrets.py /secrets/master_key && chown 10001 /secrets/master_key && chmod 400 /secrets/master_key"]
    volumes: ["./secrets:/secrets"]
    restart: "no"
  redis:
    image: mirror.gcr.io/library/redis:8-alpine
    user: "10001:10001"
    command: ["sh", "-c", "exec redis-server --requirepass \\"$$(cat /run/secrets/redis_password)\\" --save '' --appendonly no --maxmemory 64mb --maxmemory-policy allkeys-lru"]
    volumes: ["./secrets/redis_password:/run/secrets/redis_password:ro"]
    networks: [cache]
    read_only: true
    tmpfs: [/data]
    security_opt: ["no-new-privileges:true"]
    restart: unless-stopped
  app:
    image: ${INSTALL_IMAGE}
    depends_on:
      keygen: {condition: service_completed_successfully}
      redis: {condition: service_started}
    env_file: [app.env]
    environment:
      VAQARD_REDIS_URL: redis://redis:6379/0
      VAQARD_REDIS_PASSWORD_FILE: /run/secrets/redis_password
      VAQARD_TRUST_PROXY: "1"
    networks: [default, cache]
    volumes:
      - ./data:/data
      - ./secrets:/run/secrets:ro
    read_only: true
    tmpfs: [/tmp]
    security_opt: ["no-new-privileges:true"]
    restart: unless-stopped
  agent:
    image: ${AGENT_IMAGE}
    depends_on: [app]
    env_file: [agent.env]
    volumes: ["./agent:/agent", "./control_public_key.pem:/etc/vaqard/control.pem:ro"]
    read_only: true
    security_opt: ["no-new-privileges:true"]
    restart: unless-stopped
  backup:
    # Nightly encrypted backup (vaqard-backup.timer). Reads /data and the master key; uploads only ciphertext.
    image: ${AGENT_IMAGE}
    profiles: [tools]
    command: ["python", "-m", "cellagent.backup", "run"]
    env_file: [agent.env]
    environment:
      CELL_DATA_DIR: /data
      CELL_WORK_DIR: /work
      CELL_MASTER_KEY_FILE: /run/master_key
    volumes:
      - ./data:/data
      - ./secrets/master_key:/run/master_key:ro
      - ./agent:/agent:ro
      - ./backup-tmp:/work
    read_only: true
    tmpfs: [/tmp]
    security_opt: ["no-new-privileges:true"]
    restart: "no"
  caddy:
    image: mirror.gcr.io/library/caddy:2
    depends_on: [agent]
    ports: ["80:80", "443:443", "443:443/udp"]
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
      - caddy-data:/data
      - caddy-config:/config
    restart: unless-stopped
networks:
  cache: {internal: true}
volumes:
  caddy-data:
  caddy-config:
"""

CADDYFILE = """\
{host} {{
\tencode zstd gzip
\theader {{
\t\tStrict-Transport-Security "max-age=31536000"
\t\tX-Content-Type-Options nosniff
\t\tReferrer-Policy strict-origin-when-cross-origin
\t\t-Server
\t}}
\trequest_body {{
\t\tmax_size 30MB
\t}}
\treverse_proxy agent:9000
}}
"""

BACKUP_SERVICE = """\
[Unit]
Description=Vaqard nightly encrypted backup
Requires=docker.service
After=docker.service network-online.target

[Service]
Type=oneshot
WorkingDirectory=/opt/vaqard
ExecStart=/usr/bin/docker compose --env-file images.env --profile tools run --rm backup
TimeoutStartSec=4h
"""

# 20:00 UTC = 01:30 IST. Persistent: a server that was asleep at that time backs up when it next starts.
BACKUP_TIMER = """\
[Unit]
Description=Vaqard nightly encrypted backup

[Timer]
OnCalendar=*-*-* 20:00:00 UTC
Persistent=true
RandomizedDelaySec=10min

[Install]
WantedBy=timers.target
"""

BOOTSTRAP = """\
#!/bin/bash
set -euo pipefail
cd /opt/vaqard
# Oracle's Ubuntu image allows only SSH in iptables: open HTTP and HTTPS for Caddy.
iptables -I INPUT 6 -m state --state NEW -p tcp --dport 80 -j ACCEPT
iptables -I INPUT 6 -m state --state NEW -p tcp --dport 443 -j ACCEPT
iptables -I INPUT 6 -p udp --dport 443 -j ACCEPT
netfilter-persistent save
command -v docker >/dev/null || curl -fsSL https://get.docker.com | sh
mkdir -p secrets data agent backup-tmp
[ -s secrets/redis_password ] || (openssl rand -hex 24 > secrets/redis_password && chown 10001 secrets/redis_password && chmod 400 secrets/redis_password)
chown 10001 data agent backup-tmp
if [ -s registry.token ]; then
  docker login "$(cat registry.host)" -u "$(cat registry.user)" --password-stdin < registry.token
  rm -f registry.token
fi
docker compose --env-file images.env pull
docker compose --env-file images.env up -d
systemctl daemon-reload
systemctl enable --now vaqard-backup.timer
"""


def _env(values: dict[str, str]) -> str:
    lines = []
    for k, v in values.items():
        v = str(v)
        if "\n" in v or "\r" in v:
            raise ValueError(f"newline in {k}")
        lines.append(f"{k}={v}")
    return "\n".join(lines) + "\n"


def app_env(s: Settings, *, setup_code: str, hostname: str, cloud_ai: bool, crash_reports: bool) -> dict[str, str]:
    features = [f for f in s.cell_features.split(",") if f]
    if not crash_reports or not s.cell_sentry_dsn:
        features = [f for f in features if f != "error_reports"]
    env = {
        "VAQARD_SEED_DEMO": "0",
        "VAQARD_SETUP_CODE": setup_code,
        "VAQARD_DOMAIN": hostname,
        "VAQARD_FEATURES": ",".join(features),
        "VAQARD_AI_PROVIDER": "none",
    }
    if cloud_ai:  # off by default; the company admin turns it on (masked excerpts only, via llm_guard)
        env.update({"VAQARD_AI_PROVIDER": "gemini", "GEMINI_MODEL": s.ai_primary_model,
                    "GEMINI_API_KEY": s.gemini_api_key, "VAQARD_AI_FALLBACK": "ollama",
                    "OLLAMA_URL": s.ollama_url, "OLLAMA_API_KEY": s.ollama_api_key,
                    "OLLAMA_MODEL": s.ai_fallback_model})
    if crash_reports and s.cell_sentry_dsn:
        env["VAQARD_SENTRY_DSN"] = s.cell_sentry_dsn
    if s.cell_smtp_host and s.cell_smtp_password:
        env.update({"VAQARD_SMTP_HOST": s.cell_smtp_host, "VAQARD_SMTP_USER": s.cell_smtp_user,
                    "VAQARD_SMTP_PASSWORD": s.cell_smtp_password, "VAQARD_SMTP_FROM": s.cell_smtp_from})
    return env


def render(s: Settings, *, company_id: str, hostname: str, setup_code: str, provision_token: str,
           cp_public_key: str, cloud_ai: bool, crash_reports: bool) -> str:
    if not (s.install_image and s.agent_image):
        raise RuntimeError("CP_INSTALL_IMAGE and CP_AGENT_IMAGE must be set before provisioning")
    files = {
        "/opt/vaqard/compose.yml": (CELL_COMPOSE, "0644"),
        "/opt/vaqard/Caddyfile": (CADDYFILE.format(host=hostname), "0644"),
        "/opt/vaqard/images.env": (_env({"INSTALL_IMAGE": s.install_image, "AGENT_IMAGE": s.agent_image}), "0644"),
        "/opt/vaqard/app.env": (_env(app_env(s, setup_code=setup_code, hostname=hostname, cloud_ai=cloud_ai,
                                             crash_reports=crash_reports)), "0600"),
        "/opt/vaqard/agent.env": (_env({"CELL_COMPANY_ID": company_id, "CELL_CONTROL_URL": s.public_url,
                                        "CELL_PROVISION_TOKEN": provision_token, "CELL_UPSTREAM": "http://app:8000",
                                        "CELL_STATE_DIR": "/agent",
                                        "CELL_CONTROL_KEY_FILE": "/etc/vaqard/control.pem"}), "0600"),
        "/opt/vaqard/control_public_key.pem": (cp_public_key, "0644"),
        "/opt/vaqard/bootstrap.sh": (BOOTSTRAP, "0700"),
        "/etc/systemd/system/vaqard-backup.service": (BACKUP_SERVICE, "0644"),
        "/etc/systemd/system/vaqard-backup.timer": (BACKUP_TIMER, "0644"),
    }
    if s.registry_token:
        host = s.install_image.split("/")[0]
        files["/opt/vaqard/registry.host"] = (host + "\n", "0600")
        files["/opt/vaqard/registry.user"] = ((s.registry_user or "token") + "\n", "0600")
        files["/opt/vaqard/registry.token"] = (s.registry_token + "\n", "0600")
    doc = {
        "package_update": True,
        "packages": ["ca-certificates", "curl", "openssl", "netfilter-persistent"],
        "write_files": [{"path": p, "permissions": perm, "content": c} for p, (c, perm) in files.items()],
        "runcmd": [["bash", "-c", "/opt/vaqard/bootstrap.sh > /var/log/vaqard-bootstrap.log 2>&1"]],
    }
    return "#cloud-config\n" + json.dumps(doc, indent=1) + "\n"
