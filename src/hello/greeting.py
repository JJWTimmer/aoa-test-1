import argparse
import random
import sys
from datetime import date, datetime, timedelta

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


def _now() -> datetime:
    return datetime.now()


def current_time(now: datetime) -> str:
    return f"The time is {now:%H:%M}."


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "-n", "--name", help="name to greet (skips the interactive prompt)", default=None
    )
    parser.add_argument("--time", action="store_true", help="also print the current time")
    args = parser.parse_args([] if argv is None else argv)
    if args.name is not None:
        name = args.name.strip()
    else:
        name = input("What is your name? ").strip()
    print(greet(name))
    print(goodbye(name, random_appointment_date()))
    if args.time:
        print(current_time(_now()))


if __name__ == "__main__":
    main(sys.argv[1:])
