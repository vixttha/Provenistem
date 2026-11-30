#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 ]]; then
  printf 'Usage: bash scripts/build-archives.sh GRAPHIFY_KIT OUTPUT_DIR\n' >&2
  exit 2
fi

workspace="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
kit="$(cd "$1" && pwd)"
mkdir -p "$2"
output="$(cd "$2" && pwd)"
if [[ -n "$(find "$output" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
  printf 'Select an empty output directory.\n' >&2
  exit 2
fi

project=vixttha/Provenistem
archive="$output/archive"
source_repo="$(mktemp -d)"
trap 'rm -rf -- "$source_repo"' EXIT
git -C "$source_repo" init -q
export GRAPHIFY_QUERY_LOG_DISABLE=1
export PYTHONHASHSEED=0

versions=(v0.0.1 v0.0.2 v0.0.2.1 v0.0.2.2 v0.0.2.3 v0.0.2.4 v0.0.2.5 v0.0.2.6 v0.0.2.7 v0.0.2.8 v0.0.2.9 v0.0.2.10 v0.0.2.11 v0.0.2.12 v0.0.2.13 v0.0.2.14 v0.0.2.15 v0.0.2.16)
for version in "${versions[@]}"; do
  manifest="$workspace/manifests/$version.json"
  source="$(jq -er '.source_commit | select(test("^[a-f0-9]{40}$"))' "$manifest")"
  git -C "$source_repo" fetch -q --no-tags --depth=1 \
    "https://github.com/$project.git" "$source"
  test "$(git -C "$source_repo" rev-parse FETCH_HEAD)" = "$source"

  evidence="$output/$version"
  (
    cd "$source_repo"
    python "$kit/evidence_map.py" "$manifest" "$evidence"
    python "$kit/evidence_map.py" "$manifest" "$evidence" --check
  )

  node "$workspace/veraphifiy.mjs" import \
    --archive "$archive" --project "$project" --version "$version" \
    --source "$source" --checkout "$source_repo" --evidence "$evidence" \
    > "$evidence/import.json"
  digest="$(jq -er '.archive_sha256 | select(test("^[a-f0-9]{64}$"))' "$evidence/import.json")"
  pins=(--archive "$archive" --project "$project" --version "$version"
    --source "$source" --archive-sha256 "$digest")
  node "$workspace/veraphifiy.mjs" verify "${pins[@]}" > "$evidence/verify.json"
  lookup_id=generated-indexes
  if [[ "$version" == v0.0.2.5 ]]; then lookup_id=workspace-replay; fi
  node "$workspace/veraphifiy.mjs" lookup "${pins[@]}" --feature "feature:$lookup_id" \
    > "$evidence/lookup.json"

  source_path="$(jq -er --arg id "$lookup_id" '.features[] | select(.id == $id) | .implemented_in[0].path' "$manifest")"
  anchor="$(jq -er --arg id "$lookup_id" '.features[] | select(.id == $id) | .implemented_in[0].anchor' "$manifest")"
  source_line="$(git -C "$source_repo" show "$source:$source_path" \
    | awk -v anchor="$anchor" '{line=$0; sub(/^[[:space:]]+/, "", line); sub(/[[:space:]]+$/, "", line); if (line == anchor) print NR}')"
  [[ "$source_line" =~ ^[0-9]+$ ]]
  jq -e --arg source "$source" --arg version "$version" --arg path "$source_path" \
    --argjson line "$source_line" \
    '.source == $source and .version == $version and .citations == [{path: $path, line: $line}]' \
    "$evidence/lookup.json" > /dev/null
  printf '%s verified at %s; index implementation %s:%s\n' "$version" "$source" "$source_path" "$source_line"

  if [[ -f "$source_repo/prior-archives.sha256" ]]; then
    sha256sum -c "$source_repo/prior-archives.sha256"
  fi
  sha256sum "$archive"/*.json > "$source_repo/prior-archives.sha256"
done

(
  cd "$output"
  find archive "${versions[@]}" -type f -print0 \
    | sort -z | xargs -0 sha256sum | tee SHA256SUMS
)
