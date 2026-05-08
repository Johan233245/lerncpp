#!/usr/bin/env python3
"""
lernc++ - Learn C++ through active recall exercises
Similar to Rustlings, but for C++
"""

import os
import sys
import json
import time
import subprocess
import shutil
import tempfile
import re

# Force UTF-8 output so Unicode symbols work in all terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# ── Paths ────────────────────────────────────────────────────────────────────

SCRIPT_DIR   = os.path.dirname(os.path.abspath(__file__))
EXERCISES_DIR = os.path.join(SCRIPT_DIR, "exercises")
PROGRESS_FILE = os.path.join(SCRIPT_DIR, ".progress.json")
BUILD_DIR     = os.path.join(SCRIPT_DIR, ".build")

VCVARS = r"C:\Program Files\Microsoft Visual Studio\18\Community\VC\Auxiliary\Build\vcvars64.bat"

# ── ANSI colours (work in Windows Terminal / Git Bash) ───────────────────────

RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
GREY   = "\033[90m"
WHITE  = "\033[97m"

def c(color, text): return f"{color}{text}{RESET}"

# ── Banner ───────────────────────────────────────────────────────────────────

BANNER = f"""
{CYAN}{BOLD}  _                       ____  {RESET}
{CYAN}{BOLD} | | ___ _ __ _ __   ___ |___ \\ {RESET}
{CYAN}{BOLD} | |/ _ \\ '__| '_ \\ / __| __) |{RESET}
{CYAN}{BOLD} | |  __/ |  | | | | (__ / __/ {RESET}
{CYAN}{BOLD} |_|\\___|_|  |_| |_|\\___|_____|{RESET}
{GREY}        Learn C++ through active recall{RESET}
"""

# ── Progress persistence ─────────────────────────────────────────────────────

def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2)

def mark_done(exercise_id, progress):
    progress[exercise_id] = True
    save_progress(progress)

# ── Exercise discovery ───────────────────────────────────────────────────────

def get_exercises():
    if not os.path.isdir(EXERCISES_DIR):
        return []
    folders = sorted([
        f for f in os.listdir(EXERCISES_DIR)
        if os.path.isdir(os.path.join(EXERCISES_DIR, f))
    ])
    exercises = []
    for folder in folders:
        cpp  = os.path.join(EXERCISES_DIR, folder, "exercise.cpp")
        info = os.path.join(EXERCISES_DIR, folder, "info.md")
        if os.path.exists(cpp):
            exercises.append({
                "id":   folder,
                "cpp":  cpp,
                "info": info if os.path.exists(info) else None,
                "orig": os.path.join(EXERCISES_DIR, folder, "exercise.cpp.orig"),
            })
    return exercises

def exercise_by_number(n):
    exs = get_exercises()
    if 1 <= n <= len(exs):
        return exs[n - 1]
    return None

# ── MSVC compilation ─────────────────────────────────────────────────────────

def compile_exercise(cpp_file):
    os.makedirs(BUILD_DIR, exist_ok=True)
    exe_path = os.path.join(BUILD_DIR, "exercise.exe")

    # Remove previous build artifacts
    for f in [exe_path, os.path.join(BUILD_DIR, "exercise.obj")]:
        if os.path.exists(f):
            os.remove(f)

    # Write a temp batch file to set up MSVC env and compile
    bat = os.path.join(BUILD_DIR, "build.bat")
    with open(bat, "w") as fh:
        fh.write(f'@echo off\n')
        fh.write(f'call "{VCVARS}" >nul 2>&1\n')
        fh.write(f'cl.exe /EHsc /W3 /nologo /std:c++17 "{cpp_file}" /Fe:"{exe_path}" /Fo:"{BUILD_DIR}\\\\" 2>&1\n')

    result = subprocess.run(
        ["cmd.exe", "/c", bat],
        capture_output=True, text=True
    )
    output = result.stdout + result.stderr
    success = result.returncode == 0 and os.path.exists(exe_path)
    return success, output.strip(), exe_path

def run_exe(exe_path, input_data=None, timeout=10):
    try:
        result = subprocess.run(
            [exe_path],
            input=input_data, capture_output=True, text=True, timeout=timeout
        )
        return result.returncode, (result.stdout + result.stderr).strip()
    except subprocess.TimeoutExpired:
        return -1, "Program timed out (infinite loop?)"
    except Exception as e:
        return -1, str(e)

# ── Output checking ───────────────────────────────────────────────────────────

def normalize(s):
    return "\n".join(line.strip() for line in s.strip().splitlines() if line.strip())

def check_output(actual, expected_path):
    if not expected_path or not os.path.exists(expected_path):
        return True, ""   # no expected file → just compile+run is enough
    with open(expected_path, "r") as f:
        expected = f.read()
    if normalize(actual) == normalize(expected):
        return True, ""
    return False, expected.strip()

# ── Display helpers ──────────────────────────────────────────────────────────

def divider(char="─", width=60):
    return char * width

def print_exercise_header(ex, number, total):
    num_str = f"Exercise {number}/{total}"
    print(f"\n{c(CYAN, divider())}")
    print(f"{c(BOLD, num_str)}: {c(WHITE, ex['id'])}")
    print(c(CYAN, divider()))

def print_info(ex):
    if ex["info"] and os.path.exists(ex["info"]):
        with open(ex["info"], "r", encoding="utf-8") as f:
            content = f.read()
        # Strip markdown headers for cleaner terminal display
        content = re.sub(r'^#+\s*', '', content, flags=re.MULTILINE)
        print(content)

def print_success(ex, number):
    print(f"\n{c(GREEN, '✓ CORRECT!')}  Exercise {number} ({ex['id']}) is complete.\n")

def print_compile_error(output):
    print(f"\n{c(RED, '✗ Compile error:')}\n")
    for line in output.splitlines():
        print(f"  {c(GREY, line)}")

def print_output_mismatch(actual, expected):
    print(f"\n{c(YELLOW, '≠ Output mismatch')}\n")
    print(f"  {c(BOLD, 'Expected:')}")
    for line in expected.splitlines():
        print(f"  {c(GREEN, line)}")
    print(f"\n  {c(BOLD, 'Got:')}")
    for line in actual.splitlines():
        print(f"  {c(RED, line)}")

# ── Commands ─────────────────────────────────────────────────────────────────

def cmd_list():
    exercises = get_exercises()
    progress  = load_progress()
    done      = sum(1 for e in exercises if progress.get(e["id"]))
    total     = len(exercises)

    print(BANNER)
    print(f"  Progress: {c(GREEN, str(done))}/{c(WHITE, str(total))} exercises complete\n")
    print(f"  {'#':<5} {'Exercise':<35} {'Status'}")
    print(f"  {divider('-', 55)}")
    for i, ex in enumerate(exercises, 1):
        status = c(GREEN, "✓ done  ") if progress.get(ex["id"]) else c(YELLOW, "○ pending")
        print(f"  {c(GREY, str(i)+'.'): <5} {ex['id']:<35} {status}")
    print()
    if done < total:
        next_n = next((i+1 for i,e in enumerate(exercises) if not progress.get(e["id"])), None)
        print(f"  Run {c(CYAN, 'python lernc.py next')} to continue  "
              f"(or {c(CYAN, f'python lernc.py run {next_n}')})\n")


def cmd_run(n, silent=False):
    exercises = get_exercises()
    progress  = load_progress()

    if n < 1 or n > len(exercises):
        print(c(RED, f"No exercise #{n}. Valid range: 1–{len(exercises)}"))
        return False

    ex = exercises[n - 1]
    expected_path = os.path.join(os.path.dirname(ex["cpp"]), "expected_output.txt")

    if not silent:
        print_exercise_header(ex, n, len(exercises))
        print_info(ex)
        print(f"\n{c(GREY, 'Compiling...')}", end=" ", flush=True)

    ok, compile_out, exe_path = compile_exercise(ex["cpp"])

    if not ok:
        if not silent:
            print(c(RED, "failed"))
            print_compile_error(compile_out)
            print(f"\n  Edit: {c(CYAN, ex['cpp'])}")
            print(f"  Hint: {c(GREY, 'python lernc.py hint ' + str(n))}\n")
        return False

    if not silent:
        print(c(GREEN, "ok"))
        print(f"{c(GREY, 'Running...')}", end=" ", flush=True)

    retcode, actual_output = run_exe(exe_path)

    if retcode != 0 and not actual_output:
        if not silent:
            print(c(RED, "runtime error"))
        return False

    passed, expected = check_output(actual_output, expected_path)

    if passed:
        if not silent:
            print(c(GREEN, "ok"))
            if actual_output:
                print(f"\n{c(GREY, 'Output:')}")
                for line in actual_output.splitlines():
                    print(f"  {line}")
            print_success(ex, n)
        mark_done(ex["id"], progress)
        remaining = [e for e in exercises if not progress.get(e["id"])]
        if remaining and not silent:
            next_n = exercises.index(remaining[0]) + 1
            print(f"  Next: {c(CYAN, 'python lernc.py run ' + str(next_n))}\n")
        elif not remaining and not silent:
            print(c(GREEN + BOLD, "  🎉  You completed ALL exercises!  🎉\n"))
        return True
    else:
        if not silent:
            print(c(YELLOW, "mismatch"))
            print_output_mismatch(actual_output, expected)
            print(f"\n  Edit: {c(CYAN, ex['cpp'])}")
            print(f"  Hint: {c(GREY, 'python lernc.py hint ' + str(n))}\n")
        return False


def cmd_next():
    exercises = get_exercises()
    progress  = load_progress()
    for i, ex in enumerate(exercises, 1):
        if not progress.get(ex["id"]):
            cmd_run(i)
            return
    print(c(GREEN + BOLD, "\nAll exercises complete! Great work.\n"))


def cmd_hint(n):
    exercises = get_exercises()
    if n < 1 or n > len(exercises):
        print(c(RED, f"No exercise #{n}."))
        return
    ex = exercises[n - 1]
    if not ex["info"] or not os.path.exists(ex["info"]):
        print(c(YELLOW, "No hint available for this exercise."))
        return
    with open(ex["info"], "r", encoding="utf-8") as f:
        content = f.read()
    # Extract the HINT section
    match = re.search(r'## Hint\s+(.*?)(?=^##|\Z)', content, re.DOTALL | re.MULTILINE)
    if match:
        print(f"\n{c(YELLOW, 'Hint:')}\n")
        print(match.group(1).strip())
        print()
    else:
        print(c(YELLOW, "No specific hint section found. Re-read info.md for this exercise."))
        print(f"  {ex['info']}")


def cmd_reset(n):
    exercises = get_exercises()
    if n < 1 or n > len(exercises):
        print(c(RED, f"No exercise #{n}."))
        return
    ex = exercises[n - 1]
    orig = ex["orig"]
    if not os.path.exists(orig):
        print(c(YELLOW, f"No backup found for exercise {n}. Cannot reset."))
        return
    confirm = input(f"Reset exercise {n} ({ex['id']}) to original? This erases your changes. [y/N] ").strip().lower()
    if confirm == "y":
        shutil.copy2(orig, ex["cpp"])
        progress = load_progress()
        progress.pop(ex["id"], None)
        save_progress(progress)
        print(c(GREEN, f"Exercise {n} reset."))
    else:
        print("Cancelled.")


def cmd_watch():
    exercises = get_exercises()
    progress  = load_progress()
    pending   = [i+1 for i, e in enumerate(exercises) if not progress.get(e["id"])]

    if not pending:
        print(c(GREEN, "All exercises done! Nothing to watch."))
        return

    n = pending[0]
    ex = exercises[n - 1]

    print(BANNER)
    print(f"  {c(CYAN, 'Watch mode')} — watching exercise {n}: {c(WHITE, ex['id'])}")
    print(f"  Edit {c(CYAN, ex['cpp'])} and save to check.\n")
    print(f"  Press {c(GREY, 'Ctrl+C')} to quit.\n")

    last_mtime = None
    last_result = None

    try:
        while True:
            try:
                mtime = os.path.getmtime(ex["cpp"])
            except FileNotFoundError:
                time.sleep(0.5)
                continue

            if mtime != last_mtime:
                last_mtime = mtime
                print(f"\r{c(GREY, 'Change detected, checking...')}          ", flush=True)
                result = cmd_run(n, silent=True)

                if result != last_result:
                    last_result = result
                    os.system("cls" if os.name == "nt" else "clear")
                    cmd_run(n)
                    if result:
                        # Advance to next
                        progress = load_progress()
                        pending2 = [i+1 for i, e in enumerate(exercises) if not progress.get(e["id"])]
                        if not pending2:
                            print(c(GREEN + BOLD, "All exercises complete!"))
                            return
                        n  = pending2[0]
                        ex = exercises[n - 1]
                        last_mtime  = None
                        last_result = None
                        print(f"  Watching exercise {n}: {c(WHITE, ex['id'])}")
                        print(f"  Edit {c(CYAN, ex['cpp'])}\n")

            time.sleep(0.5)
    except KeyboardInterrupt:
        print(f"\n\n{c(GREY, 'Watch mode stopped.')}\n")


# ── Entry point ───────────────────────────────────────────────────────────────

def usage():
    print(BANNER)
    print(f"  {c(BOLD, 'Usage:')}")
    print(f"    python lernc.py {c(CYAN, 'list')}          Show all exercises and progress")
    print(f"    python lernc.py {c(CYAN, 'next')}          Run the next incomplete exercise")
    print(f"    python lernc.py {c(CYAN, 'run')} {c(WHITE, '<n>')}       Run exercise number n")
    print(f"    python lernc.py {c(CYAN, 'hint')} {c(WHITE, '<n>')}      Show hint for exercise n")
    print(f"    python lernc.py {c(CYAN, 'watch')}         Auto-check on file save (recommended)")
    print(f"    python lernc.py {c(CYAN, 'reset')} {c(WHITE, '<n>')}     Reset exercise n to original")
    print()


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help", "help"):
        usage()
        return

    cmd = args[0].lower()

    if cmd == "list":
        cmd_list()
    elif cmd == "next":
        cmd_next()
    elif cmd == "watch":
        cmd_watch()
    elif cmd == "run":
        if len(args) < 2 or not args[1].isdigit():
            print(c(RED, "Usage: python lernc.py run <n>"))
            return
        cmd_run(int(args[1]))
    elif cmd == "hint":
        if len(args) < 2 or not args[1].isdigit():
            print(c(RED, "Usage: python lernc.py hint <n>"))
            return
        cmd_hint(int(args[1]))
    elif cmd == "reset":
        if len(args) < 2 or not args[1].isdigit():
            print(c(RED, "Usage: python lernc.py reset <n>"))
            return
        cmd_reset(int(args[1]))
    else:
        print(c(RED, f"Unknown command: {cmd}"))
        usage()


if __name__ == "__main__":
    main()
