FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    curl \
    ca-certificates \
    bzip2 \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://pixi.sh/install.sh | PIXI_VERSION=v0.87.0 bash

ENV PATH="/root/.pixi/bin:${PATH}"

WORKDIR /project

COPY pixi.toml pixi.lock ./

RUN pixi install --no-progress && rm -rf /root/.cache

COPY . .

CMD ["pixi", "run", "check-environment"]
