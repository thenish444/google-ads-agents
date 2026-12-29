# Contributing

Thanks for helping make performance marketers faster *and* safer.

1. Fork, branch, and keep changes focused.
2. Python standard library only in core code. Optional integrations go behind extras and must default to dry-run.
3. Every agent must follow the approval rule: **agents research, monitor, draft and recommend; humans approve spend, claims and anything that goes live.**
4. Add or update `unittest` tests and sample data for new agents.
5. Run: `PYTHONPATH=src python3 -m unittest discover -s tests -v`
6. Never commit credentials, customer IDs, or real account exports. Synthetic data only.
