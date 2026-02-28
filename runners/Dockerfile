# Use base image that has all envoy's dependencies and copy the prebuilt binary

FROM envoyproxy/envoy:v1.30-latest

COPY <path to envoy binary>/envoy /usr/local/bin/envoy

CMD ["envoy", "-c", "/etc/envoy/envoy.yaml", "--log-level", "info"]
