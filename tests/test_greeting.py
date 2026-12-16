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


def test_name_flag_skips_prompt(monkeypatch, capsys):
    def fail_input(_prompt=""):
        raise AssertionError("input() should not be called when --name is given")

    monkeypatch.setattr("builtins.input", fail_input)
    monkeypatch.setattr("hello.greeting.random_appointment_date", lambda: date(2027, 1, 2))
    main(["--name", "  Grace  "])
    assert capsys.readouterr().out == (
        "Hello, Grace!\nGoodbye, Grace! Your next appointment is on 02-01-2027.\n"
    )


def test_name_flag_short_form(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt="": "unused")
    monkeypatch.setattr("hello.greeting.random_appointment_date", lambda: date(2027, 1, 2))
    main(["-n", "Linus"])
    assert capsys.readouterr().out == (
        "Hello, Linus!\nGoodbye, Linus! Your next appointment is on 02-01-2027.\n"
    )


def test_script_run_name_flag():
    src = Path(__file__).resolve().parent.parent / "src"
    result = subprocess.run(
        [sys.executable, "-m", "hello.greeting", "--name", "Ada"],
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONPATH": str(src)},
        check=True,
    )
    assert re.search(
        r"Hello, Ada!\nGoodbye, Ada! Your next appointment is on \d{2}-\d{2}-\d{4}\.\n$",
        result.stdout,
    )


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


def test_current_time_formats_hours_and_minutes():
    from datetime import datetime

    from hello.greeting import current_time

    assert current_time(datetime(2026, 12, 14, 9, 5, 42)) == "The time is 09:05."


def test_time_flag_prints_current_time(monkeypatch, capsys):
    from datetime import datetime

    from hello import greeting

    monkeypatch.setattr("builtins.input", lambda _prompt="": "Ada")
    monkeypatch.setattr(greeting, "_now", lambda: datetime(2026, 12, 14, 17, 30))
    monkeypatch.setattr("hello.greeting.random_appointment_date", lambda: date(2027, 1, 2))
    main(["--time"])
    assert capsys.readouterr().out == (
        "Hello, Ada!\nGoodbye, Ada! Your next appointment is on 02-01-2027.\nThe time is 17:30.\n"
    )


def test_default_run_does_not_print_time(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt="": "Ada")
    main([])
    assert "time" not in capsys.readouterr().out
