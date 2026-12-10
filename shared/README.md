# shared/

Anything you put here is meant to leave the workspace: a doc for your team, an update you'll paste into Slack, an export for a shared drive.

The guardrail (`scripts/guardrail.py`) checks every write into this folder. It blocks a file that contains a term from `.guardrail/blocklist.txt` or is marked `visibility: private`. Add more shared places in `.guardrail/shared-paths.txt`.
