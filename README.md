# Coding agents lab

The practice project for the short course **[Working with coding agents](https://coding-agents-course.vercel.app)**.

It's a toy triage toolkit. It reads a patient's vital signs, flags the worrying ones, and gives a colour:
green, yellow or red. It's teaching code, so please don't use it on real patients.

## Get your own copy

```bash
git clone https://github.com/kalk-ak/coding-agents-lab.git clinic-lab
cd clinic-lab
python3 -m venv .venv && .venv/bin/pip install pytest
.venv/bin/python -m pytest -q
```

You can also click **Use this template** at the top of this page to make your own copy on GitHub, then
clone that.

You should see `1 failed, 10 passed`. That failure is on purpose, and Lesson 3 fixes it. A couple of other
bugs hide where no test looks yet. Lesson 6 finds them.

## What's inside

```
clinic/            the code
tests/             the tests
docs/SPEC.md       what the code should do (the source of truth)
docs/TODO.md       a to-do list for the loop in Lesson 7
data/patients.csv  eight made-up patients
scripts/           the loop script for Lesson 7
```
