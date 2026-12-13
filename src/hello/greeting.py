def greet(name: str) -> str:
    return f"Hello, {name}!"


def goodbye(name: str) -> str:
    return f"Goodbye, {name}!"


def main() -> None:
    name = input("What is your name? ").strip()
    print(greet(name))
    print(goodbye(name))


if __name__ == "__main__":
    main()
