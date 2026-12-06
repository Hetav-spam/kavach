# Vaqard cell agent: small image that runs next to the app on every company server.
# Build from control-plane/: docker build -f cellagent/Dockerfile -t vaqard-cell-agent .
FROM mirror.gcr.io/library/python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --uid 10001 --create-home agent
WORKDIR /srv
COPY cellagent/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY cellagent/ cellagent/
USER agent
EXPOSE 9000
CMD ["python", "-m", "cellagent.agent"]
