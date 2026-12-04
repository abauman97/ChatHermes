# Hermes v0.23.6; immutable multi-platform image, verified against the source pin.
FROM nousresearch/hermes-agent:v0.23.6@sha256:0baca7f8fc79c3cac0b06d3537e8d2e98b5ee1283f2d7d73a763d42cabfa579b
USER root

COPY tests/docker/hermes-pin.json tests/docker/verify-hermes.py /opt/chathermes/
RUN /opt/hermes/.venv/bin/python /opt/chathermes/verify-hermes.py

COPY plugin/chathermes /opt/chathermes/plugin
COPY plugin/chathermes/dashboard/dist/ /opt/chathermes/plugin/dashboard/dist/
# Install the plugin's declared dependencies into the dashboard interpreter.
RUN /opt/hermes/.venv/bin/python -c "import subprocess; from pm import uv_launcher; subprocess.run([str(uv_launcher('uv')), 'pip', 'install', '--python', '/opt/hermes/.venv/bin/python', '/opt/chathermes/plugin'], check=True)"
COPY tests/docker/config.yaml tests/docker/start.py tests/docker/healthcheck.py /opt/chathermes/

ENV HERMES_DASHBOARD=1 \
    HERMES_DASHBOARD_HOST=0.0.0.0 \
    HERMES_DASHBOARD_PORT=9119 \
    HERMES_DASHBOARD_TUI=0 \
    HERMES_DASHBOARD_BASIC_AUTH_USERNAME=tester \
    HERMES_DASHBOARD_BASIC_AUTH_PASSWORD=chathermes-local-test \
    API_SERVER_ENABLED=true \
    API_SERVER_HOST=127.0.0.1 \
    API_SERVER_PORT=8642
EXPOSE 9119
HEALTHCHECK --interval=5s --timeout=5s --start-period=120s --retries=12 \
    CMD ["/opt/hermes/.venv/bin/python", "/opt/chathermes/healthcheck.py"]
# Seed before upstream's privilege drop, then preserve its service supervision.
ENTRYPOINT ["/opt/hermes/.venv/bin/python", "/opt/chathermes/start.py"]
CMD ["gateway", "run"]
