import subprocess
import sys
from pathlib import Path

import cv2
import pandas as pd
import pytest

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "face-detector"), str(ROOT / "resizing-images")]

import convert_json_to_csv
import facedetector
import resizeBatchImagesScript
import url_shortener


def run(script, *args, cwd):
    return subprocess.run(
        [sys.executable, str(ROOT / script), *map(str, args)],
        cwd=cwd, capture_output=True, text=True,
    )


def test_flatten_json():
    assert convert_json_to_csv.flatten_json({"a": {"b": [1, {"c": 2}]}}) == {"a_b_0": 1, "a_b_1_c": 2}


def test_convert_sample_matches_data_csv(tmp_path):
    result = run("convert_json_to_csv.py", cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "data.csv").read_text() == (ROOT / "data.csv").read_text()


def test_convert_list_of_plain_values(tmp_path):
    convert_json_to_csv.json_to_csv("[1, 2]", tmp_path / "out.csv")
    assert list(pd.read_csv(tmp_path / "out.csv")["value"]) == [1, 2]


def test_convert_reports_bad_json(tmp_path):
    (tmp_path / "bad.json").write_text("{nope")
    result = run("convert_json_to_csv.py", "bad.json", cwd=tmp_path)
    assert result.returncode == 1
    assert "not valid JSON" in result.stderr


def test_shorten_and_expand(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code = url_shortener.shorten_url("https://example.com")
    assert len(code) == 7
    assert url_shortener.shorten_url("https://example.com") == code
    assert url_shortener.shorten_url("https://example.org") != code
    assert url_shortener.expand_url(code) == "https://example.com"
    assert url_shortener.expand_url("missing") is None


def test_shortener_command_line(tmp_path):
    code = run("url_shortener.py", "shorten", "https://example.com", cwd=tmp_path).stdout.strip()
    assert run("url_shortener.py", "expand", code, cwd=tmp_path).stdout.strip() == "https://example.com"
    assert run("url_shortener.py", "expand", "missing", cwd=tmp_path).returncode == 1


def test_detects_faces():
    assert len(facedetector.detect_faces(cv2.imread(str(ROOT / "face-detector" / "group.jpg")))) > 1


def test_face_detector_command_line(tmp_path):
    assert run("face-detector/facedetector.py", "--output", "faces.jpg", cwd=tmp_path).returncode == 0
    assert (tmp_path / "faces.jpg").exists()
    result = run("face-detector/facedetector.py", "missing.jpg", cwd=tmp_path)
    assert result.returncode == 1
    assert "Could not read image" in result.stderr


def test_resize_one_image(tmp_path):
    before = cv2.imread(str(ROOT / "resizing-images" / "potrait.jpg"))
    assert run("resizing-images/resizeScript.py", cwd=tmp_path).returncode == 0
    after = cv2.imread(str(tmp_path / "NewPotrait.jpg"))
    assert after.shape[0] == pytest.approx(before.shape[0] / 2, abs=1)
    assert after.shape[1] == pytest.approx(before.shape[1] / 2, abs=1)


def test_resize_folder_keeps_proportions_and_can_run_twice(tmp_path):
    img = cv2.imread(str(ROOT / "resizing-images" / "potrait.jpg"))
    cv2.imwrite(str(tmp_path / "wide.jpg"), cv2.resize(img, (700, 100)))

    for _ in range(2):
        resizeBatchImagesScript.resize_folder(tmp_path, 350, 250)

    assert sorted(p.name for p in tmp_path.iterdir()) == ["batch_resized_wide.jpg", "wide.jpg"]
    assert cv2.imread(str(tmp_path / "batch_resized_wide.jpg")).shape[:2] == (50, 350)


def test_world_map(tmp_path):
    # Run a copy, so the test doesn't overwrite a map you made
    for name in ("world-map.py", "volcanoes.txt", "world.json"):
        (tmp_path / name).write_bytes((ROOT / "mapping" / name).read_bytes())
    result = subprocess.run([sys.executable, "world-map.py"], cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    html = (tmp_path / "WorldMap.html").read_text(encoding="utf-8")
    assert "openstreetmap" in html.lower()
    assert "New Delhi" in html
