"""Tests for key_detect.formatters."""

from __future__ import annotations

import json

from key_detect.analyzer import KeyMatch, KeyResult
from key_detect.formatters import (
    format_json,
    format_json_batch,
    format_text,
    format_text_batch,
)


def _sample_result() -> KeyResult:
    return KeyResult(
        key="C",
        mode="major",
        confidence=0.85,
        camelot="8B",
        tuning=0.12,
        duration=180.5,
        path="/test/audio.wav",
        alternatives=(
            KeyMatch(key="G", mode="major", correlation=0.72, camelot="9B"),
            KeyMatch(key="A", mode="minor", correlation=0.65, camelot="11A"),
            KeyMatch(key="F", mode="major", correlation=0.55, camelot="7B"),
        ),
    )


class TestFormatText:
    def test_basic(self) -> None:
        result = _sample_result()
        output = format_text(result)
        assert "C major" in output
        assert "8B" in output
        assert "85.00%" in output

    def test_verbose(self) -> None:
        result = _sample_result()
        output = format_text(result, verbose=True)
        assert "Alternatives:" in output
        assert "G major" in output
        assert "Tuning:" in output
        assert "180.5s" in output

    def test_non_verbose_no_alternatives(self) -> None:
        result = _sample_result()
        output = format_text(result, verbose=False)
        assert "Alternatives:" not in output


class TestFormatTextBatch:
    def test_multiple(self) -> None:
        results = [_sample_result(), _sample_result()]
        output = format_text_batch(results)
        assert output.count("C major") == 2
        assert "---" in output


class TestFormatJson:
    def test_single(self) -> None:
        result = _sample_result()
        output = format_json(result)
        data = json.loads(output)
        assert data["key"] == "C"
        assert data["mode"] == "major"
        assert data["confidence"] == 0.85
        assert len(data["alternatives"]) == 3

    def test_batch(self) -> None:
        results = [_sample_result(), _sample_result()]
        output = format_json_batch(results)
        data = json.loads(output)
        assert isinstance(data, list)
        assert len(data) == 2
