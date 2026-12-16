# hello

A small command-line script that greets you, says goodbye with a random next appointment date,
and can optionally print the current time.

## Requirements

- Python 3.12 or newer

## Setup

Install the development dependencies:

    python -m pip install -r requirements-dev.txt

## Usage

Run the script from the repository root with `PYTHONPATH=src`:

    PYTHONPATH=src python -m hello.greeting [options]

Without options, the script prompts for your name:

    $ PYTHONPATH=src python -m hello.greeting
    What is your name? Ada
    Hello, Ada!
    Goodbye, Ada! Your next appointment is on 15-01-2027.

### Options

| Option | Description |
|---|---|
| `-n NAME`, `--name NAME` | Greet `NAME` directly instead of prompting interactively. Leading and trailing whitespace is trimmed. |
| `--time` | Also print the current time in `HH:MM` format after the greeting and goodbye. |
| `--version` | Print the script version (for example `hello 0.1.0`) and exit. |
| `-h`, `--help` | Show usage information and exit. |

### Examples

Pass a name without being prompted:

    $ PYTHONPATH=src python -m hello.greeting --name Ada
    Hello, Ada!
    Goodbye, Ada! Your next appointment is on 15-01-2027.

Print the greeting, goodbye, and current time:

    $ PYTHONPATH=src python -m hello.greeting -n Ada --time
    Hello, Ada!
    Goodbye, Ada! Your next appointment is on 15-01-2027.
    The time is 17:30.

Show the version:

    $ PYTHONPATH=src python -m hello.greeting --version
    hello 0.1.0

## Output

- The greeting is always `Hello, <name>!`.
- The goodbye line is `Goodbye, <name>!` when no appointment date is supplied. When run normally,
  a random appointment date between 1 and 30 days from today is included and formatted as
  `DD-MM-YYYY`.
- With `--time`, a final line prints the current time as `The time is HH:MM.`.

## Development

Run the tests:

    python -m pytest -q

Lint and format the code:

    ruff check .
    ruff format .
