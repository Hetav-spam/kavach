# Vaqard: one image = API + built web app. Build from the repo root: docker build -t vaqard .
# Base images come from Google's public Docker Hub mirror (mirror.gcr.io) so a shared venue Wi-Fi IP does not hit
# Docker Hub's anonymous pull limit. Same official images.

FROM mirror.gcr.io/library/node:26-slim AS web
WORKDIR /src
# Node 25+ no longer ships corepack: install the pnpm version package.json pins.
RUN npm install -g pnpm@10.28.0
COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
COPY apps/web/package.json apps/web/
COPY apps/api/package.json apps/api/
RUN pnpm install --frozen-lockfile --filter @vaqard/web
COPY apps/web apps/web
RUN pnpm --filter @vaqard/web build

# Python 3.12: PyMuPDF 2.x needs onnxruntime, which has no wheels for 3.15 yet (Dependabot bumps passed alone, failed together).
FROM mirror.gcr.io/library/python:3.12-slim AS api
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    VAQARD_DATA_DIR=/data VAQARD_WEB_DIST=/app/web VAQARD_MASTER_KEY_FILE=/run/secrets/master_key
# CI passes today's date so a cached layer on the self-hosted runner can't hide Debian security fixes from Trivy.
ARG APT_REFRESH=
RUN echo "apt refresh ${APT_REFRESH}" && apt-get update \
 && apt-get upgrade -y --no-install-recommends \
 && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-eng fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --uid 10001 --create-home vaqard \
 && mkdir -p /data && chown vaqard /data
WORKDIR /app
COPY apps/api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY apps/api/ .
COPY --from=web /src/apps/web/dist /app/web
RUN python scripts/make_samples.py
USER vaqard
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=5s --start-period=60s CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/api/health').status==200 else 1)"
CMD ["python", "-m", "uvicorn", "vaqard.asgi:app", "--host", "0.0.0.0", "--port", "8000"]
