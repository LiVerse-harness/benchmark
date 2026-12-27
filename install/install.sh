#!/usr/bin/env bash
# LiVerse pinned install for benchmark task containers.
# Pin: LiVerse-harness/LiVerse @ d802bd592524778a968efff18231b8bcc68d8055
# Repo is private (unauthenticated tarball = 404, clone = auth prompt, verified
# 2026-12-27). A read-only token must be supplied at RUN time only, via
# GH_TOKEN / GITHUB_TOKEN env or GITHUB_TOKEN_FILE (Docker secret mount).
# The token is never baked into an image layer, URL, or log line.
set -euo pipefail

LIVERSE_SHA="${LIVERSE_SHA:-d802bd592524778a968efff18231b8bcc68d8055}"
LIVERSE_REPO="${LIVERSE_REPO:-LiVerse-harness/LiVerse}"
LIVERSE_HOME="${LIVERSE_HOME:-/opt/liverse}"
SRC_DIR="${LIVERSE_HOME}/src"
BIN_LINK="${LIVERSE_BIN_LINK:-/usr/local/bin/liver}"
EXPECTED_TARBALL_SHA256="${EXPECTED_TARBALL_SHA256:-d83ddb730bc84d10ff98bb0877943fbc41234864bc1884dc2d175622624839c0}"

# --- node >= 22 gate ---------------------------------------------------------
command -v node >/dev/null || { echo "FAIL: node not found (need >=22)"; exit 10; }
NODE_MAJOR="$(node -p 'process.versions.node.split(".")[0]')"
[ "${NODE_MAJOR}" -ge 22 ] || { echo "FAIL: node $(node --version) < 22"; exit 10; }
command -v npm  >/dev/null || { echo "FAIL: npm not found"; exit 10; }
command -v curl >/dev/null || { echo "FAIL: curl not found"; exit 10; }
command -v tar  >/dev/null || { echo "FAIL: tar not found"; exit 10; }
echo "node=$(node --version) npm=$(npm --version) pin=${LIVERSE_SHA}"

mkdir -p "${LIVERSE_HOME}" "${SRC_DIR}"

# --- idempotent skip: already installed at this pin --------------------------
if [ -f "${LIVERSE_HOME}/.liverse-pin" ] && grep -qx "sha=${LIVERSE_SHA}" "${LIVERSE_HOME}/.liverse-pin" && [ -x "${BIN_LINK}" ]; then
  echo "already installed at pin ${LIVERSE_SHA}; verifying"
  "${BIN_LINK}" --version
  exit 0
fi

# --- token (runtime only) ----------------------------------------------------
TOKEN="${GH_TOKEN:-${GITHUB_TOKEN:-}}"
if [ -z "${TOKEN}" ] && [ -n "${GITHUB_TOKEN_FILE:-}" ] && [ -f "${GITHUB_TOKEN_FILE}" ]; then
  TOKEN="$(cat "${GITHUB_TOKEN_FILE}")"
fi

# --- download pinned tarball -------------------------------------------------
TARBALL="$(mktemp /tmp/liverse-tarball.XXXXXX.tar.gz)"
trap 'rm -f "${TARBALL}"' EXIT
URL="https://api.github.com/repos/${LIVERSE_REPO}/tarball/${LIVERSE_SHA}"
HTTP_CODE=""
if [ -n "${TOKEN}" ]; then
  HTTP_CODE="$(curl -sS -L --max-time 600 -o "${TARBALL}" -w '%{http_code}' \
    -H "Authorization: Bearer ${TOKEN}" \
    -H "Accept: application/vnd.github+json" \
    -H "X-GitHub-Api-Version: 2022-11-28" "${URL}")"
else
  HTTP_CODE="$(curl -sS -L --max-time 600 -o "${TARBALL}" -w '%{http_code}' \
    -H "Accept: application/vnd.github+json" "${URL}")"
fi
unset TOKEN
if [ "${HTTP_CODE}" != "200" ]; then
  echo "FAIL: tarball download HTTP ${HTTP_CODE} for ${LIVERSE_REPO}@${LIVERSE_SHA}"
  echo "Repo is private: supply a read-only GH_TOKEN/GITHUB_TOKEN or GITHUB_TOKEN_FILE secret at runtime."
  exit 11
fi

# --- checksum ----------------------------------------------------------------
if command -v sha256sum >/dev/null; then
  TARBALL_SHA256="$(sha256sum "${TARBALL}" | awk '{print $1}')"
else
  TARBALL_SHA256="$(shasum -a 256 "${TARBALL}" | awk '{print $1}')"
fi
echo "TARBALL_SHA256=${TARBALL_SHA256}"
if [ -n "${EXPECTED_TARBALL_SHA256}" ] && [ "${EXPECTED_TARBALL_SHA256}" != "${TARBALL_SHA256}" ]; then
  echo "FAIL: tarball sha256 mismatch expected=${EXPECTED_TARBALL_SHA256} actual=${TARBALL_SHA256}"
  exit 12
fi

# --- extract + build ---------------------------------------------------------
tar -xzf "${TARBALL}" -C "${SRC_DIR}" --strip-components=1
[ -f "${SRC_DIR}/package.json" ] || { echo "FAIL: package.json missing after extract"; exit 13; }
[ -f "${SRC_DIR}/packaging/build-standalone.sh" ] || { echo "FAIL: packaging/build-standalone.sh missing at pin"; exit 13; }

cd "${SRC_DIR}"
npm ci --no-audit --no-fund
bash packaging/build-standalone.sh

# --- locate liver executable -------------------------------------------------
LIVER_BIN=""
for cand in \
  "${SRC_DIR}/packaging/dist/liver" \
  "${SRC_DIR}/dist/liver" \
  "${SRC_DIR}/liver" \
  "${SRC_DIR}/node_modules/.bin/liver"; do
  if [ -x "${cand}" ]; then LIVER_BIN="${cand}"; break; fi
done
if [ -z "${LIVER_BIN}" ]; then
  LIVER_BIN="$(find "${SRC_DIR}" -maxdepth 4 -type f -name liver -perm -u+x 2>/dev/null | head -n 1 || true)"
fi
[ -n "${LIVER_BIN}" ] || { echo "FAIL: liver executable not found after build-standalone.sh"; exit 14; }
mkdir -p "$(dirname "${BIN_LINK}")"
ln -sf "${LIVER_BIN}" "${BIN_LINK}"
echo "liver_bin=${LIVER_BIN} link=${BIN_LINK}"

# --- pin record + smoke ------------------------------------------------------
{
  echo "sha=${LIVERSE_SHA}"
  echo "repo=${LIVERSE_REPO}"
  echo "tarball_sha256=${TARBALL_SHA256}"
  echo "node=$(node --version)"
  echo "liver_bin=${LIVER_BIN}"
} > "${LIVERSE_HOME}/.liverse-pin"

"${BIN_LINK}" --version
echo "INSTALL_OK sha=${LIVERSE_SHA} tarball_sha256=${TARBALL_SHA256}"
