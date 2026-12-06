"""Nightly encrypted backups: the file format, the upload flow, retention, overdue alerts and deletion on day 90."""
from __future__ import annotations

import io
import os
import sqlite3
from datetime import timedelta

import httpx
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from sqlalchemy import select

import cellagent.backup as bk
from cellagent_helper import KEYS, token
from control import backups, lifecycle
from control.db import backups as backups_t, lifecycle_events, server_sessions, utcnow
from helpers import live_company

MASTER = os.urandom(32)


def _data(tmp_path):  # noqa: ANN001, ANN202
    d = tmp_path / "data"
    (d / "vault" / "ab").mkdir(parents=True)
    db = sqlite3.connect(d / "kavach.db")
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE t (x TEXT)")
    db.executemany("INSERT INTO t VALUES (?)", [(f"row {i}",) for i in range(500)])
    db.commit()  # rows sit in the -wal file; the snapshot must still contain them
    (d / "vault" / "ab" / "blob.enc").write_bytes(os.urandom(300_000))
    return d, db


def _make(tmp_path, cid="c1"):  # noqa: ANN001, ANN202
    d, db = _data(tmp_path)
    out = io.BytesIO()
    bk.write_backup(d, tmp_path / "work", out, MASTER, cid)
    db.close()
    return d, out.getvalue()


def test_round_trip_restores_data_and_live_database(tmp_path, monkeypatch):
    monkeypatch.setattr(bk, "CHUNK", 64 * 1024)  # many chunks
    d, blob = _make(tmp_path)
    assert blob.startswith(bk.MAGIC) and b"row 1" not in blob
    target = tmp_path / "restored"
    bk.restore(io.BytesIO(blob), target, MASTER, "c1", tmp_path / "rw")
    assert (target / "vault" / "ab" / "blob.enc").read_bytes() == (d / "vault" / "ab" / "blob.enc").read_bytes()
    assert not list(target.glob("*-wal")) and not list(target.glob("*-shm"))
    assert sqlite3.connect(target / "kavach.db").execute("SELECT count(*) FROM t").fetchone()[0] == 500
    with pytest.raises(bk.BackupError):  # only into an empty folder
        bk.restore(io.BytesIO(blob), target, MASTER, "c1", tmp_path / "rw")


@pytest.mark.parametrize("damage", ["flip", "cut_chunk", "cut_bytes", "other_company", "other_key"])
def test_damaged_or_foreign_backups_are_refused(tmp_path, monkeypatch, damage):
    monkeypatch.setattr(bk, "CHUNK", 64 * 1024)
    _, blob = _make(tmp_path)
    key, cid = MASTER, "c1"
    header, size = len(bk.MAGIC) + 23, 64 * 1024 + bk.TAG
    if damage == "flip":
        blob = blob[:5000] + bytes([blob[5000] ^ 1]) + blob[5001:]
    elif damage == "cut_chunk":
        blob = blob[:header + 2 * size]  # ends exactly on a chunk boundary
    elif damage == "cut_bytes":
        blob = blob[:-7]
    elif damage == "other_company":
        cid = "c2"
    else:
        key = os.urandom(32)
    target = tmp_path / "restored"
    with pytest.raises(bk.BackupError):
        bk.restore(io.BytesIO(blob), target, key, cid, tmp_path / "rw")
    assert not any(target.iterdir())  # nothing unpacked from a bad file


def test_server_uploads_through_a_one_object_link(client, env, tmp_path):
    cid, _ = live_company(client, env)
    d, db = _data(tmp_path)
    db.close()
    state = tmp_path / "agent"
    state.mkdir()
    (state / "agent_key.pem").write_bytes(KEYS[cid].private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    (tmp_path / "master_key").write_text(MASTER.hex())

    def route(req: httpx.Request) -> httpx.Response:
        if req.url.host == "objectstorage.example.test":
            link = req.url.path.split("/")[2]
            assert req.method == "PUT" and link in env.cloud.links
            env.cloud.objects[env.cloud.links[link]] = req.read()
            return httpx.Response(200)
        r = client.request(req.method, str(req.url), content=req.read(), headers=dict(req.headers))
        return httpx.Response(r.status_code, content=r.content)

    res = bk.run({"CELL_COMPANY_ID": cid, "CELL_CONTROL_URL": "https://cp.example.test", "CELL_STATE_DIR": str(state),
                  "CELL_DATA_DIR": str(d), "CELL_WORK_DIR": str(tmp_path / "work"),
                  "CELL_MASTER_KEY_FILE": str(tmp_path / "master_key")},
                 client=httpx.Client(transport=httpx.MockTransport(route)))
    obj = res["object"]
    assert obj.startswith(f"{cid}/") and env.cloud.objects[obj][:5] == bk.MAGIC
    assert env.cloud.links == {}  # upload link removed once the backup is reported
    with env.engine.connect() as c:
        b = c.execute(select(backups_t)).first()
    assert (b.status, b.size, b.sha256) == ("done", len(env.cloud.objects[obj]), res["sha256"])
    out = tmp_path / "restored"
    bk.restore(io.BytesIO(env.cloud.objects[obj]), out, MASTER, cid, tmp_path / "rw")
    assert sqlite3.connect(out / "kavach.db").execute("SELECT count(*) FROM t").fetchone()[0] == 500
    # a report for an object it didn't start, or another company's token, is refused
    raw = b'{"object": "%s", "size": 1, "sha256": "%s"}' % (obj.encode(), b"0" * 64)
    r = client.post(f"/api/cells/{cid}/backup/done", content=raw,
                    headers={"authorization": f"Bearer {token(cid, raw)}", "content-type": "application/json"})
    assert r.status_code == 404
    r = client.post(f"/api/cells/{cid}/backup/start", content=b"",
                    headers={"authorization": f"Bearer {token(cid, b'', Ed25519PrivateKey.generate())}"})
    assert r.status_code == 401


def _add(env, cid, obj, days_ago, status="done"):  # noqa: ANN001, ANN202
    t = utcnow() - timedelta(days=days_ago)
    env.cloud.objects[obj] = b"x"
    with env.engine.begin() as c:
        c.execute(backups_t.insert().values(company_id=cid, object=obj, status=status, par="", size=1,
                                            sha256="0" * 64, created_at=t, finished_at=t))


def test_retention_keeps_30_days_and_always_the_newest(client, env):
    cid, _ = live_company(client, env)
    _add(env, cid, f"{cid}/old1.vbk", 45)
    _add(env, cid, f"{cid}/old2.vbk", 31)
    _add(env, cid, f"{cid}/new.vbk", 1)
    _add(env, cid, f"{cid}/stuck.vbk", 1, status="uploading")
    backups.housekeeping(env.engine, env.s, env.cloud, env.mailer)
    assert set(env.cloud.objects) == {f"{cid}/new.vbk"}
    with env.engine.begin() as c:  # newest is kept even when it is old
        c.execute(backups_t.delete().where(backups_t.c.object == f"{cid}/new.vbk"))
    env.cloud.objects.clear()
    _add(env, cid, f"{cid}/only.vbk", 60)
    backups.housekeeping(env.engine, env.s, env.cloud, env.mailer)
    assert set(env.cloud.objects) == {f"{cid}/only.vbk"}


def test_ops_alert_when_an_awake_server_misses_its_backup(client, env):
    cid, _ = live_company(client, env)
    now = utcnow()
    _add(env, cid, f"{cid}/a.vbk", 3)
    with env.engine.begin() as c:
        c.execute(server_sessions.delete())
        c.execute(server_sessions.insert().values(company_id=cid, reason="office_hours",
                                                  started_at=now - timedelta(hours=1), stopped_at=None))
    backups.housekeeping(env.engine, env.s, env.cloud, env.mailer, now)
    assert not any("backup overdue" in s for s in env.mailer.subjects())  # just woke: boot-time run still going
    backups.housekeeping(env.engine, env.s, env.cloud, env.mailer, now + timedelta(hours=2))
    assert sum("backup overdue" in s for s in env.mailer.subjects()) == 1


def test_day_90_deletes_every_backup_before_the_certificate(client, env):
    cid, _ = live_company(client, env)
    _add(env, cid, f"{cid}/a.vbk", 2)
    _add(env, cid, f"{cid}/b.vbk", 1)
    lifecycle.delete_now(env.engine, env.s, env.cloud, env.signer, env.mailer, cid, "asha@acme.example")
    for _ in range(4):
        lifecycle.run(env.engine, env.s, env.cloud, env.signer, env.mailer)
    assert env.cloud.objects == {}
    deletes = [i for i, (k, _) in enumerate(env.cloud.calls) if k == "backup_delete"]
    assert deletes and max(deletes) < [i for i, (k, _) in enumerate(env.cloud.calls) if k == "terminate"][0]
    with env.engine.connect() as c:
        events = [e.event for e in c.execute(select(lifecycle_events.c.event))]
    assert events.index("backups_deleted") < events.index("deleted")
    cert = [b for _, s, b in env.mailer.sent if "certificate of deletion" in s][0]
    assert "every backup" in cert


def test_standalone_push_uploads_backup_and_checkpoint_copy(tmp_path):
    d, db = _data(tmp_path)
    db.execute("CREATE TABLE audit_checkpoints (id INTEGER PRIMARY KEY, upto_id INT, chain_hash TEXT, ts TEXT,"
               " signature TEXT)")
    db.execute("INSERT INTO audit_checkpoints (upto_id, chain_hash, ts, signature) VALUES (41, 'ab12', 't', X'5167')")
    db.commit()
    (tmp_path / "master_key").write_text(MASTER.hex())
    got: dict[str, bytes] = {}

    def handler(req: httpx.Request) -> httpx.Response:
        assert req.method == "PUT" and str(req.url).startswith("https://os.example/p/TOKEN/b/backups/o/")
        got[str(req.url).rsplit("/o/", 1)[1]] = req.read()
        return httpx.Response(200)

    out = bk.push({"BACKUP_PAR_URL": "https://os.example/p/TOKEN/b/backups/o/", "BACKUP_ID": "vaqard.vaquah.in",
                   "CELL_DATA_DIR": str(d), "CELL_WORK_DIR": str(tmp_path / "work"),
                   "CELL_MASTER_KEY_FILE": str(tmp_path / "master_key")},
                  client=httpx.Client(transport=httpx.MockTransport(handler)))
    db.close()
    vbk = got[out["object"]]
    assert vbk.startswith(bk.MAGIC) and b"row 1" not in vbk and out["checkpoints"] == 1
    cp = next(v for k, v in got.items() if "/checkpoints/" in k)
    assert b'"chain_hash": "ab12"' in cp and b'"signature": "5167"' in cp and out["sha256"].encode() in cp
    target = tmp_path / "restored"
    assert bk.restore(io.BytesIO(vbk), target, MASTER, "vaqard.vaquah.in", tmp_path / "w2") > 0
    rows = sqlite3.connect(target / "kavach.db").execute("SELECT COUNT(*) FROM t").fetchone()[0]
    assert rows == 500
    with pytest.raises(bk.BackupError):  # bound to the install id
        bk.restore(io.BytesIO(vbk), tmp_path / "other", MASTER, "someone-else", tmp_path / "w3")
