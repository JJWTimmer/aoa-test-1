import os
import random
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from hello.greeting import goodbye, greet, main, random_appointment_date


def test_greet():
    assert greet("world") == "Hello, world!"


def test_goodbye():
    assert goodbye("world") == "Goodbye, world!"


def test_goodbye_with_next_appointment_uses_dd_mm_yyyy():
    assert (
        goodbye("world", date(2026, 12, 25))
        == "Goodbye, world! Your next appointment is on 25-12-2026."
    )


def test_random_appointment_date_is_between_1_and_30_days_ahead():
    today = date(2026, 12, 14)
    seen = set()
    rng = random.Random(0)
    for _ in range(500):
        d = random_appointment_date(today, rng)
        delta = (d - today).days
        assert 1 <= delta <= 30
        seen.add(delta)
    assert seen == set(range(1, 31))


def test_random_appointment_date_defaults_to_today():
    class FixedRandom(random.Random):
        def randint(self, a, b):
            return 30

    today = date.today()
    result = random_appointment_date(rng=FixedRandom())
    assert result == today.fromordinal(today.toordinal() + 30)


def test_main_prints_greeting_and_goodbye(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt="": "  Ada  ")
    monkeypatch.setattr("hello.greeting.random_appointment_date", lambda: date(2027, 1, 2))
    main()
    assert capsys.readouterr().out == (
        "Hello, Ada!\nGoodbye, Ada! Your next appointment is on 02-01-2027.\n"
    )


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
    assert re.search(
        r"Hello, Ada!\nGoodbye, Ada! Your next appointment is on \d{2}-\d{2}-\d{4}\.\n$",
        result.stdout,
    )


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
