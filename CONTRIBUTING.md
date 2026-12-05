# Contributing to EasyCharge System

Thank you for contributing to EasyCharge System.

## Development & Verification

1. Compile with strict warnings and sanitizers enabled:
   ```sh
   make test
   ```
   Or manually:
   ```sh
   gcc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -Iinclude src/*.c -lm -o /tmp/easycharge
   python3 examples/safe_demo.py /tmp/easycharge
   python3 tests/test_persistence.py /tmp/easycharge
   ```
2. Ensure zero compiler warnings (`-Werror`), clean ASan/UBSan runs, and no tracked binary artifacts in `bin/` or `build/`.
3. Keep all changes compatible with both Linux GCC and Windows MinGW GCC.
