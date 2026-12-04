"""Tests of the data release.

The folder `data/` holds the records that were analysed and the outputs that
the run manifests describe, and nothing else. Every file must be the one a
recorded run read or wrote: inputs are held to the recorded input digests,
outputs to the output digests of the manifests, and the data stages and the
application must produce the recorded outputs again from the released inputs.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from groupseq import application, coding, ingest, provenance, rebuild, tables
from groupseq.config import Settings, locate_inherited, locate_inputs

PIPELINE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PIPELINE_DIR / "data"
MANIFEST_DIR = PIPELINE_DIR / "provenance" / "manifests"
# The earlier coded table that the rebuilt exchanges are reconciled with. No manifest lists it as an
# input, so its digest is stated here; the reproduction test below shows that it is the table used.
INHERITED_DIGEST = "36c1eae7977323ebd56baeb944f3183d42b159a4defe973448f36a1b67b31736"


def release_settings(scratch: Path) -> Settings:
    """Settings that read the released inputs and write to a scratch folder."""
    paths = tables.read_json(PIPELINE_DIR / "config" / "paths.data.json")
    return Settings(
        pipeline=tables.read_json(PIPELINE_DIR / "config" / "pipeline.json"),
        paths=paths,
        pipeline_dir=PIPELINE_DIR,
        input_root=(PIPELINE_DIR / paths["input_root"]).resolve(),
        work_dir=scratch / "work",
        provenance_dir=scratch / "provenance",
    )


def recorded_outputs() -> dict[str, str]:
    """The digest of every output, as stated by the latest manifest that lists it."""
    out = {}
    for path in sorted(MANIFEST_DIR.glob("manifest_*.json")):
        out.update(json.loads(path.read_text(encoding="ascii"))["output_digests"])
    return out


def files_under(folder: Path) -> set[str]:
    return {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}


def test_data_folder_holds_inputs_outputs_and_a_description_only():
    assert {p.name for p in DATA_DIR.iterdir()} == {"README.md", "raw", "outputs"}
    assert (DATA_DIR / "README.md").read_bytes().isascii()


def test_released_inputs_are_the_recorded_inputs(tmp_path):
    settings = release_settings(tmp_path)
    inputs = locate_inputs(settings)
    recorded = json.loads((PIPELINE_DIR / "provenance" / "input_digests.json").read_text(encoding="ascii"))
    assert provenance.digest_inputs(inputs) == recorded
    inherited = locate_inherited(settings)
    assert inherited is not None and provenance.sha256_file(inherited) == INHERITED_DIGEST
    expected = {p.relative_to(DATA_DIR / "raw").as_posix() for p in list(inputs.values()) + [inherited]}
    assert files_under(DATA_DIR / "raw") == expected


def test_released_outputs_are_the_outputs_of_the_recorded_runs():
    recorded = {name.removeprefix("work/"): digest for name, digest in recorded_outputs().items()}
    assert files_under(DATA_DIR / "outputs") == set(recorded)
    changed = [name for name, digest in recorded.items()
               if provenance.sha256_file(DATA_DIR / "outputs" / name) != digest]
    assert changed == []


def test_release_paths_write_to_a_folder_of_their_own_inside_the_ignored_working_folder():
    """A run on the released records must not write to tracked folders nor be taken for the recorded run."""
    paths = tables.read_json(PIPELINE_DIR / "config" / "paths.data.json")
    assert paths["input_root"] == "data/raw"
    for key in ("work_dir", "provenance_dir"):
        assert paths[key] == "work/release" or paths[key].startswith("work/release/"), key
    example = tables.read_json(PIPELINE_DIR / "config" / "paths.example.json")
    assert paths["file_patterns"] == example["file_patterns"]


@pytest.mark.slow
def test_data_stages_and_application_reproduce_from_the_released_inputs(tmp_path):
    settings = release_settings(tmp_path)
    recorded = recorded_outputs()
    checked = 0
    for run in (ingest.run, rebuild.run, coding.run, application.run):
        for path in run(settings)["outputs"]:
            name = "work/" + path.relative_to(settings.work_dir).as_posix()
            assert provenance.sha256_file(path) == recorded[name], f"{name} is not reproduced"
            released = DATA_DIR / "outputs" / path.relative_to(settings.work_dir)
            assert released.read_bytes() == path.read_bytes(), f"{name} differs from the released copy"
            checked += 1
    assert checked >= 20
