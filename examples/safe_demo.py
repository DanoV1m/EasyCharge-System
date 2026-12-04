"""Run an EasyCharge scenario in a disposable directory with invented data."""
import argparse
import csv
from pathlib import Path
import subprocess
import tempfile


def launch(binary, workspace, commands):
    result = subprocess.run(
        [str(binary)], input=commands, text=True, cwd=workspace,
        capture_output=True, timeout=15, check=False,
    )
    if result.returncode:
        raise RuntimeError(f'EasyCharge exited {result.returncode}: {result.stderr.strip()}')
    return result.stdout


def read_rows(workspace, filename):
    with (workspace / 'data' / filename).open(encoding='ascii', newline='') as f:
        return list(csv.DictReader(f))


def verify_assignment(workspace):
    ports = read_rows(workspace, 'Ports.txt')
    queue = read_rows(workspace, 'LineOfCars.txt')
    if not (
        len(ports) == 1 and ports[0]['Status'] == '1'
        and ports[0]['CarLicense'] == 'DEMO101'
        and queue == [{'CarLicense': 'DEMO102', 'StationID': '42'}]
    ):
        raise RuntimeError(f'Expected demo charger and queue state, got {ports!r}, {queue!r}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('binary', type=Path, help='Path to a newly compiled EasyCharge executable')
    args = parser.parse_args()
    binary = args.binary.resolve(strict=True)
    if not binary.is_file():
        parser.error('Specify a compiled executable, not a directory')

    with tempfile.TemporaryDirectory(prefix='easycharge-synthetic-') as folder:
        workspace = Path(folder)
        data = workspace / 'data'
        data.mkdir()
        fixtures = {
            'Stations.txt': 'ID,Name,NumPorts,CoordX,CoordY\n42,Demo Station,1,0,0\n',
            'Cars.txt': 'License,Type,TotalPaid,IsCharging,IsInQueue,DummyValue\n'
                        'DEMO101,FAST,0,0,0,0\nDEMO102,FAST,0,0,0,0\n',
            'Ports.txt': 'StationID,PortNum,Type,Status,Year,Month,Day,Hour,Min,CarLicense\n'
                         '42,1,FAST,2,0,0,0,0,0,NULL\n',
            'LineOfCars.txt': 'CarLicense,StationID\n',
        }
        for name, content in fixtures.items():
            (data / name).write_text(content, encoding='ascii', newline='\n')

        # Charge the first car, queue the second, and exit normally.
        launch(binary, workspace, '2\n42\nDEMO101\n2\n42\nDEMO102\ny\n0\n')
        verify_assignment(workspace)
        print('PASS: DEMO101 occupies station 42, port 1; DEMO102 is in its queue.')
        launch(binary, workspace, '0\n')
        verify_assignment(workspace)
        print('PASS: a fresh app process restored both records.')
    print('Only fresh temporary data was used; the repository data directory was not touched.')


if __name__ == '__main__':
    main()
