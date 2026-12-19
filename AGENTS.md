# Engineering Agent Standard v1.0

## Scope and change control
- These instructions apply throughout this repository; read any more-specific AGENTS.md before editing its subtree. Follow explicit owner authorization and higher-priority instructions.
- Read README, relevant engineering docs, existing tests and CI before changing code. Identify the base commit, affected files, assumptions and risks; make the smallest justified change.
- Work only on an explicitly approved development branch. Never change the default or production branch, merge, enable auto-merge, release, deploy, publish, change access, connect services, or edit another repository without separate explicit owner approval.
- Before creating a branch, pushing or opening a PR, inspect workflow triggers, deployment configuration and known hosting integrations. If a connected host's branch/preview policy is unknown or an unintended deployment is possible, stop and report the blocker; do not alter deployment settings.
- Never commit credentials, private data, local configuration, or generated secrets. Use synthetic fixtures and least privilege. Do not run unreviewed scripts or weaken security or tests to obtain a passing result.
- Preserve existing licenses, attribution, documented limitations, and verified historical results. Do not invent performance measurements, hardware validation, academic credentials, or test outcomes.

## Quality gate
- Validate equations, units, assumptions, ranges, boundary conditions and numerical tolerances wherever applicable. Add focused regression tests for changed behavior; preserve backward compatibility unless approved.
- Run the relevant commands below and the repository's CI-equivalent checks. Distinguish passed, failed, skipped and not run; record actual commands and environment. Never claim success from inspection alone.
- Inspect the final diff for scope, secrets, unintended generated files, documentation accuracy and deployment risk. Use a draft PR for owner review, with base/head SHA, summary, validation evidence, known limitations and rollback instructions. Do not merge it.
- Do not treat this file as a security enforcement mechanism: branch rules, CI and deployment controls remain independent.

## EasyCharge-specific guidance
- Educational C EV charging simulator, not a production charging service. Sources in src/, headers in include/, fixtures in data/, engineering documentation in docs/.
- Preserve ownership/lifetime rules, queue invariants, BST ordering and deletion, unique identifiers, referential integrity, bounded parsing and EOF/error handling. Check allocation and I/O failures. Never test against irreplaceable data.
- Stage persistence outputs safely; distinguish per-file replacement from group atomicity and crash durability. Test missing/malformed data, duplicates, invalid assignments, two-child deletion and staging failures. Keep Windows/POSIX behavior explicit.
- Build: `make`. CI Linux: `gcc -std=c11 -Wall -Wextra -g -fsanitize=address,undefined -Iinclude src/*.c -lm -o /tmp/easycharge`; `python3 tests/test_persistence.py /tmp/easycharge`. Run smoke CLI from a disposable data copy as specified in .github/workflows/c-checks.yml. Windows: follow the GCC and persistence commands in that workflow.
- Do not assert transactional storage, physical charger compatibility or production readiness without independent evidence.
