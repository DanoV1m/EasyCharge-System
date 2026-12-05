# Changelog

## [1.1.0] - 2026-12-05

### Security & Memory Safety
- Zero-initialized `Port` allocations with `calloc(1, sizeof(Port))` in `src/Port.c` and cleared `chargeStartTime` upon port release in `src/Station.c`, eliminating uninitialized date writes to `data/Ports.txt`.
- Added `scanf` return checks and `EOF` buffer cleanup in `chargeCar` and `checkCarStatus`, `NULL` guard for `localtime`, `tm_isdst = -1` before `mktime`, and `createStation` / `portType` bounds checks.
- Removed unused `typeStr` variable in `reportStStat` so the codebase compiles cleanly under `-std=c11 -Wall -Wextra -Werror`.

### Build, CI & Repository Hygiene
- Upgraded `Makefile` with `-std=c11 -Wall -Wextra -Werror`, `sanitize`, and `test` targets.
- Updated `.github/workflows/c-checks.yml` to run on `main` and pull requests with `-Werror` on Linux (ASan + UBSan) and Windows (MinGW GCC).
- Expanded `tests/test_persistence.py` with zero-initialized port checks, full charge/stop/billing roundtrips, and mid-prompt `EOF` safety checks.
- Added `.gitignore`, `LICENSE` (MIT), `SECURITY.md`, `CONTRIBUTING.md`, and dark-mode SVG architecture diagrams (`docs/assets/`).

## [1.0.0] - Initial Portfolio Release
- Core C11 EV charging station simulator with Station/Car BSTs, Port linked lists, FIFO queues, staged CSV persistence, and interactive offline HTML lab.
