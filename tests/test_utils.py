"""Tests for key_detect.utils."""

from __future__ import annotations

from pathlib import Path

import pytest

from key_detect.utils import (
    camelot_notation,
    format_duration,
    note_name,
    resolve_audio_paths,
    validate_audio_file,
)


class TestValidateAudioFile:
    def test_valid_wav(self, c_major_wav: Path) -> None:
        result = validate_audio_file(c_major_wav)
        assert result == c_major_wav.resolve()

    def test_file_not_found(self, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError, match="File not found"):
            validate_audio_file(tmp_path / "nonexistent.wav")

    def test_unsupported_extension(self, tmp_path: Path) -> None:
        txt = tmp_path / "test.txt"
        txt.write_text("hello")
        with pytest.raises(ValueError, match="Unsupported format"):
            validate_audio_file(txt)

    def test_directory_raises(self, tmp_path: Path) -> None:
        with pytest.raises(ValueError, match="Not a file"):
            validate_audio_file(tmp_path)


class TestResolveAudioPaths:
    def test_single_file(self, c_major_wav: Path) -> None:
        result = resolve_audio_paths(c_major_wav)
        assert result == [c_major_wav.resolve()]

    def test_directory(self, tmp_audio_dir: Path) -> None:
        result = resolve_audio_paths(tmp_audio_dir)
        assert len(result) >= 3
        assert all(p.suffix == ".wav" for p in result)

    def test_nonexistent_path(self, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            resolve_audio_paths(tmp_path / "nope")

    def test_empty_directory(self, tmp_path: Path) -> None:
        with pytest.raises(ValueError, match="No audio files found"):
            resolve_audio_paths(tmp_path)


class TestFormatDuration:
    def test_zero(self) -> None:
        assert format_duration(0.0) == "0:00"

    def test_typical(self) -> None:
        assert format_duration(185.5) == "3:05"

    def test_exact_minute(self) -> None:
        assert format_duration(120.0) == "2:00"


class TestNoteName:
    def test_all_notes(self) -> None:
        expected = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        for i, name in enumerate(expected):
            assert note_name(i) == name

    def test_wrap_around(self) -> None:
        assert note_name(12) == "C"
        assert note_name(13) == "C#"


class TestCamelotNotation:
    def test_c_major(self) -> None:
        assert camelot_notation(0, "major") == "8B"

    def test_a_minor(self) -> None:
        assert camelot_notation(9, "minor") == "11A"

    def test_g_major(self) -> None:
        assert camelot_notation(7, "major") == "9B"

    def test_all_major(self) -> None:
        for i in range(12):
            result = camelot_notation(i, "major")
            assert result.endswith("B")

    def test_all_minor(self) -> None:
        for i in range(12):
            result = camelot_notation(i, "minor")
            assert result.endswith("A")
