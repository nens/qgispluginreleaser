import subprocess
from unittest import mock

import pytest

from qgispluginreleaser.entry_point import create_zipfile


def _return_metadata():
    return "metadata.txt"


def _mock_glob(something):
    return ["something.zip"]


def test_failed_build_does_not_copy_old_archive(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "metadata.txt").write_text("qgisMinimumVersion=3.0")
    (tmp_path / "old.zip").touch()
    error = subprocess.CalledProcessError(2, ["make", "zip"])
    with mock.patch("subprocess.check_call", side_effect=error) as build:
        with pytest.raises(subprocess.CalledProcessError):
            create_zipfile({"version": "1.0", "workingdir": tmp_path})
    build.assert_called_once_with(["make", "zip"])
    assert not (tmp_path / "old.1.0.zip").exists()


def test_missing_zip_after_successful_build(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "metadata.txt").write_text("qgisMinimumVersion=3.0")
    with mock.patch("subprocess.check_call"):
        with pytest.raises(FileNotFoundError, match="make zip"):
            create_zipfile({})


def test_ziprename():
    with mock.patch(
        "qgispluginreleaser.entry_point.find_metadata_file", _return_metadata
    ):
        with mock.patch("subprocess.check_call"):  # "make zip"
            with mock.patch("glob.glob", _mock_glob):
                with mock.patch("shutil.copy") as mocked:
                    create_zipfile({"version": "1.0", "workingdir": "/tmp"})
                    mocked.assert_called_with("something.zip", "/tmp/something.1.0.zip")
