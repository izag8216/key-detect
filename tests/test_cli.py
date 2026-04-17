"""Tests for key_detect.cli."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from key_detect.cli import main


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


class TestVersion:
    def test_version(self, runner: CliRunner) -> None:
        result = runner.invoke(main, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output


class TestDetect:
    def test_detect_text(self, runner: CliRunner, c_major_wav: Path) -> None:
        result = runner.invoke(main, ["detect", str(c_major_wav)])
        assert result.exit_code == 0
        assert "Key:" in result.output
        assert "Confidence:" in result.output

    def test_detect_json(self, runner: CliRunner, c_major_wav: Path) -> None:
        result = runner.invoke(main, ["detect", str(c_major_wav), "--format", "json"])
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert "key" in data
        assert "mode" in data
        assert "confidence" in data

    def test_detect_verbose(self, runner: CliRunner, c_major_wav: Path) -> None:
        result = runner.invoke(main, ["detect", str(c_major_wav), "-v"])
        assert result.exit_code == 0
        assert "Alternatives:" in result.output
        assert "Tuning:" in result.output

    def test_detect_nonexistent(self, runner: CliRunner) -> None:
        result = runner.invoke(main, ["detect", "/nonexistent.wav"])
        assert result.exit_code != 0


class TestBatch:
    def test_batch_text(self, runner: CliRunner, tmp_audio_dir: Path) -> None:
        result = runner.invoke(main, ["batch", str(tmp_audio_dir)])
        assert result.exit_code == 0
        assert "Key:" in result.output

    def test_batch_json(self, runner: CliRunner, tmp_audio_dir: Path) -> None:
        result = runner.invoke(main, ["batch", str(tmp_audio_dir), "--format", "json"])
        assert result.exit_code == 0
        data = json.loads(result.output)
        assert isinstance(data, list)
        assert len(data) >= 3

    def test_batch_sort_key(self, runner: CliRunner, tmp_audio_dir: Path) -> None:
        result = runner.invoke(
            main, ["batch", str(tmp_audio_dir), "--sort", "key", "--format", "json"]
        )
        assert result.exit_code == 0
        data = json.loads(result.output)
        keys = [d["key"] for d in data]
        assert keys == sorted(keys)

    def test_batch_min_confidence(self, runner: CliRunner, tmp_audio_dir: Path) -> None:
        result = runner.invoke(
            main,
            [
                "batch",
                str(tmp_audio_dir),
                "--min-confidence",
                "0.99",
                "--format",
                "json",
            ],
        )
        # May or may not have results depending on analysis
        if result.exit_code == 0:
            data = json.loads(result.output)
            for d in data:
                assert d["confidence"] >= 0.99

    def test_batch_recursive(self, runner: CliRunner, tmp_audio_dir: Path) -> None:
        result = runner.invoke(
            main, ["batch", str(tmp_audio_dir), "-r", "--format", "json"]
        )
        assert result.exit_code == 0


class TestKeys:
    def test_keys_command(self, runner: CliRunner) -> None:
        result = runner.invoke(main, ["keys"])
        assert result.exit_code == 0
        assert "Camelot Wheel" in result.output
        assert "C major" in result.output
        assert "A minor" in result.output
