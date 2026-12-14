import argparse
import sys

from hello import __version__


def greet(name: str) -> str:
    return f"Hello, {name}!"


def goodbye(name: str) -> str:
    return f"Goodbye, {name}!"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "-n", "--name", help="name to greet (skips the interactive prompt)", default=None
    )
    args = parser.parse_args([] if argv is None else argv)
    if args.name is not None:
        name = args.name.strip()
    else:
        name = input("What is your name? ").strip()
    print(greet(name))
    print(goodbye(name))


if __name__ == "__main__":
    main(sys.argv[1:])
