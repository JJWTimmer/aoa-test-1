import argparse
import random
import sys
from datetime import date, timedelta

from hello import __version__


def greet(name: str) -> str:
    return f"Hello, {name}!"


def random_appointment_date(today: date | None = None, rng: random.Random | None = None) -> date:
    """Return a random date between 1 and 30 days from today (inclusive)."""
    today = date.today() if today is None else today
    rng = random if rng is None else rng
    return today + timedelta(days=rng.randint(1, 30))


def goodbye(name: str, next_appointment: date | None = None) -> str:
    if next_appointment is None:
        return f"Goodbye, {name}!"
    return f"Goodbye, {name}! Your next appointment is on {next_appointment:%d-%m-%Y}."


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.parse_args([] if argv is None else argv)
    name = input("What is your name? ").strip()
    print(greet(name))
    print(goodbye(name, random_appointment_date()))


if __name__ == "__main__":
    main(sys.argv[1:])
