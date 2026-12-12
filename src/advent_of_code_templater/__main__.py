from __future__ import annotations

import argparse
import datetime
import importlib.metadata
import pathlib
import warnings
from collections.abc import Sequence

from advent_of_code_templater import daily_files

RED = "\033[0;31m"
GREEN = "\033[0;32m"
YELLOW = "\033[0;33m"
BLUE = "\033[0;34m"
MAGENTA = "\033[0;35m"
CYAN = "\033[0;36m"
GREY = "\033[38;5;240m"
BOLD = "\033[1m"
RESET = "\033[0m"


def colour(text: str, colour_: str) -> str:
    return f"{colour_}{text}{RESET}"


def _get_version() -> str:
    return f"%(prog)s {importlib.metadata.version('advent-of-code-templater')}"


def _create(args: argparse.Namespace) -> int:
    with warnings.catch_warnings(record=True) as record:
        try:
            daily_files.create_files(
                year=args.year,
                day=args.day,
                template_path=args.template_dir,
                solution_root=args.solution_dir,
            )
        except Exception as err:
            print(colour(f"error: {err}", RED))
            return 1

    for warning in record:
        print(colour(f"warning: {warning.message}", YELLOW))

    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """
    Parse the arguments and run the command.
    """

    parser = argparse.ArgumentParser()
    parser.add_argument(
        *("-v", "--version"),
        action="version",
        version=_get_version(),
    )
    parser.add_argument(
        *("-y", "--year"),
        type=int,
        default=datetime.date.today().year,
        help="the day to generate the template for. defaults to %(default)s",
    )
    parser.add_argument(
        *("-d", "--day"),
        default=datetime.date.today().day,
        help="the day to generate the template for. defaults to %(default)s",
    )
    parser.add_argument(
        *("-t", "--template-dir"),
        type=pathlib.Path,
        default=pathlib.Path.cwd() / "template",
        help="the path to the template directory. defaults to %(default)s",
    )
    parser.add_argument(
        *("-s", "--solution-dir"),
        type=pathlib.Path,
        default=pathlib.Path.cwd() / "solution",
        help="the root path to render the template into. templates will be rendered at 'solution-dir/year_0000/day_00/'. defaults to %(default)s",
    )

    args = parser.parse_args(argv)
    return _create(args)


if __name__ == "__main__":
    raise SystemExit(main())  # pragma: no cover
