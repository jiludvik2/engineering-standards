#!/bin/sh
# Run from any directory within the target Git checkout.
set -eu

case "${1-}" in
    staged|history) ;;
    *) echo "Usage: check-secrets.sh staged|history" >&2; exit 2 ;;
esac
[ "$#" -eq 1 ] || { echo "Unexpected arguments" >&2; exit 2; }

mode=$1
scanner=${BETTERLEAKS_BIN:-betterleaks}
raw_version=$("$scanner" version) || { echo "Betterleaks is unavailable" >&2; exit 2; }
version=${raw_version#v}
case "$version" in
    [0-9]*.[0-9]*.[0-9]*) ;;
    *)
        echo "Unrecognized Betterleaks version: $raw_version" >&2
        exit 2
        ;;
esac
major=${version%%.*}
rest=${version#*.}
minor=${rest%%.*}
patch=${rest#*.}
[ -n "$major" ] && [ -n "$minor" ] && [ -n "$patch" ] || {
    echo "Unrecognized Betterleaks version: $raw_version" >&2
    exit 2
}
case "$major$minor$patch" in
    *[!0-9]*)
        echo "Unrecognized Betterleaks version: $raw_version" >&2
        exit 2
        ;;
esac

min_major=1
min_minor=10
min_patch=1
if [ -n "${BETTERLEAKS_REQUIRED_VERSION-}" ]; then
    required_version=${BETTERLEAKS_REQUIRED_VERSION#v}
    if [ "$version" != "$required_version" ]; then
        echo "Betterleaks $required_version required; installed: $raw_version" >&2
        exit 2
    fi
else
    version_ok=0
    if [ "$major" -eq "$min_major" ]; then
        if [ "$minor" -gt "$min_minor" ] || { [ "$minor" -eq "$min_minor" ] && [ "$patch" -ge "$min_patch" ]; }; then
            version_ok=1
        fi
    fi
    if [ "$version_ok" -ne 1 ]; then
        echo "Betterleaks >= $min_major.$min_minor.$min_patch (< 2.0.0) required; installed: $raw_version" >&2
        exit 2
    fi
fi

config_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
config="$config_dir/betterleaks.toml"
"$scanner" config check "$config" >/dev/null
root=$(git rev-parse --show-toplevel)
cd "$root"

# Explicit config and flags take precedence over inherited scanner configuration.
set -- git "$root" --config "$config" --redact=100 --validation=false \
    --ignore-gitleaks-allow --no-banner --no-color
if [ "$mode" = staged ]; then
    exec "$scanner" "$@" --pre-commit --staged </dev/null
fi
# All reachable local history is deliberately conservative, including new branches.
exec "$scanner" "$@" --log-opts='--all HEAD' </dev/null
