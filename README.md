# ProcrastiBuild 🏗️👀

**The ultimate "look busy" tool.**

When your boss walks by, just type `procrastibuild` and instantly look like you're compiling the next Google. Convincing build output, realistic progress bars, and cryptic warnings that nobody dares to question.

## Quick Start

```bash
pip install procrastibuild
procrastibuild
```

No dependencies required. Pure Python, pure procrastination.

## Usage

```bash
# Default build (generic, ~30s)
procrastibuild

# npm build (looks like a frontend dev)
procrastibuild --scenario npm

# pip install (machine learning vibe)
procrastibuild --scenario pip

# Docker build
procrastibuild --scenario docker

# GCC compilation
procrastibuild --scenario gcc

# CMake build
procrastibuild --scenario cmake

# List all scenarios
procrastibuild --list-scenarios
```

### Options

| Flag | Description |
|------|-------------|
| `--scenario, -s` | Build scenario: npm, pip, docker, gcc, cmake, generic |
| `--max-time, -t` | Max progress percentage (default: 100) |
| `--speed, -S` | Speed multiplier (0.5 = slower, 2.0 = faster) |
| `--min-duration, -d` | Minimum run time in seconds (default: 30) |
| `--panic, -p` | Immediately trigger critical build failure |

### Panic Mode

Press **Ctrl+C** during any build for a convincing critical infrastructure failure:

```
[CRITICAL] Build infrastructure failure
[FATAL] Test runner crashed with SIGSEGV
[ERROR] Unable to resolve dependency tree
...
✘ Build failed (1)
```

Press Ctrl+C again to exit immediately.

## Scenarios

| Scenario | Looks like |
|----------|-----------|
| `generic` | CI/CD pipeline |
| `npm`    | React/TypeScript build |
| `pip`    | ML project installing torch+tensorflow |
| `docker` | Multi-stage Docker build |
| `gcc`    | C compilation with warnings |
| `cmake`  | C++ project with 89 targets |

## Why?

Because sometimes the best way to get work done is to look like you're already doing it.
