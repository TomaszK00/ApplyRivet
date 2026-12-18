# Contributing to ApplyRivet

Use English and fictional examples. Read [privacy guidance](PRIVACY.md) and [conduct expectations](CODE_OF_CONDUCT.md). Report sensitive concerns through [private channels](SECURITY.md).

1. Fork the repository and create a topic branch. Set your local Git identity to your GitHub noreply address.
2. Install the optional privacy hook with `python3 -I protect.py --install`. Review existing hooks first. Never put personal documents in a checkout.
3. Edit SKILL.md and the relevant references as the source of truth. If a path is new, review its contents before adding it to the explicit list in protect.py.
4. Review the complete policy diff and all safety rules before changing REVIEWED in test_applyrivet.py. Use Python 3.10 or later. Run `python3 -I test_applyrivet.py`, `python3 -I build.py` and `python3 -I protect.py` after staging. Keep generated archives out of Git.
5. Exercise changed behaviours with the [evaluation protocol](docs/benchmarks.md). Include a fictional example, expected output and checks in the pull request.

Contributions must be yours to share under the [noncommercial terms](LICENSE). Do not introduce analytics, account requirements or automatic consent.
