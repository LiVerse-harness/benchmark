#!/usr/bin/env bash
# Verify a pinned LiVerse install: pin record, checksum format/value, node>=22,
# liver on PATH and `liver --version` exits 0. Exit non-zero on any failure.
set -euo pipefail

LIVERSE_SHA="${LIVERSE_SHA:-d802bd592524778a968efff18231b8bcc68d8055}"
LIVERSE_HOME="${LIVERSE_HOME:-/opt/liverse}"
BIN_LINK="${LIVERSE_BIN_LINK:-/usr/local/bin/liver}"
EXPECTED_TARBALL_SHA256="${EXPECTED_TARBALL_SHA256:-d83ddb730bc84d10ff98bb0877943fbc41234864bc1884dc2d175622624839c0}"
PIN_FILE="${LIVERSE_HOME}/.liverse-pin"

fail() { echo "VERIFY_FAIL: $1"; exit 1; }

command -v node >/dev/null || fail "node not found"
NODE_MAJOR="$(node -p 'process.versions.node.split(".")[0]')"
[ "${NODE_MAJOR}" -ge 22 ] || fail "node $(node --version) < 22"
echo "node=$(node --version) OK"

[ -f "${PIN_FILE}" ] || fail "pin file missing: ${PIN_FILE} (install not run or failed)"
grep -qx "sha=${LIVERSE_SHA}" "${PIN_FILE}" || fail "pin sha mismatch in ${PIN_FILE}: $(grep '^sha=' "${PIN_FILE}" || echo none) != ${LIVERSE_SHA}"
echo "pin sha=${LIVERSE_SHA} OK"

TARBALL_SHA256="$(grep '^tarball_sha256=' "${PIN_FILE}" | cut -d= -f2 || true)"
[ "${#TARBALL_SHA256}" -eq 64 ] || fail "tarball_sha256 missing/malformed in pin file"
case "${TARBALL_SHA256}" in *[!0-9a-f]*) fail "tarball_sha256 not lowercase hex";; esac
if [ -n "${EXPECTED_TARBALL_SHA256}" ]; then
  [ "${EXPECTED_TARBALL_SHA256}" = "${TARBALL_SHA256}" ] || fail "tarball sha256 ${TARBALL_SHA256} != expected ${EXPECTED_TARBALL_SHA256}"
  echo "tarball_sha256=${TARBALL_SHA256} matches expected OK"
else
  echo "tarball_sha256=${TARBALL_SHA256} recorded (set EXPECTED_TARBALL_SHA256 to enforce)"
fi

[ -x "${BIN_LINK}" ] || fail "liver not executable at ${BIN_LINK}"
VERSION_OUT="$("${BIN_LINK}" --version)" || fail "liver --version exited non-zero"
[ -n "${VERSION_OUT}" ] || fail "liver --version produced no output"
echo "liver --version: ${VERSION_OUT}"
echo "VERIFY_OK sha=${LIVERSE_SHA}"
