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


def test_version_flag_prints_version_and_exits(capsys):
    import pytest

    from hello import __version__

    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out == f"hello {__version__}\n"


def test_script_run_version_flag():
    src = Path(__file__).resolve().parent.parent / "src"
    result = subprocess.run(
        [sys.executable, "-m", "hello.greeting", "--version"],
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONPATH": str(src)},
        check=True,
    )
    assert result.stdout == "hello 0.1.0\n"
