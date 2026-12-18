"""The page generator must not replace the maintained project runner."""

import hashlib
import shutil
from pathlib import Path

import pytest

from render_pages import EXERCISES, main

COURSE = Path(__file__).resolve().parents[1]
RUNNER = COURSE / "project" / "run_project.py"


def _digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_generator_leaves_the_project_runner_and_writes_pages(tmp_path):
    before = _digest(RUNNER)
    dest = tmp_path / "course"
    (dest / "project").mkdir(parents=True)
    shutil.copyfile(RUNNER, dest / "project" / "run_project.py")
    copied = _digest(dest / "project" / "run_project.py")
    main(dest)
    assert _digest(RUNNER) == before
    assert _digest(dest / "project" / "run_project.py") == copied
    text = (dest / "project" / "run_project.py").read_text(encoding="utf-8")
    assert "def check_shells(" in text
    assert "teaching_cable_net" in text
    assert "project/run_project.py" not in EXERCISES
    lesson = (dest / "lessons" / "19-project.html").read_text(encoding="utf-8")
    assert "cable net" in lesson.lower()
    assert "not a shell" in lesson.lower()
    lab = (dest / "labs" / "buckling.html").read_text(encoding="utf-8")
    assert "does not run CalculiX" in lab or "does not run Python" in lab
    assert len(list((dest / "lessons").glob("*.html"))) == 20
    assert (dest / "calculix" / "scordelis_n4.inp").is_file()


def test_generator_refuses_to_invent_a_missing_runner(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(SystemExit, match="does not recreate"):
        main(empty)
    assert not (empty / "project" / "run_project.py").exists()
    assert not (empty / "lessons").exists()


def test_generator_refuses_an_obsolete_runner(tmp_path):
    course = tmp_path / "course"
    (course / "project").mkdir(parents=True)
    stale = course / "project" / "run_project.py"
    stale.write_text("print('old snapshot')\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="will not replace"):
        main(course)
    assert stale.read_text(encoding="utf-8") == "print('old snapshot')\n"
    assert not (course / "lessons").exists()
