# Docker do build envoy, the source in mount in /src

services:
  envoy-build:
    image: envoyproxy/envoy-build-ubuntu:86873047235e9b8232df989a5999b9bebf9db69c
    container_name: envoy-build-container
    working_dir: /src
    volumes:
      - ./src:/src # run from source directory
      - $HOME/.cache/bazel:/root/.cache/bazel # mount cache
      - $HOME/.envoy_build_ubuntu_bash_history:/root/.bash_history # remember command history
    stdin_open: true
    tty: true
    command: bash
    restart: no
