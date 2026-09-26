#!/usr/bin/env bash
set -euo pipefail

if ! cli_path="$(command -v playwright-cli)"; then
  echo "Error: playwright-cli is required on PATH; use the approved host installation owner." >&2
  exit 1
fi

has_session_flag="false"
for arg in "$@"; do
  case "$arg" in
    -s|-s=*|--session|--session=*)
      has_session_flag="true"
      break
      ;;
  esac
done

cmd=("$cli_path")
if [[ "$has_session_flag" != "true" && -n "${PLAYWRIGHT_CLI_SESSION:-}" ]]; then
  cmd+=("-s=${PLAYWRIGHT_CLI_SESSION}")
fi
cmd+=("$@")

exec "${cmd[@]}"
