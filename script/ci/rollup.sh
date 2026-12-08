#!/usr/bin/env bash
set -eu

if (( $# == 0 )); then
  echo "No required job results" >&2
  exit 1
fi
for result in "$@"; do
  if [[ "$result" != success ]]; then
    echo "Required job result: $result" >&2
    exit 1
  fi
done
