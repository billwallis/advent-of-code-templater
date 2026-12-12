import dataclasses
import pathlib
import shutil
import warnings

import jinja2


@dataclasses.dataclass
class TemplateParameters:
    day: int
    year: int
    title: str


def _apply_template(
    target: pathlib.Path,
    parameters: TemplateParameters,
) -> None:
    target.write_text(
        jinja2
        .Template(source=target.read_text())
        .render(dataclasses.asdict(parameters))
    )


def _copy_file_to_target(
    source: pathlib.Path,
    destination: pathlib.Path,
    parameters: TemplateParameters,
) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    # This is not atomic: it copies, then modifies. For atomicity, we should
    # modify in transit or modify a temporary intermediate file
    shutil.copy(src=source, dst=destination)
    _apply_template(target=destination, parameters=parameters)


def _create_files(
    template_path: pathlib.Path,
    solution_root: pathlib.Path,
    parameters: TemplateParameters,
) -> None:
    template_target = solution_root / f"year_{parameters.year}/day_{parameters.day:02d}"
    template_target.mkdir(parents=True, exist_ok=False)
    for file in template_path.iterdir():
        if file.is_dir():
            warnings.warn(f"subdirectories are currently not supported. skipping '{file.as_posix()}'")
            # print(f"warning: subdirectories are currently not supported. skipping '{file.as_posix()}'")
            continue

        _copy_file_to_target(
            source=file,
            destination=template_target / file.name,
            parameters=parameters,
        )


def create_files(
    year: int,
    day: int,
    template_path: pathlib.Path,
    solution_root: pathlib.Path,
) -> None:
    """
    Create the template files for the day.
    """

    _create_files(
        template_path=template_path,
        solution_root=solution_root,
        parameters=TemplateParameters(
            year=year,
            day=day,
            title="[Problem title]",
        )
    )
