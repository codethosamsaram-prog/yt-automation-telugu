#!/usr/bin/env bash
# Push the current branch with pull --rebase retries (2026-12-20 watchdog work). Several workflows push to main at
# once (doctor, renders, ledgers), and `git push || true` silently lost the loser's commit: a Modal spend entry, a
# held-board record, an upload's history line. Exits 1 after 5 failed tries so the run shows red and the watchdog
# reports it.
set -u
for i in 1 2 3 4 5; do
  git pull -q --rebase -X theirs && git push -q && exit 0
  echo "push attempt $i failed; retrying"
  git rebase --abort 2>/dev/null
  sleep $((i * 8))
done
echo "::error::push failed after 5 tries"
exit 1
