import pathlib

import pytest

from advent_of_code_templater import daily_files

HERE = pathlib.Path(__file__).parent


def _read_fixture(name: str) -> str:
    path = HERE / "fixtures" / name
    return path.read_text("utf-8").strip()


def test__files_can_be_created(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
):
    year, day = 2020, 1
    solution_root = tmp_path
    # monkeypatch.chdir(HERE)
    monkeypatch.setattr(pathlib.Path, "cwd", lambda: HERE)
    daily_files.create_files(year, day, solution_root)

    assert (tmp_path / f"year_{year}/day_{day:02d}").exists()
    assert (tmp_path / f"year_{year}/day_{day:02d}/main.py").exists()
    assert (tmp_path / f"year_{year}/day_{day:02d}/sample.data").exists()
    assert (tmp_path / f"year_{year}/day_{day:02d}/part-1.sql").exists()
    assert (tmp_path / f"year_{year}/day_{day:02d}/part-2.sql").exists()

    main_content = (
        (tmp_path / f"year_{year}/day_{day:02d}/main.py").read_text().strip()
    )
    assert main_content == _read_fixture("mock_main.py")

    part_1_content = (
        (tmp_path / f"year_{year}/day_{day:02d}/part-1.sql").read_text().strip()
    )
    assert part_1_content == _read_fixture("mock_part.sql")

    part_2_content = (
        (tmp_path / f"year_{year}/day_{day:02d}/part-2.sql").read_text().strip()
    )
    assert part_2_content == _read_fixture("mock_part.sql")
