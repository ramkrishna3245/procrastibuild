import argparse
import random
import signal
import sys
import time


PANIC_MODE = False


def panic_handler(sig, frame):
    global PANIC_MODE
    if PANIC_MODE:
        print()
        sys.exit(0)
    PANIC_MODE = True
    print()
    _show_panic()


def _show_panic():
    messages = [
        ("\n[CRITICAL] Build infrastructure failure", 0.3),
        ("[FATAL] Test runner crashed with SIGSEGV", 0.2),
        ("[ERROR] Unable to resolve dependency tree", 0.3),
        ("[ERROR] node_modules/.cache/esbuild/bin failed (exit code 139)", 0.2),
        ("", 0.1),
        ("    at processTicksAndRejections (internal/process/task_queues.js:95:5)", 0.1),
        ("    at async buildProject (/build/runner.js:1247:13)", 0.1),
        ("    at async main (/build/runner.js:891:5)", 0.1),
        ("", 0.2),
        ("[SYSTEM] Generating crash report...", 0.5),
        ("[SYSTEM] Report saved to /var/log/build_20260628_125500.crash", 0.3),
        ("", 0.3),
        ("[INFO] Toggle '--no-fail' to ignore infrastructure errors", 0.4),
        ("", 0.3),
        ("✘ Build failed (1)", 0.5),
    ]
    for msg, delay in messages:
        print(msg)
        time.sleep(delay)
    sys.exit(1)


SCENARIOS = {
    "npm": {
        "title": "npm run build",
        "steps": [
            (0, 3, "[1/6] Installing dependencies..."),
            (3, 15, "  ⠹ node_modules/.bin/esbuild"),
            (5, 20, "  ⠧ node_modules/.bin/terser"),
            (8, 10, "  ⠙ @babel/core@7.26.0"),
            (10, 8, "  ⠸ @babel/preset-env@7.26.0"),
            (12, 12, "  ⠴ typescript@5.6.3"),
            (15, 5, "  ⠦ webpack@5.96.1"),
            (18, 10, "  ⠼ postcss@8.4.49"),
            (20, 5, "  ⠶ eslint@9.15.0"),
            (22, 8, "  ⠧ prettier@3.4.1"),
            (25, 20, "[2/6] Transpiling modules..."),
            (28, 10, "  src/components/Header.tsx → dist/components/Header.js"),
            (30, 15, "  src/components/Footer.tsx → dist/components/Footer.js"),
            (33, 12, "  src/utils/helpers.ts → dist/utils/helpers.js"),
            (36, 18, "  src/pages/index.tsx → dist/pages/index.js"),
            (40, 8, "  src/styles/main.css → dist/styles/main.css"),
            (43, 10, "  ⚠  Module 'react-helmet' has 3 peer dependency warnings"),
            (45, 15, "[3/6] Bundling with Webpack..."),
            (48, 20, "  ⠙ assets/main.js (1.2 MB)"),
            (52, 15, "  ⠧ assets/vendor.js (4.8 MB)"),
            (55, 10, "  ⠴ assets/styles.css (240 KB)"),
            (58, 12, "  ✅ assets/main.js (minified: 412 KB, gzip: 128 KB)"),
            (62, 8, "  ✅ assets/vendor.js (minified: 1.9 MB, gzip: 624 KB)"),
            (65, 5, "  ⚠  Bundle size exceeds recommended 500 KB threshold"),
            (68, 15, "[4/6] Running linter..."),
            (70, 10, "  src/utils/helpers.ts:142:7  warning  'unusedVar' is never used"),
            (73, 8, "  src/components/Header.tsx:89:3  warning  Missing alt prop on img"),
            (76, 5, "  src/pages/index.tsx:55:12  error  'data' is defined but never used"),
            (79, 10, "[5/6] Optimizing assets..."),
            (82, 15, "  ⠙ Compressing images (67%)"),
            (86, 10, "  ⠧ Compressing images (89%)"),
            (89, 5, "  ⠴ Compressing images (100%)"),
            (92, 10, "  ⚠  logo.png could be reduced by 42% (use --optimize-images)"),
            (95, 15, "[6/6] Generating sourcemaps..."),
            (98, 10, "  ⠹ Writing sourcemaps (43/43 files)"),
        ],
    },
    "pip": {
        "title": "pip install -r requirements.txt",
        "steps": [
            (0, 5, "Collecting torch>=2.0.0"),
            (2, 10, "  Downloading torch-2.5.1-cp312-cp312-win_amd64.whl (823.4 MB)"),
            (5, 30, "  ⠙ 12.4 MB/823.4 MB 1.5 MB/s"),
            (15, 25, "  ⠧ 245.8 MB/823.4 MB 2.1 MB/s"),
            (25, 20, "  ⠴ 512.3 MB/823.4 MB 1.8 MB/s"),
            (35, 15, "  ⠦ 723.0 MB/823.4 MB 2.3 MB/s"),
            (42, 10, "  ✅ Download complete"),
            (45, 8, "Collecting numpy>=1.24.0"),
            (48, 5, "  Downloading numpy-2.1.3-cp312-cp312-win_amd64.whl (16.5 MB)"),
            (50, 8, "  ✅ Download complete"),
            (52, 10, "Collecting pandas>=2.0.0"),
            (55, 5, "  Downloading pandas-2.2.3-cp312-cp312-win_amd64.whl (12.8 MB)"),
            (57, 5, "  ✅ Download complete"),
            (60, 10, "Collecting transformers>=4.30.0"),
            (63, 8, "  Downloading transformers-4.47.0-py3-none-any.whl (10.2 MB)"),
            (65, 5, "  ✅ Download complete"),
            (68, 10, "Collecting tensorflow>=2.15.0"),
            (70, 8, "  Downloading tensorflow-2.18.0-cp312-cp312-win_amd64.whl (524.7 MB)"),
            (72, 20, "  ⠙ 45.2 MB/524.7 MB 2.0 MB/s"),
            (80, 20, "  ⠧ 301.5 MB/524.7 MB 1.9 MB/s"),
            (88, 15, "  ⠴ 488.1 MB/524.7 MB 1.7 MB/s"),
            (95, 5, "  ✅ Download complete"),
            (97, 10, "Building wheels for collected packages..."),
            (99, 5, "  ⚠  Building wheel for torch (setup.py) ..."),
        ],
    },
    "docker": {
        "title": "docker build -t myapp:latest .",
        "steps": [
            (0, 5, "Step 1/12 : FROM python:3.12-slim"),
            (2, 10, "  Pulling from library/python"),
            (5, 8, "  3.12-slim: Pulling from library/python"),
            (8, 15, "  ⠙ 27.3 MB/142.8 MB 5.2 MB/s"),
            (15, 12, "  ⠧ 89.6 MB/142.8 MB 4.8 MB/s"),
            (22, 10, "  ⠴ 127.4 MB/142.8 MB 5.1 MB/s"),
            (28, 5, "  ✅ 3.12-slim: Pull complete"),
            (30, 3, "Step 2/12 : RUN apt-get update && apt-get install -y build-essential"),
            (33, 10, "  Get:1 http://deb.debian.org bookworm InRelease [152 kB]"),
            (36, 8, "  Get:2 http://deb.debian.org bookworm-updates InRelease [59.3 kB]"),
            (40, 10, "  Get:3 http://deb.debian.org bookworm/main amd64 Packages [8,904 kB]"),
            (45, 15, "  ⠙ Installing build-essential (42%)"),
            (52, 10, "  ⠧ Installing build-essential (78%)"),
            (58, 5, "  ✅ build-essential installed"),
            (60, 3, "Step 3/12 : WORKDIR /app"),
            (63, 2, "  ✅ Running WORKDIR /app"),
            (65, 3, "Step 4/12 : COPY requirements.txt ."),
            (68, 2, "  ✅ 1 file copied"),
            (70, 3, "Step 5/12 : RUN pip install -r requirements.txt"),
            (73, 15, "  ⠙ Collecting dependencies (112 packages)"),
            (80, 20, "  ⠧ Installing packages (67/112)"),
            (90, 15, "  ⠴ Installing packages (98/112)"),
        ],
    },
    "gcc": {
        "title": "gcc -O2 -Wall -o build/project src/*.c",
        "steps": [
            (0, 5, "Compiling src/main.c..."),
            (3, 8, "  src/main.c: In function 'init_config':"),
            (5, 5, "  src/main.c:142:12: warning: unused parameter 'verbose' [-Wunused-parameter]"),
            (8, 8, "Compiling src/network.c..."),
            (12, 6, "  src/network.c:89:5: warning: 'socket' may be used uninitialized"),
            (15, 8, "Compiling src/parser.c..."),
            (20, 10, "  src/parser.c:234:32: warning: implicit declaration of 'strlcpy'"),
            (25, 5, "Compiling src/utils.c..."),
            (28, 3, "  ✅ src/utils.c (no warnings)"),
            (30, 8, "Compiling src/cache.c..."),
            (35, 10, "  src/cache.c:412:18: warning: comparison between signed and unsigned"),
            (40, 5, "Compiling src/io.c..."),
            (43, 3, "  ✅ src/io.c (no warnings)"),
            (45, 8, "Compiling src/threadpool.c..."),
            (50, 10, "  src/threadpool.c:178:9: warning: 'pthread_create' may fail"),
            (55, 5, "Linking objects..."),
            (58, 10, "  ⠙ Resolving symbols (412/487)"),
            (65, 8, "  ⠧ Resolving symbols (487/487)"),
            (70, 5, "  ⚠  Undefined reference to 'ssl_verify_cert' in src/network.o"),
            (75, 10, "  ⠙ Relinking with -lssl -lcrypto"),
            (82, 8, "  ⠴ Relinking (completed)"),
        ],
    },
    "cmake": {
        "title": "cmake --build build/release --target all -j4",
        "steps": [
            (0, 5, "-- Configuring done (4.2s)"),
            (3, 3, "-- Generating done (1.1s)"),
            (6, 5, "-- Build files have been written to: build/release"),
            (10, 8, "[1/89] Building CXX object src/core/CMakeFiles/core.dir/engine.cpp.o"),
            (15, 10, "[2/89] Building CXX object src/core/CMakeFiles/core.dir/plugin.cpp.o"),
            (20, 12, "[5/89] Building CXX object src/core/CMakeFiles/core.dir/scheduler.cpp.o"),
            (28, 15, "[12/89] Building CXX object src/core/CMakeFiles/core.dir/memory.cpp.o"),
            (35, 10, "[18/89] Building CXX object src/core/CMakeFiles/core.dir/cache.cpp.o"),
            (42, 12, "[25/89] Building CXX object src/io/CMakeFiles/io.dir/network.cpp.o"),
            (50, 15, "[34/89] Building CXX object src/io/CMakeFiles/io.dir/stream.cpp.o"),
            (58, 10, "[42/89] Building CXX object src/io/CMakeFiles/io.dir/buffer.cpp.o"),
            (63, 12, "[51/89] Building CXX object src/utils/CMakeFiles/utils.dir/hash.cpp.o"),
            (70, 15, "[63/89] Building CXX object src/utils/CMakeFiles/utils.dir/compress.cpp.o"),
            (78, 10, "[72/89] Building CXX object src/utils/CMakeFiles/utils.dir/encode.cpp.o"),
            (85, 12, "[81/89] Building CXX object src/core/CMakeFiles/core.dir/config.cpp.o"),
            (92, 10, "[88/89] Linking CXX executable bin/project"),
            (97, 8, "[89/89] Linking CXX executable bin/project_tests"),
        ],
    },
    "generic": {
        "title": "Building project...",
        "steps": [
            (0, 5, "[1/8] Initializing build context..."),
            (5, 10, "[2/8] Resolving dependencies..."),
            (10, 15, "  ⠙ Fetching artifacts (23/47)"),
            (18, 12, "  ⠧ Fetching artifacts (41/47)"),
            (25, 8, "  ⠴ Fetching artifacts (47/47)"),
            (30, 10, "[3/8] Validating checksums..."),
            (35, 8, "  ⚠  Checksum mismatch for artifact 'libssl.so.3'"),
            (40, 10, "  ⠙ Re-downloading libssl.so.3 (2.4 MB)"),
            (45, 5, "  ✅ Checksums verified"),
            (48, 10, "[4/8] Compiling source files..."),
            (55, 15, "  ⠹ src/main.rs (42%)"),
            (62, 10, "  ⠧ src/main.rs (89%)"),
            (68, 5, "  ⠴ src/lib.rs (100%)"),
            (72, 10, "[5/8] Linking binaries..."),
            (78, 8, "  ⠙ Resolving symbols (231/289)"),
            (83, 5, "  ⠧ Resolving symbols (289/289)"),
            (88, 10, "[6/8] Running tests..."),
            (92, 8, "  ⠙ test_basic_operations ... OK"),
            (94, 5, "  ⠧ test_edge_cases ... OK"),
            (96, 8, "  ⠴ test_performance ... OK"),
            (98, 5, "  ⚠  test_stress_condition ... SKIPPED (timeout)"),
        ],
    },
}


def get_steps(scenario, max_time):
    steps = SCENARIOS[scenario]["steps"]
    title = SCENARIOS[scenario]["title"]
    return title, [(p, d, m) for p, d, m in steps if p <= max_time]


def run_build(args):
    global PANIC_MODE

    if args.panic:
        _show_panic()

    scenario = args.scenario if args.scenario in SCENARIOS else "generic"
    title, steps = get_steps(scenario, args.max_time)

    print(f"\n  {title}")
    print(f"  {'=' * len(title)}\n")

    start = time.time()
    total_progress = 0

    for i, (progress_at, delay, message) in enumerate(steps):
        if PANIC_MODE:
            return

        total_progress = max(total_progress, progress_at)

        if delay > 0:
            actual_delay = delay * args.speed
            elapsed = 0
            chunk = 0.05
            while elapsed < actual_delay:
                if PANIC_MODE:
                    return
                time.sleep(min(chunk, actual_delay - elapsed))
                elapsed += chunk

        indent = "  " if message.startswith("  ") else ""
        msg = message.strip()
        print(f"{indent}{msg}")

    elapsed = time.time() - start
    if not PANIC_MODE:
        remaining = max(0, args.min_duration - elapsed)
        if remaining > 0:
            print(f"\n  ⠙ Finalizing build artifacts...")
            time.sleep(min(remaining, 5))
            if remaining > 5:
                for pct in range(60, 101, 10):
                    if PANIC_MODE:
                        return
                    print(f"  ⠧ Optimizing output ({pct}%)")
                    time.sleep(min((remaining - 5) / 4, args.speed * 2))
                    if PANIC_MODE:
                        return

        if not PANIC_MODE:
            print(f"\n  ✅ Build completed in {elapsed:.1f}s")
            print(f"  ⚠  3 warnings, 0 errors\n")


def main():
    signal.signal(signal.SIGINT, panic_handler)

    parser = argparse.ArgumentParser(
        description="The ultimate look-busy tool — convincing fake build output.",
        epilog="Pro tip: Run this when your boss walks by. Ctrl+C triggers panic mode.",
    )

    parser.add_argument(
        "--scenario", "-s",
        choices=list(SCENARIOS.keys()),
        default="generic",
        help="Build scenario to simulate (default: generic)",
    )

    parser.add_argument(
        "--max-time", "-t",
        type=int,
        default=100,
        help="Maximum progress percentage (default: 100)",
    )

    parser.add_argument(
        "--speed", "-S",
        type=float,
        default=1.0,
        help="Speed multiplier (0.5 = slower, 2.0 = faster, default: 1.0)",
    )

    parser.add_argument(
        "--min-duration", "-d",
        type=int,
        default=30,
        help="Minimum duration in seconds (default: 30)",
    )

    parser.add_argument(
        "--panic", "-p",
        action="store_true",
        help="Immediately trigger critical build failure",
    )

    parser.add_argument(
        "--list-scenarios", "-l",
        action="store_true",
        help="List available build scenarios",
    )

    args = parser.parse_args()

    if args.list_scenarios:
        print("\nAvailable build scenarios:\n")
        for name, info in SCENARIOS.items():
            print(f"  {name:12s}  {info['title']}")
        print()
        return

    run_build(args)


if __name__ == "__main__":
    main()
