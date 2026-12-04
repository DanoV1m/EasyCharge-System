# EasyCharge System
![Language](https://img.shields.io/badge/Language-C-blue.svg)
![Status](https://img.shields.io/badge/Status-Review_candidate-blue.svg)
![Field](https://img.shields.io/badge/Field-Electrical%20Engineering-orange.svg)

**An educational EV charging station management simulator demonstrating C data structures and file persistence.**

[Download the interactive simulator](#interactive-station-lab) · [Run the native C demo](#try-it-with-synthetic-data) · [System architecture](docs/SYSTEM_ARCHITECTURE.md)

---

## Interactive Station Lab

Watch vehicles arrive, charge, and move through the queue while the related C source lines are highlighted beside the animation.

1. Open [`easycharge-station-lab.html`](examples/easycharge-station-lab.html) in GitHub and choose **Download raw file**.
2. Open the downloaded file in your browser and select **Start automatic simulation**. You can pause, advance one step at a time, or try your own scenario.

The lab is a self-contained HTML file with synthetic data and works offline. The interactive model runs in JavaScript; the automatic walkthrough also shows recorded output from the native C program. No installation or hardware is required.

---

## Try it with synthetic data

Use GCC and Python 3. Run these commands from the repository root.

**Linux (POSIX shell):**

```sh
demo_bin_dir=$(mktemp -d)
gcc -std=c11 -Wall -Wextra -Iinclude src/*.c -lm -o "$demo_bin_dir/easycharge"
python3 examples/safe_demo.py "$demo_bin_dir/easycharge"
```

**Windows (PowerShell, with MinGW GCC and Python 3 on PATH):**

```powershell
$demoBin = Join-Path ([IO.Path]::GetTempPath()) ("easycharge-" + [guid]::NewGuid().ToString("N") + ".exe")
$sources = Get-ChildItem src/*.c | ForEach-Object FullName
gcc -std=c11 -Wall -Wextra -Iinclude @sources -lm -o $demoBin
if ($LASTEXITCODE -ne 0) { throw "EasyCharge build failed" }
python examples/safe_demo.py $demoBin
```

At station **42**, the first invented vehicle occupies the only FAST port and the second enters the queue. The script then starts a fresh EasyCharge process and verifies that both records persist. It creates the input files from scratch in its own temporary workspace; it does not load or overwrite the repository’s `data/` folder.

To explore the interactive menu, build with `make` and launch the executable from a disposable working directory with a separate `data/` directory. Do not treat this CLI as a production EV charging service.

Expected output:

```text
PASS: DEMO101 occupies station 42, port 1; DEMO102 is in its queue.
PASS: a fresh app process restored both records.
```

The scenario passed on Linux and Windows. This is a normal-restart simulation, not a test on physical chargers.

---

## A Personal Note
As a first-year **Electrical Engineering** student, this was my final project for the "Advanced C Programming" course. My goal was to transform a university assignment into a professionally structured and well-documented portfolio piece.

---

## Documentation Hub
Explore the detailed engineering and system documentation:

|  Architecture & Logic |  System Operations |  Data & Files |
| :--- | :--- | :--- |
| [➡️ System Architecture](docs/SYSTEM_ARCHITECTURE.md) | [➡️ Charging Workflow](docs/CHARGING_WORKFLOW.md) | [➡️ Data Persistence](docs/DATA_PERSISTENCE.md) |
| [➡️ Data Structures](docs/DATA_STRUCTURES.md) | [➡️ Station Management](docs/STATION_MANAGEMENT.md) | [➡️ File Formats](docs/DATA_FILES_AND_FORMATS.md) |
| [➡️ Entity Relationships](docs/ENTITY_RELATIONSHIPS.md) | [➡️ Queue Management](docs/QUEUE_MANAGEMENT.md) | [➡️ Build System](docs/BUILD_SYSTEM.md) |

---

## System Architecture
The system follows a modular architecture. Below is a high-level overview of the entity relationships:

![Entity Relationship Schema](docs/Architecture%20Documentation/Core%20Entity%20Relationships/entity-relationship-schema.png)

---

## Validation and limitations

The current implementation addresses two-child BST deletion, bounded CSV parsing, queue allocation and EOF handling. Run sanitizer-enabled builds and regression tests before use. Multi-file persistence is still non-transactional and requires a separate redesign.

### Persistence review
All four outputs are staged before replacement. POSIX per-file rename is used; group atomicity, crash durability, concurrent writers and Windows replacement semantics are not guaranteed. Use a disposable data directory and keep backups. The CLI regression tests deletion of two-child nodes and a forced staging failure.

Windows uses `MoveFileExA` with replace-existing semantics; POSIX uses rename. The disposable demo and persistence regression suite passed locally on Linux and on Windows with MinGW GCC 15.1.0 and Python 3.12.11. This checks a normal restart, not crash recovery; the candidate CI configuration targets both operating systems. Multi-file crash consistency still requires a transaction or a journaled database; do not use for irreplaceable data.

Startup now aborts without writing when a required input file is missing, unreadable or a row fails the expected field parsing. This is not full semantic validation or transactional storage. Regression cases exercise missing and malformed inputs against disposable data.

Startup validation also rejects duplicate station/car/port identifiers, invalid port types/statuses and dangling or duplicate queue/charging assignments. This is still not a complete CSV parser or crash-safe transaction system. No license is asserted without an explicit license file.
