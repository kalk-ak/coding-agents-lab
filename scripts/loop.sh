#!/usr/bin/env bash
# loop.sh: a small, safe agent loop for the clinic lab (Lesson 7).
#
# Every round starts a FRESH agent with the same prompt (scripts/PROMPT.md), which tells it to do
# one item of docs/TODO.md. Then this script, not the agent, runs the tests and commits the round
# only if they pass. It stops when the TODO list is done, after MAX_ROUNDS rounds, or after two
# failed rounds in a row.
#
# Usage:  scripts/loop.sh claude|codex|opencode [max_rounds]
set -euo pipefail

AGENT="${1:-}"
MAX_ROUNDS="${2:-5}"
TEST_CMD=(.venv/bin/python -m pytest -q)

case "$AGENT" in
  claude | codex | opencode) ;;
  *)
    echo "usage: scripts/loop.sh claude|codex|opencode [max_rounds]" >&2
    exit 1
    ;;
esac

PROMPT="$(cat scripts/PROMPT.md)"

run_agent() {
  case "$AGENT" in
    claude)
      # -p runs one task and exits. Edits are allowed; the only shell command allowed is the tests.
      claude -p "$PROMPT" --permission-mode acceptEdits \
        --allowedTools "Bash(.venv/bin/python -m pytest *)"
      ;;
    codex)
      # exec runs one task and exits. The sandbox lets it write inside this folder only.
      codex exec --sandbox workspace-write "$PROMPT"
      ;;
    opencode)
      # run sends one message and exits. --auto approves what opencode.json does not deny.
      opencode run --auto "$PROMPT"
      ;;
  esac
}

count_open_items() {
  grep -c '^- \[ \]' docs/TODO.md || true
}

# Start from a clean, committed state so each round's changes can be told apart.
if [ -n "$(git status --porcelain)" ]; then
  echo "Commit or stash your changes first: git status is not clean." >&2
  exit 1
fi

mkdir -p logs
failures_in_a_row=0
for round in $(seq 1 "$MAX_ROUNDS"); do
  open_before=$(count_open_items)
  if [ "$open_before" -eq 0 ]; then
    echo "Done: every TODO item is checked."
    exit 0
  fi

  echo "=== Round $round/$MAX_ROUNDS: $open_before item(s) left ==="
  # </dev/null: the agent gets the prompt only, never your keyboard.
  if ! run_agent < /dev/null > "logs/round_$round.log" 2>&1; then
    echo "  the agent exited with an error (see logs/round_$round.log)"
  fi

  # The gate: the tests, not the agent's own report, decide whether this round counts.
  if "${TEST_CMD[@]}" > "logs/tests_$round.log" 2>&1; then
    open_after=$(count_open_items)
    git add -A
    git commit -q -m "loop round $round ($AGENT): $((open_before - open_after)) item(s) done" || true
    echo "  tests pass, round committed. Items left: $open_after"
    failures_in_a_row=0
  else
    failures_in_a_row=$((failures_in_a_row + 1))
    echo "  tests FAIL (see logs/tests_$round.log). Nothing committed."
    if [ "$failures_in_a_row" -ge 2 ]; then
      echo "Stopping: two failed rounds in a row. Time for a human to look." >&2
      exit 1
    fi
  fi
done
echo "Stopped: reached the round limit ($MAX_ROUNDS)."
