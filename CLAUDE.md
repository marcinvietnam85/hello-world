# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Run all tests:
```
python -m pytest test_hello_world.py -v
```

Run the program:
```
python hello_world.py
```

## Architecture

Single-module project with two files:

- `hello_world.py` — defines `main()` which prints `Hello World`, guarded by `if __name__ == "__main__"`. The `main()` function is importable for testing.
- `test_hello_world.py` — imports `main` directly and asserts stdout equals `Hello World\n` using pytest's `capsys` fixture.
