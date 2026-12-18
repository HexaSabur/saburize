# Contributing to Saburize

Use Python 3.10 or newer in a fresh virtual environment. From the repository root run:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The tests exercise job history, file isolation and event formatting with in-memory fixtures. They require no API keys. Use a clean checkout without saved connections.

## Reporting a problem

Include the Python version, operating system, steps, expected result and actual result. For a dashboard issue, include the Turkish label of the affected control. Replace personal briefs and credentials with fictional examples.

## Proposing a change

Create a branch from main. Keep each pull request focused on one behavior. Include a regression test for a bug fix and list the checks you ran. For visual changes, add a screenshot with all connection details hidden.

Starting a real generation job sends input to a provider and attempts a public Surge deployment. Use mocks for provider and deployment calls in tests. Keep baglantilar.json, .env files and generated customer sites out of commits. Review staged files with `git diff --cached` before pushing.
