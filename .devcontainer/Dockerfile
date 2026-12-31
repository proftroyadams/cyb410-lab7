FROM mcr.microsoft.com/devcontainers/base:ubuntu-22.04

# Installed while the image is built, so nothing else can disturb the download.
RUN apt-get update \
    && apt-get install -y --no-install-recommends make python3 python3-pip \
    && rm -rf /var/lib/apt/lists/*

# The same tool versions that the pipeline will use.
RUN pip3 install --no-cache-dir bandit==1.9.4 pip-audit==2.10.1
