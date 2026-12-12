import dataclasses
import pathlib
from typing import Generator

import pytest

from advent_of_code_templater import daily_files

HERE = pathlib.Path(__file__).parent


def _read(path: pathlib.Path) -> str:
    return path.read_text("utf-8").strip()


@dataclasses.dataclass
class TemplateFixture:
    in_: pathlib.Path
    out: pathlib.Path
    expected_warnings: int = dataclasses.field(default=0)

    def __post_init__(self):
        self.expected_warnings = len([p for p in self.in_.iterdir() if p.is_dir()])


def _collect_templates() -> list[TemplateFixture]:
    return [
        TemplateFixture(in_=templ / "in", out=templ / "out")
        for templ in (HERE / "templates").iterdir()
    ]


@pytest.fixture(
    scope="module",
    params=_collect_templates(),
)
def template(request: pytest.FixtureRequest) -> Generator[TemplateFixture]:
    yield request.param


def test__files_can_be_created(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
    recwarn: pytest.WarningsRecorder,
    template: TemplateFixture,
):
    year, day = 2020, 1
    solution_root = tmp_path
    rendered_root = solution_root / f"year_{year}/day_{day:02d}"

    daily_files.create_files(
        year=year,
        day=day,
        template_path=template.in_,
        solution_root=solution_root,
    )

    assert len(recwarn) == template.expected_warnings
    assert rendered_root.exists()
    for path in template.in_.iterdir():
        if path.is_dir():
            continue
        assert (rendered_root / path.name).exists()
        actual = _read(rendered_root / path.name)
        expected = _read(template.out / path.name)
        assert actual == expected
