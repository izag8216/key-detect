"""Tests for key_detect.analyzer."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from key_detect.analyzer import (
    KeyResult,
    _pearson_correlation,
    analyze_key,
    detect_key,
)


class TestPearsonCorrelation:
    def test_perfect_positive(self) -> None:
        a = np.array([1.0, 2.0, 3.0])
        b = np.array([2.0, 4.0, 6.0])
        assert _pearson_correlation(a, b) == pytest.approx(1.0)

    def test_perfect_negative_clamped(self) -> None:
        a = np.array([1.0, 2.0, 3.0])
        b = np.array([6.0, 4.0, 2.0])
        assert _pearson_correlation(a, b) == 0.0  # clamped

    def test_identical(self) -> None:
        a = np.array([1.0, 2.0, 3.0])
        assert _pearson_correlation(a, a) == pytest.approx(1.0)

    def test_constant_returns_zero(self) -> None:
        a = np.array([5.0, 5.0, 5.0])
        b = np.array([1.0, 2.0, 3.0])
        assert _pearson_correlation(a, b) == 0.0

    def test_single_element(self) -> None:
        assert _pearson_correlation(np.array([1.0]), np.array([2.0])) == 0.0


class TestAnalyzeKey:
    def test_c_major_chroma(self) -> None:
        # Emphasize C, E, G (indices 0, 4, 7)
        chroma = np.zeros(12)
        chroma[0] = 6.0  # C
        chroma[4] = 4.5  # E
        chroma[7] = 5.0  # G
        results = analyze_key(chroma)
        assert results[0].key == "C"
        assert results[0].mode == "major"

    def test_a_minor_chroma(self) -> None:
        # Emphasize A, C, E (indices 9, 0, 4)
        chroma = np.zeros(12)
        chroma[9] = 6.5  # A
        chroma[0] = 4.0  # C
        chroma[4] = 3.5  # E
        results = analyze_key(chroma)
        assert results[0].key == "A"
        assert results[0].mode == "minor"

    def test_returns_24_candidates(self) -> None:
        chroma = np.random.rand(12)
        results = analyze_key(chroma)
        assert len(results) == 24

    def test_sorted_by_correlation(self) -> None:
        chroma = np.random.rand(12)
        results = analyze_key(chroma)
        corrs = [r.correlation for r in results]
        assert corrs == sorted(corrs, reverse=True)

    def test_camelot_populated(self) -> None:
        chroma = np.random.rand(12)
        results = analyze_key(chroma)
        for r in results:
            assert r.camelot
            assert r.camelot[-1] in ("A", "B")


class TestDetectKey:
    def test_c_major_file(self, c_major_wav: Path) -> None:
        result = detect_key(str(c_major_wav))
        assert isinstance(result, KeyResult)
        assert result.key in ("C", "C#")  # C major chord should be C or nearby
        assert result.mode in ("major", "minor")
        assert 0.0 <= result.confidence <= 1.0
        assert result.duration > 0
        assert len(result.alternatives) == 3

    def test_a_minor_file(self, a_minor_wav: Path) -> None:
        result = detect_key(str(a_minor_wav))
        assert isinstance(result, KeyResult)
        assert result.mode in ("major", "minor")
        assert result.duration > 0

    def test_silence_file(self, silence_wav: Path) -> None:
        result = detect_key(str(silence_wav))
        # Silence should still return a result (low confidence)
        assert isinstance(result, KeyResult)
        assert result.confidence >= 0.0
