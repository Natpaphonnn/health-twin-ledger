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
pattern='sk-ant|api_key|ANTHROPIC_API_KEY=|token|password|BEGIN PRIVATE KEY'
hits=$(git diff "$base"..HEAD -- . ':(exclude)scripts/prepush_check.sh' | grep -E '^\+' | grep -v '^+++' | grep -Ein "$pattern" || true)
if [ -n "$hits" ]; then
  # allow known-safe lines: config/code that *names* the env var or token counters, never a value
  real=$(echo "$hits" | grep -Eiv 'ANTHROPIC_API_KEY=\s*$|ANTHROPIC_API_KEY=<|ANTHROPIC_API_KEY=your|_tokens|tokens\b|token_|tokeni[sz]|max_tokens|output_tokens|input_tokens|tokens_|"token"\s*:\s*null|api_key=None|api_key: *null' || true)
  if [ -n "$real" ]; then
    err "possible secret in outgoing diff:"; echo "$real" | head -20
  fi
fi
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
    data/labels/*.csv|data/labels/*.jsonl) ;;
    *) err "path not on allow-list: $f";;
  esac
done
case "$files" in *data/sample/*) n=$(ls data/sample/*.json 2>/dev/null | wc -l | tr -d ' '); [ "$n" -gt 20 ] && err "data/sample has $n records (>20)";; esac

if [ "$fail" -eq 0 ]; then echo "prepush_check: OK ($(echo "$files" | grep -c . ) changed files vs $base)"; fi
exit $fail
