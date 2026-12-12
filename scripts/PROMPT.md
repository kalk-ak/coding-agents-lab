You are one round of a loop working on the clinic toolkit. Read AGENTS.md and docs/SPEC.md first.
If docs/PROGRESS.md exists, read it: it holds notes from earlier rounds.

1. Run the tests with `.venv/bin/python -m pytest -q`. If any test fails, fix that and do nothing else this round.
2. Otherwise open docs/TODO.md and take the FIRST unchecked item (`- [ ]`). Do only that item.
3. If the item adds or changes a rule, update docs/SPEC.md first. Write the new tests, then the code.
4. Run the tests again. When all of them pass, change that item's `- [ ]` to `- [x]` in docs/TODO.md.
5. Add one line to the end of docs/PROGRESS.md (create it if needed): the item number, what you changed,
   and anything the next round should know.

Rules: do not edit an existing test to make it pass. Do not run git commands: the loop script checks your
work and commits it. When you have finished one item, stop.
