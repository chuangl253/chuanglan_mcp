"""
代码检查脚本
"""

import subprocess
import sys


def run_ruff_check():
    """运行 Ruff 代码检查"""
    cmd = [sys.executable, "-m", "ruff", "check", "src/"]
    result = subprocess.run(cmd)
    return result.returncode == 0


def run_ruff_format():
    """运行 Ruff 格式化"""
    cmd = [sys.executable, "-m", "ruff", "format", "src/"]
    subprocess.run(cmd)


def run_mypy():
    """运行 MyPy 类型检查"""
    cmd = [sys.executable, "-m", "mypy", "src/"]
    result = subprocess.run(cmd)
    return result.returncode == 0


def lint():
    """运行所有检查"""
    print("Running Ruff check...")
    check_ok = run_ruff_check()

    print("Running Ruff format...")
    run_ruff_format()

    print("Running MyPy...")
    mypy_ok = run_mypy()

    if check_ok and mypy_ok:
        print("\n✓ All checks passed!")
        sys.exit(0)
    else:
        print("\n✗ Some checks failed!")
        sys.exit(1)


if __name__ == "__main__":
    lint()
