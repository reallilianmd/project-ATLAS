import subprocess
from pathlib import Path
import time

base_dir = Path(__file__).parent
cpp_file = base_dir / "program.cpp"
exe_file = base_dir / "program"

# Compile ONCE
subprocess.run([
    "g++", str(cpp_file),
    "-o", str(exe_file),
    "-lmuparser"
], check=True)


def send_to_cpp(exp):
    start = time.perf_counter()

    process = subprocess.run(
        [str(exe_file)],
        input=exp,
        text=True,
        capture_output=True,
        check=True
    )

    print("Result:", process.stdout.strip())

    ms = (time.perf_counter() - start) * 1000
    print(f"Execution time (Python): {ms:.3f} ms")

def main_UI():
    print("[]===========================================[]")
    print(" |              MINI CALCULATOR              | ")
    print(" |===========================================| ")
    print(" |         [ 7 ]     [ 8 ]     [ 9 ]         | ")
    print(" |         [ 4 ]     [ 5 ]     [ 6 ]         | ")
    print(" |         [ 1 ]     [ 2 ]     [ 3 ]         | ")
    print(" |         [ 0 ]     [ . ]     [ = ]         | ")
    print(" |===========================================| ")
    print(" |         [ + ]     [ - ]     [ * ]         | ")
    print(" |                   [ / ]                   | ")
    print("[]===========================================[]")
    exp = input("Enter an expression: ")
    send_to_cpp(exp)


main_UI()
