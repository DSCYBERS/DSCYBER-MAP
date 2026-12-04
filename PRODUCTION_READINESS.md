# Production readiness

Status: NOT RELEASE VERIFIED. Existing README badges are historical claims, not evidence of a passing build.

The localhost lab intentionally simulates errors; it is not a database or a vulnerability verification oracle. Threat monitor output inspected on main is hardcoded and must not be reported as observed findings.

## Release gates

- Run `python -m unittest discover -s tests -v` from repository root.
- Record exact commit, test results and limitations.
- Keep simulation distinct from imported, observed and manually confirmed evidence.
- For a defensive assessment workflow, require written scope and use only approved assets. Prefer offline evidence review, remediation and secure coding regression checks.
- Never store credentials or client data in Git. Review existing history and rotate any exposed secrets if applicable.
- Review dependency versions and licensing before distributing.

The current branch hardens the local fixture only; it does not validate or enable exploitation, evasion, persistence or data extraction. Do not deploy the lab on a public interface.
