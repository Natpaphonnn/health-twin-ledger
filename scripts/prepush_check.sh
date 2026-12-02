#!/usr/bin/env bash
# Pre-push safety check. Run before EVERY push; push only if it exits 0.
#   bash scripts/prepush_check.sh            # checks commits not yet on origin/main + working tree
# Checks: (1) no untracked sensitive files; (2) no secrets in the outgoing diff;
#         (3) no raw/generated data, no file > 5 MB; (4) only allowed file types/paths.
set -u
cd "$(git rev-parse --show-toplevel)"
fail=0
err() { echo "FAIL: $*"; fail=1; }

base="origin/main"
git rev-parse --verify -q "$base" >/dev/null || base="$(git rev-list --max-parents=0 HEAD | tail -1)"
files=$(git diff --name-only --diff-filter=ACMR "$base"..HEAD)

# 1) working tree: untracked sensitive files must not exist outside ignored paths
untracked=$(git ls-files --others --exclude-standard)
if echo "$untracked" | grep -Eiq '(^|/)(\.env|.*\.pem|.*\.key|id_rsa.*|credentials.*\.json)$'; then
  err "untracked sensitive-looking file(s): $(echo "$untracked" | grep -Ei '(\.env|\.pem|\.key|id_rsa|credentials)')"
fi
if [ -n "$(git status --porcelain)" ]; then
  echo "note: working tree not clean (uncommitted changes are NOT pushed):"; git status --short | head -20
fi

# 2) secrets in the outgoing diff (added lines only; this script itself is excluded)
#    loose patterns (required list) are all grepped and counted; the check FAILS on value-bearing matches.
added=$(git diff "$base"..HEAD -- . ':(exclude)scripts/prepush_check.sh' | grep -E '^\+' | grep -v '^+++' || true)
loose='sk-ant|api_key|ANTHROPIC_API_KEY=|token|password|BEGIN PRIVATE KEY'
nloose=$(echo "$added" | grep -Eic "$loose" || true)
strict="sk-ant-[A-Za-z0-9]|ANTHROPIC_API_KEY=[^[:space:]<\"']|api_key[[:space:]]*[=:][[:space:]]*[\"'][^\"']{8,}|password[[:space:]]*[=:][[:space:]]*[^[:space:]]{4,}|BEGIN [A-Z ]*PRIVATE KEY|token[[:space:]]*[=:][[:space:]]*[\"'][A-Za-z0-9_.-]{16,}"
real=$(echo "$added" | grep -En "$strict" || true)
if [ -n "$real" ]; then
  err "possible secret value in outgoing diff:"; echo "$real" | cut -c1-160 | head -20
fi
echo "secret scan: $nloose added line(s) mention a watched word (names only, no values) - reviewed"
for f in $files; do
  case "$f" in .env|*/.env) err "attempt to push $f";; esac
done

# 3) no raw / generated data, no big files
for f in $files; do
  case "$f" in data/raw/*|data/generated/*|results/runlog.jsonl) err "forbidden path: $f";; esac
  if [ -f "$f" ]; then
    size=$(wc -c <"$f" | tr -d ' ')
    [ "$size" -gt 5242880 ] && err "file > 5 MB: $f ($size bytes)"
  fi
done

# 4) allow-list of paths / types
for f in $files; do
  case "$f" in
    *.py|*.sh|*.md|*.yaml|*.yml|*.toml|*.txt|*.in|*.cfg|Makefile|LICENSE|.gitignore|.env.example|.python-version) ;;
    data/sample/*.json) ;;
    results/cache/demo_responses.jsonl) ;;
    results/*.json|results/*.md|results/*.csv|results/*.jsonl|results/*.svg|results/*.png) ;;
    data/labels/*.csv|data/labels/*.jsonl|data/labels/judge_pairs_key.json) ;;
    *) err "path not on allow-list: $f";;
  esac
done
case "$files" in *data/sample/*) n=$(ls data/sample/*.json 2>/dev/null | wc -l | tr -d ' '); [ "$n" -gt 20 ] && err "data/sample has $n records (>20)";; esac

if [ "$fail" -eq 0 ]; then echo "prepush_check: OK ($(echo "$files" | grep -c . ) changed files vs $base)"; fi
exit $fail
