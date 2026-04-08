import subprocess
import sys
from pathlib import Path


def test_main_prints_hello():
    # Run the project's hello.py script and capture output
    script = Path(__file__).parent.parent / "hello.py"
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
    assert result.returncode == 0
    assert result.stdout.strip() == "Hello, world!"

