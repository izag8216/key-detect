"""Tests for key_detect.core."""

from __future__ import annotations

from pathlib import Path

import pytest

from key_detect.core import analyze_batch, analyze_file


class TestAnalyzeFile:
    def test_wav_file(self, c_major_wav: Path) -> None:
        result = analyze_file(c_major_wav)
        assert result.key
        assert result.mode in ("major", "minor")
        assert result.confidence >= 0.0
        assert result.path == str(c_major_wav.resolve())

    def test_file_not_found(self) -> None:
        with pytest.raises(FileNotFoundError):
            analyze_file("/nonexistent/file.wav")

    def test_unsupported_format(self, tmp_path: Path) -> None:
        txt = tmp_path / "test.txt"
        txt.write_text("hello")
        with pytest.raises(ValueError, match="Unsupported format"):
            analyze_file(txt)


class TestAnalyzeBatch:
    def test_directory(self, tmp_audio_dir: Path) -> None:
        results = analyze_batch(tmp_audio_dir)
        assert len(results) >= 3

    def test_single_file(self, c_major_wav: Path) -> None:
        results = analyze_batch(c_major_wav)
        assert len(results) == 1

    def test_min_confidence(self, tmp_audio_dir: Path) -> None:
        all_results = analyze_batch(tmp_audio_dir)
        filtered = analyze_batch(tmp_audio_dir, min_confidence=0.99)
        assert len(filtered) <= len(all_results)

    def test_sort_by_key(self, tmp_audio_dir: Path) -> None:
        results = analyze_batch(tmp_audio_dir, sort_by="key")
        keys = [r.key for r in results]
        assert keys == sorted(keys)

    def test_sort_by_confidence(self, tmp_audio_dir: Path) -> None:
        results = analyze_batch(tmp_audio_dir, sort_by="confidence")
        confs = [r.confidence for r in results]
        assert confs == sorted(confs, reverse=True)

    def test_nonexistent_path(self) -> None:
        with pytest.raises(FileNotFoundError):
            analyze_batch("/nonexistent/dir")
