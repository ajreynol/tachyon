#!/usr/bin/env bash

# All inputs are explicit arguments (the drivers pass them); nothing is read from
# the environment or from the host conf, so a run is fully described by its
# command line.
#   -b BINARY   solver binary to run (required)
#   -s SIG      Cpc.eo signature to include in the proof  (ignored here)
#   -e ETHOS    ethos binary  (ignored here)
#   -l LOGOS    logos binary  (ignored here)
# followed by BENCHMARK [solver options...]
BIN=""; SIG=""; ETHOS=""; LOGOS=""
while [ $# -gt 0 ]; do
  case "$1" in
    -b) BIN=$2; shift 2 ;;
    -s) SIG=$2; shift 2 ;;
    -e) ETHOS=$2; shift 2 ;;
    -l) LOGOS=$2; shift 2 ;;
    --) shift; break ;;
    -*) echo "$(basename "$0"): unknown option $1" >&2; exit 2 ;;
    *) break ;;
  esac
done
[ -n "$BIN" ] || { echo "$(basename "$0"): -b is required" >&2; exit 2; }
[ $# -ge 1 ] || { echo "$(basename "$0"): no benchmark given" >&2; exit 2; }
BENCH=$1

# Why a failure happened is recorded to $HEURESIS_ERRLOG when the drivers set
# it.  Keep it out of the result token.  tools/heuresis/verus/reports/gap
# has a fixed column list (solved/sat/unsat/unknown/timeout/error), so a token
# like "error-segfault" would be counted in no column and the benchmark would
# quietly leave the accounting.  The token stays "error"; the reason goes here.
log_reason() {
  [ -n "${HEURESIS_ERRLOG:-}" ] || return 0
  printf '%s\t%s\n' "$1" "$(printf '%s' "$2" | head -1 | tr -d '\t' | cut -c1-200)" >> "$HEURESIS_ERRLOG"
}

function trywith {
  limit=$1; shift;
  result="$({ ulimit -S -t "$limit"; $BIN "$@"; } 2>&1)"
  status=$?
  if [[ -z "$result" ]]; then
    # No output at all is almost always a crash (a segfault prints nothing).
    # The token stays "none" so no recorded number moves; the reason is logged.
    echo "none"
    if [ "$status" -gt 128 ]; then
      log_reason "$BENCH" "no output; killed by signal $((status - 128)) (exit status $status)"
    else
      log_reason "$BENCH" "no output; exit status $status"
    fi
    exit
  fi
  case "$result" in
    sat|unsat|unknown|incomplete-unsat|incomplete-eo-unsat|unsupported) echo "$result"; exit 0;;
    *)
      # maybe incremental
      if echo "$result" | grep -vqE '^(sat|unsat|unsupported)$'; then
        echo "error"
        log_reason "$BENCH" "$result"
      else
        echo "success"
      fi
  esac
}

trywith 1800 $@
