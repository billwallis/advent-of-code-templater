from __future__ import annotations

import argparse
import datetime
import importlib.metadata
import pathlib
from collections.abc import Sequence

from advent_of_code_templater import daily_files


def _get_version() -> str:
    return f"%(prog)s {importlib.metadata.version('advent-of-code-templater')}"


def _create(year: int, day: int, solution_root: pathlib.Path) -> int:
    daily_files.create_files(
        year=year,
        day=day,
        solution_root=solution_root,
    )
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """
    Parse the arguments and run the command.
    """

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=_get_version(),
    )
    parser.add_argument("--day", type=int, default=datetime.date.today().day)
    parser.add_argument("--year", type=int, default=datetime.date.today().year)
    parser.add_argument("--dir", type=pathlib.Path, default=pathlib.Path.cwd())

    args = parser.parse_args(argv)
    return _create(
        year=args.year,
        day=args.day,
        solution_root=args.dir,
    )


if __name__ == "__main__":
    raise SystemExit(main())  # pragma: no cover
