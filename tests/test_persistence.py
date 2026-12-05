"""CLI & persistence regression suite using synthetic data only."""
import csv
import pathlib
import subprocess
import sys
import tempfile

binary = str(pathlib.Path(sys.argv[1]).resolve())
with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    data = root / "data"
    data.mkdir()
    (data / "Cars.txt").write_text(
        "License,Type,TotalPaid,IsCharging,IsInQueue,DummyValue\n"
        "200,FAST,0,0,0,0\n100,FAST,0,0,0,0\n300,FAST,0,0,0,0\n"
    )
    (data / "Stations.txt").write_text(
        "ID,Name,NumPorts,CoordX,CoordY\n"
        "20,Middle,0,0,0\n10,Left,0,1,1\n30,Right,0,3,3\n"
    )
    (data / "Ports.txt").write_text(
        "StationID,PortNum,Type,Status,Year,Month,Day,Hour,Min,CarLicense\n"
    )
    (data / "LineOfCars.txt").write_text("CarLicense,StationID\n")

    def run(commands):
        return subprocess.run(
            [binary], input=commands, text=True, cwd=root, check=True, timeout=15, capture_output=True
        )

    def rows(name, key):
        with (data / name).open() as stream:
            return {r[key]: r for r in csv.DictReader(stream)}

    # 1. Two-child BST deletion for Car and Station
    run("12\n200\n13\n20\n0\n")
    assert set(rows("Cars.txt", "License")) == {"100", "300"}
    stations = rows("Stations.txt", "ID")
    assert set(stations) == {"10", "30"}
    assert stations["30"]["Name"] == "Right"
    assert float(stations["30"]["CoordX"]) == 3

    # 2. Add new port (menu 9) and verify FREE port timestamps are zero-initialized (no UB garbage)
    run("9\n10\n0\n0\n")
    ports = list(csv.DictReader((data / "Ports.txt").open()))
    assert len(ports) == 1
    assert ports[0]["StationID"] == "10" and ports[0]["Status"] == "2"
    assert (ports[0]["Year"], ports[0]["Month"], ports[0]["Day"], ports[0]["Hour"], ports[0]["Min"]) == ("0", "0", "0", "0", "0")

    # 3. Charge car (menu 2), check status (menu 3), stop charging (menu 4), report stats (menu 7), top customers (menu 8)
    out = run("2\n10\n100\n3\n100\n7\n10\n8\n4\n100\n0\n").stdout
    assert "is now charging at station 10" in out
    assert "Charging stopped for car 100" in out
    cars_after = rows("Cars.txt", "License")
    assert float(cars_after["100"]["TotalPaid"]) >= 1.50
    assert cars_after["100"]["IsCharging"] == "0"

    # 4. Mid-prompt EOF safety (must exit cleanly without ASan/UBSan errors)
    eof_res = subprocess.run([binary], input="2\n10\n", text=True, cwd=root, timeout=15, capture_output=True)
    assert eof_res.returncode == 0
    eof_res2 = subprocess.run([binary], input="3\n", text=True, cwd=root, timeout=15, capture_output=True)
    assert eof_res2.returncode == 0

    # 5. Forced staging failure must leave original files untouched
    original = {p.name: p.read_bytes() for p in data.iterdir()}
    (data / "Ports.txt.tmp").mkdir()
    run("0\n")
    assert all((data / name).read_bytes() == content for name, content in original.items())
    assert not (data / "Cars.txt.tmp").exists()
    if (data / "Ports.txt.tmp").is_dir():
        (data / "Ports.txt.tmp").rmdir()

    # 6. Missing input or malformed row must abort without partial writes
    (data / "LineOfCars.txt").unlink()
    originals = {p.name: p.read_bytes() for p in data.iterdir()}
    result = subprocess.run([binary], input="0\n", text=True, cwd=root, timeout=15, capture_output=True)
    assert result.returncode != 0
    assert {p.name: p.read_bytes() for p in data.iterdir()} == originals

    (data / "LineOfCars.txt").write_text("CarLicense,StationID\ninvalid row\n")
    originals = {p.name: p.read_bytes() for p in data.iterdir()}
    result = subprocess.run([binary], input="0\n", text=True, cwd=root, timeout=15, capture_output=True)
    assert result.returncode != 0
    assert {p.name: p.read_bytes() for p in data.iterdir()} == originals

    # 7. Referentially invalid input must not be rewritten
    (data / "LineOfCars.txt").write_text("CarLicense,StationID\nmissing,10\n")
    originals = {p.name: p.read_bytes() for p in data.iterdir()}
    result = subprocess.run([binary], input="0\n", text=True, cwd=root, timeout=15, capture_output=True)
    assert result.returncode != 0
    assert {p.name: p.read_bytes() for p in data.iterdir()} == originals

print("PASS: All 7 persistence, port-lifecycle, EOF-safety, and BST regression checks passed.")
