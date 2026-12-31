#!/usr/bin/env bash
# Start a workflow, and try again when GitHub answers with an error: tools/start_job.sh render.yml -f storyboard=...
# 2026-12-31: one "HTTP 500" stopped the Kaggle doctor's own chain; the same hiccup after a render would have left the
# finished video unpublished. An error can come back although the job DID start, so before each new try we look for a
# run of that workflow made since we began (never two renders). Exits 1 after 4 failed tries: the run shows red.
set -u
wf="$1"
began=$(( $(date +%s) - 5 ))
for i in 1 2 3 4; do
  gh workflow run "$@" && exit 0
  [ "$i" = 4 ] && break
  sleep $(( i * ${START_JOB_WAIT:-15} ))
  new=$(gh run list -w "$wf" -e workflow_dispatch -L 5 --json createdAt --jq "[.[]|select((.createdAt|fromdate) >= $began)]|length" 2>/dev/null || echo "?")
  case "$new" in
    0) echo "start of $wf failed (try $i); trying again" ;;
    "?"|"") echo "start of $wf failed (try $i) and GitHub's list does not answer; trying again" ;;
    *) echo "$wf did start, although GitHub answered with an error"; exit 0 ;;
  esac
done
echo "::error::could not start $wf after 4 tries"
exit 1
