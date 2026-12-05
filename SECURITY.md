# Security Policy

## Scope

EasyCharge System is an educational C11 simulator and CLI application licensed under the [MIT License](LICENSE). It stores synthetic station, port, vehicle, and queue records in local CSV text files (`data/`) and does not open network sockets or handle real payment credentials.

## Memory & Input Safety Controls

- **Strict Compiler & Sanitizer Verification**: Built and tested in CI under `-std=c11 -Wall -Wextra -Werror -fsanitize=address,undefined` (ASan + UBSan) to catch out-of-bounds accesses, uninitialized reads, and undefined behavior.
- **Bounded Input Parsing**: Interactive CLI prompts and CSV loaders enforce explicit field widths (`%9s`, `%99[^,]`, `%19s`), validate `scanf`/`sscanf` return counts, and clear trailing input buffers on malformed or `EOF` input.
- **Zero-Initialized Records & Safe Cleanup**: Dynamically allocated ports are zero-initialized via `calloc`, BST/linked-list/queue teardown frees all allocations on exit, and staged file replacement avoids modifying original files when staging fails.
- **Referential Validation at Startup**: Missing files, duplicate IDs, invalid port types/statuses, and dangling queue/port references abort startup before any writes occur.

## Reporting a Vulnerability

If you discover a memory-safety bug, crash, or parser issue, please report it privately to the repository owner with minimal reproduction steps and without sensitive personal data.
