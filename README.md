<div align="center">

<img src="docs/assets/banner.svg" alt="EasyCharge System — C11 EV Charging Station Simulator" width="960">

# EasyCharge System

**EV Charging Station Management Simulator in C11 — Binary Search Trees, Linked Lists, FIFO Queues, and Staged CSV Persistence.**

[![C build and smoke test](https://github.com/DanoV1m/EasyCharge-System/actions/workflows/c-checks.yml/badge.svg?style=flat-square)](https://github.com/DanoV1m/EasyCharge-System/actions/workflows/c-checks.yml)
![Language](https://img.shields.io/badge/Language-C11-00599C?style=flat-square&logo=c&logoColor=white)
![Flags](https://img.shields.io/badge/Build-Wall_%7C_Wextra_%7C_Werror-1E293B?style=flat-square)
![Sanitizers](https://img.shields.io/badge/Sanitizers-ASan_%2B_UBSan-10B981?style=flat-square)
![Platforms](https://img.shields.io/badge/Platforms-Linux_%7C_Windows-3B82F6?style=flat-square)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=flat-square)](LICENSE)

<br>

[![Interactive Lab](https://img.shields.io/badge/%E2%96%B6_Interactive_Lab-10B981?style=for-the-badge)](#interactive-station-lab)
[![Quick Start](https://img.shields.io/badge/Quick_Start-1E293B?style=for-the-badge)](#try-it-with-synthetic-data)
[![CLI Operations](https://img.shields.io/badge/CLI_Operations-1E293B?style=for-the-badge)](#interactive-cli-operations)
[![Architecture](https://img.shields.io/badge/Architecture-1E293B?style=for-the-badge)](#system-architecture)
[![Security](https://img.shields.io/badge/Security-1E293B?style=for-the-badge)](SECURITY.md)

</div>

---

## Interactive Station Lab

Watch vehicles arrive, charge, and move through the waiting queue while the corresponding C source lines are highlighted beside the live animation:

1. Open [`examples/easycharge-station-lab.html`](examples/easycharge-station-lab.html) in GitHub and select **Download raw file**.
2. Open the downloaded HTML file in any browser and click **Start automatic simulation** (supports pause, single-step, and custom scenarios offline).

---

## Try It with Synthetic Data

Build with strict warnings (`-std=c11 -Wall -Wextra -Werror`) and run the disposable demo (`examples/safe_demo.py`) and regression suite (`tests/test_persistence.py`) in an isolated temporary workspace without touching `data/`:

**Linux / macOS (POSIX):**
```sh
make test
```

Or compile and run manually with AddressSanitizer + UndefinedBehaviorSanitizer:
```sh
demo_bin_dir=$(mktemp -d)
gcc -std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined \
  -Iinclude src/*.c -lm -o "$demo_bin_dir/easycharge"
python3 examples/safe_demo.py "$demo_bin_dir/easycharge"
python3 tests/test_persistence.py "$demo_bin_dir/easycharge"
```

**Windows (PowerShell with MinGW GCC & Python 3):**
```powershell
$demoBin = Join-Path ([IO.Path]::GetTempPath()) "easycharge-test.exe"
$sources = Get-ChildItem src/*.c | ForEach-Object FullName
gcc -std=c11 -Wall -Wextra -Werror -Iinclude @sources -lm -o $demoBin
if ($LASTEXITCODE -ne 0) { throw "EasyCharge build failed" }
python examples/safe_demo.py $demoBin
python tests/test_persistence.py $demoBin
```

Expected output:
```text
PASS: DEMO101 occupies station 42, port 1; DEMO102 is in its queue.
PASS: a fresh app process restored both records.
PASS: All 7 persistence, port-lifecycle, EOF-safety, and BST regression checks passed.
```

---

## Interactive CLI Operations

| Category | Menu Options | Capabilities |
| :--- | :--- | :--- |
| **Charging & Queue** | `2` Charge · `3` Status · `4` Stop · `10` Auto-Release | Auto-registers vehicles, assigns matching `FAST`/`MID`/`SLOW` ports, queues on contention, bills by duration, and releases sessions >120 min. |
| **Station Operations** | `1` Nearest · `5` List All · `6` Station Cars · `7` Stats | Euclidean nearest-station search, in-order BST display, queue inspection, and per-station port utilization breakdown. |
| **Port & Lifecycle** | `9` Add Port · `11` Remove Faulty · `12` Remove Customer · `13` Close Station | Dynamic port creation, `OUT_OF_ORDER` cleanup, safe queue unlinking, and 2-child BST node deletion. |
| **Analytics & Exit** | `8` Top 5 Customers · `0` Save & Exit | `qsort` payment leaderboard, staged CSV flush (`data/*.txt`), and full heap teardown. |

---

## Data Structures & Complexity

| Entity | Data Structure | Key Operations & Complexity | Source |
| :--- | :--- | :--- | :--- |
| **Stations** | Binary Search Tree (`Station`) | Lookup by ID, nearest-station Euclidean search, 2-child deletion — $O(h)$ | [`src/Station.c`](src/Station.c) |
| **Customers** | Binary Search Tree (`tCar`) | License lookup, top-5 payment ranking (`qsort`), 2-child deletion — $O(h)$ / $O(n \log n)$ | [`src/Car.c`](src/Car.c) |
| **Charging Ports** | Singly Linked List (`Port`) | Per-station `FAST`/`MID`/`SLOW` ports, auto-assignment, removal — $O(p)$ | [`src/Port.c`](src/Port.c) |
| **Waiting Queue** | FIFO Linked Queue (`CarQueue`) | Constant-time `enqueue` / `dequeue` with type-matched dispatch | [`src/Queue.c`](src/Queue.c) |
| **Persistence** | Staged CSV Files (`data/*.txt`) | Referential startup validation + `.tmp` staged replacement (`rename` / `MoveFileExA`) | [`src/System.c`](src/System.c) |

---

## System Architecture

<div align="center">

<img src="docs/assets/system-architecture.svg" alt="EasyCharge System Layered Architecture" width="940">

<br>

<img src="docs/assets/entity-relationship.svg" alt="EasyCharge In-Memory Entity Relationships" width="940">

</div>

---

## Charging Workflow & Algorithms

<div align="center">

<img src="docs/assets/charging-queue-flow.svg" alt="Charging Workflow and FIFO Queue State Machine" width="940">

<br>

<img src="docs/assets/bst-deletion-logic.svg" alt="Two-Child BST Deletion and Nearest Station Euclidean Search" width="940">

<br>

<img src="docs/assets/persistence-pipeline.svg" alt="Startup Validation and Staged CSV Persistence Pipeline" width="940">

</div>

---

## Security, Memory Safety & Validation

- **Zero-Warning C11 + Sanitizers**: Compiles cleanly under `-std=c11 -Wall -Wextra -Werror` and is verified in CI with **AddressSanitizer** and **UndefinedBehaviorSanitizer** (`-fsanitize=address,undefined`).
- **Input & Allocation Hardening**: Bounded `scanf`/`sscanf` field widths, checked return values on interactive prompts (safe against mid-prompt `EOF`), zero-initialized port records via `calloc`, and full BST/list/queue cleanup on exit.
- **Startup Referential Integrity**: Aborts without modifying disk state if required CSV files are missing, malformed, contain duplicate IDs, or reference non-existent stations/cars.
- **Persistence Scope**: All four output files are staged (`.tmp`) before replacement (`rename` on POSIX, `MoveFileExA` on Windows); multi-file crash atomicity is documented as an educational limitation. See [`SECURITY.md`](SECURITY.md).

---

## Repository Structure

```text
EasyCharge-System/
├── include/                 # C headers (Car.h, Defs.h, Port.h, Queue.h, Station.h, System.h)
├── src/                     # Modular C11 implementation (Main, System, Station, Car, Port, Queue)
├── tests/                   # CLI & persistence regression suite (test_persistence.py)
├── examples/                # Offline interactive HTML lab & disposable safe_demo.py
├── data/                    # Sample CSV state files (Stations, Ports, Cars, LineOfCars)
├── docs/                    # Architecture notes, dark-mode SVG assets & workflow diagrams
├── .github/workflows/       # Cross-platform CI (Ubuntu ASan/UBSan + Windows MinGW)
├── Makefile                 # Strict C11 build, sanitize, and test targets
├── SECURITY.md              # Memory-safety & input-validation policy
├── CONTRIBUTING.md          # Contributor build & verification guide
├── CHANGELOG.md             # Release history (v1.0.0 → v1.1.0)
└── LICENSE                  # MIT License
```

### Documentation Hub

| Architecture & Logic | System Operations | Data & Governance |
| :--- | :--- | :--- |
| [System Architecture](docs/SYSTEM_ARCHITECTURE.md) | [Charging Workflow](docs/CHARGING_WORKFLOW.md) | [Data Persistence](docs/DATA_PERSISTENCE.md) |
| [Data Structures](docs/DATA_STRUCTURES.md) | [Station Management](docs/STATION_MANAGEMENT.md) | [File Formats](docs/DATA_FILES_AND_FORMATS.md) |
| [Entity Relationships](docs/ENTITY_RELATIONSHIPS.md) | [Queue Management](docs/QUEUE_MANAGEMENT.md) | [Build System](docs/BUILD_SYSTEM.md) |
| [Implementation Details](docs/IMPLEMENTATION_DETAILS.md) | [Customer Management](docs/CUSTOMER_MANAGEMENT.md) | [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) |

---

<div align="center">
<sub>Educational C11 simulator licensed under <a href="LICENSE">MIT</a> · Built by <strong>Idan Vimenetz</strong> — B.Sc. Student in Electrical &amp; Electronics Engineering</sub>
</div>
