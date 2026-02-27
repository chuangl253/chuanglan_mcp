"""
运行测试脚本
"""

import subprocess
import sys


def run_tests():
    """运行所有测试"""
    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "tests/",
        "-v",
        "--tb=short",
        "--cov=chuanglan_mcp",
        "--cov-report=term-missing",
    ]

    result = subprocess.run(cmd)
    sys.exit(result.returncode)


if __name__ == "__main__":
    run_tests()
