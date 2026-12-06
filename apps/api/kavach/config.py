"""Runtime settings. Everything comes from environment variables; no secret lives in code."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "1.0.0"

# roles_ui no longer gates anything (the Roles page is on for roles.manage); kept so existing values still parse.
ALL_FEATURES = ("watermark", "retention", "two_person_delete", "roles_ui", "types_ui", "proofs_page", "access_view",
                "id_masking", "guide", "site", "email_otp", "rag_search")
NEEDS_SETUP = frozenset({"email_otp"})  # need extra settings (SMTP), so "all" leaves them out unless named


def _features(raw: str) -> frozenset[str]:
    wanted = {f.strip().lower() for f in raw.split(",") if f.strip()}
    if "all" in wanted:
        return frozenset(ALL_FEATURES) - (NEEDS_SETUP - wanted)
    unknown = wanted - set(ALL_FEATURES)
    if unknown:
        raise ValueError(f"Unknown KAVACH_FEATURES: {sorted(unknown)}")
    return frozenset(wanted)


def _default_key_file() -> Path:
    docker_secret = Path("/run/secrets/master_key")
    if docker_secret.exists():
        return docker_secret
    return Path(__file__).resolve().parents[3] / "secrets" / "master_key"


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    master_key_file: Path
    features: frozenset[str]
    ollama_url: str
    ollama_model: str
    ollama_timeout: float
    jwt_ttl_minutes: int
    web_dist: Path | None
    seed_demo: bool
    max_upload_mb: int = 20
    cors_origins: list[str] = field(default_factory=list)
    # Public installs: first-run setup also needs this code, so nobody else can claim a fresh server first.
    setup_code: str = ""
    # Outgoing mail for sign-in codes (KAVACH_FEATURES=email_otp). Any SMTP server works; each company sets its own.
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = ""
    smtp_tls: str = "starttls"  # starttls | ssl | none (none only for a local relay)

    @property
    def vault_dir(self) -> Path:
        return self.data_dir / "vault"

    @property
    def db_path(self) -> Path:
        return self.data_dir / "kavach.db"

    def on(self, feature: str) -> bool:
        return feature in self.features


def load_settings() -> Settings:
    web = os.environ.get("KAVACH_WEB_DIST")
    default_web = Path(__file__).resolve().parents[2] / "web" / "dist"
    web_dist = Path(web) if web else (default_web if default_web.exists() else None)
    return Settings(
        data_dir=Path(os.environ.get("KAVACH_DATA_DIR", Path(__file__).resolve().parents[1] / "data")),
        master_key_file=Path(os.environ.get("KAVACH_MASTER_KEY_FILE") or _default_key_file()),
        features=_features(os.environ.get("KAVACH_FEATURES", "")),
        ollama_url=os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/"),
        ollama_model=os.environ.get("OLLAMA_MODEL", "llama3.2:3b"),
        ollama_timeout=float(os.environ.get("OLLAMA_TIMEOUT", "25")),
        jwt_ttl_minutes=int(os.environ.get("KAVACH_JWT_TTL_MINUTES", "480")),
        web_dist=web_dist,
        seed_demo=os.environ.get("KAVACH_SEED_DEMO", "0") == "1",  # fictional data + demo logins; off in production
        max_upload_mb=int(os.environ.get("KAVACH_MAX_UPLOAD_MB", "20")),
        cors_origins=[o for o in os.environ.get("KAVACH_CORS_ORIGINS", "").split(",") if o],
        setup_code=os.environ.get("KAVACH_SETUP_CODE", "").strip(),
        smtp_host=os.environ.get("KAVACH_SMTP_HOST", "").strip(),
        smtp_port=int(os.environ.get("KAVACH_SMTP_PORT", "587")),
        smtp_user=os.environ.get("KAVACH_SMTP_USER", "").strip(),
        smtp_password=os.environ.get("KAVACH_SMTP_PASSWORD", ""),
        smtp_from=os.environ.get("KAVACH_SMTP_FROM", "").strip(),
        smtp_tls=os.environ.get("KAVACH_SMTP_TLS", "starttls").strip().lower(),
    )
