#!/usr/bin/env bash

for file in README.md docs/product.md; do
  if [ ! -s "$file" ]; then
    printf 'FAIL: missing or empty file: %s\n' "$file"
    exit 1
  fi
done

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  printf 'FAIL: not inside a Git repository\n'
  exit 1
fi

printf 'PASS: project documents exist and Git is initialized\n'
