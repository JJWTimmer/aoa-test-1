import os
import subprocess
import sys
from pathlib import Path

from hello.greeting import goodbye, greet, main


def test_greet():
    assert greet("world") == "Hello, world!"


def test_goodbye():
    assert goodbye("world") == "Goodbye, world!"


def test_main_prints_greeting_and_goodbye(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt="": "  Ada  ")
    main()
    assert capsys.readouterr().out == "Hello, Ada!\nGoodbye, Ada!\n"


def test_script_run_says_goodbye_to_user():
    src = Path(__file__).resolve().parent.parent / "src"
    result = subprocess.run(
        [sys.executable, "-m", "hello.greeting"],
        input="Ada\n",
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONPATH": str(src)},
        check=True,
    )
    assert result.stdout.endswith("Hello, Ada!\nGoodbye, Ada!\n")
