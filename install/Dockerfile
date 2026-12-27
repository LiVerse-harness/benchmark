# LiVerse pinned CLI for benchmark task containers.
# Pin: LiVerse-harness/LiVerse @ d802bd592524778a968efff18231b8bcc68d8055 (private repo)
# Build (token via BuildKit secret, never a layer/ARG):
#   docker build --secret id=github_token,env=GH_TOKEN \
#     --build-arg EXPECTED_TARBALL_SHA256=<recorded-from-first-install> \
#     -t liverse-pinned:d802bd59 .
# First build may omit EXPECTED_TARBALL_SHA256; install.sh prints
# TARBALL_SHA256=... — record it and enforce it on every later build.
FROM node:22-bookworm-slim

ARG LIVERSE_SHA=d802bd592524778a968efff18231b8bcc68d8055
ARG EXPECTED_TARBALL_SHA256="d83ddb730bc84d10ff98bb0877943fbc41234864bc1884dc2d175622624839c0"
ENV LIVERSE_SHA=${LIVERSE_SHA} \
    LIVERSE_HOME=/opt/liverse \
    EXPECTED_TARBALL_SHA256=${EXPECTED_TARBALL_SHA256} \
    CI=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      ca-certificates curl git python3 build-essential \
 && rm -f /var/lib/apt/lists/*_Packages /var/lib/apt/lists/*_Release 2>/dev/null; \
    apt-get clean

COPY install.sh verify.sh /opt/liverse-install/
RUN chmod +x /opt/liverse-install/install.sh /opt/liverse-install/verify.sh

# Secret is mounted only for this RUN step; it is not persisted in the image.
RUN --mount=type=secret,id=github_token,required=false \
    GITHUB_TOKEN_FILE=/run/secrets/github_token /opt/liverse-install/install.sh \
 && /opt/liverse-install/verify.sh

CMD ["liver", "--version"]
