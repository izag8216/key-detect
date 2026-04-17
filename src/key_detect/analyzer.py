"""Krumhansl-Schmuckler key-finding algorithm with chroma feature extraction."""

from __future__ import annotations

from dataclasses import dataclass

import librosa
import numpy as np

from key_detect.utils import camelot_notation

# Krumhansl-Kessler key profiles (correlation weights per pitch class)
# Major: C=6.35, C#=2.23, D=3.48, D#=2.33, E=4.38, F=4.09,
#        F#=2.52, G=5.19, G#=2.39, A=3.66, A#=2.29, B=2.88
MAJOR_PROFILE = np.array(
    [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
)

# Minor: C=6.33, C#=2.68, D=3.52, D#=5.38, E=2.60, F=3.53,
#        F#=2.54, G=4.75, G#=3.98, A=2.69, A#=3.34, B=3.17
MINOR_PROFILE = np.array(
    [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
)

NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


@dataclass(frozen=True)
class KeyMatch:
    """A single key detection candidate."""

    key: str
    mode: str  # "major" or "minor"
    correlation: float
    camelot: str


@dataclass(frozen=True)
class KeyResult:
    """Full key detection result for one audio file."""

    key: str
    mode: str
    confidence: float
    camelot: str
    tuning: float
    alternatives: tuple[KeyMatch, ...]
    duration: float
    path: str


def _pearson_correlation(a: np.ndarray, b: np.ndarray) -> float:
    """Compute Pearson correlation coefficient, clamped to [0.0, 1.0]."""
    n = len(a)
    if n < 2:
        return 0.0
    mean_a = np.mean(a)
    mean_b = np.mean(b)
    num = np.sum((a - mean_a) * (b - mean_b))
    den = np.sqrt(np.sum((a - mean_a) ** 2) * np.sum((b - mean_b) ** 2))
    if den == 0.0:
        return 0.0
    return float(max(0.0, min(1.0, num / den)))


def extract_chroma(
    audio_path: str, sr: int | None = None
) -> tuple[np.ndarray, float, float]:
    """Load audio and extract mean chroma vector.

    Args:
        audio_path: Path to audio file.
        sr: Sample rate. None preserves original.

    Returns:
        Tuple of (chroma_vector_12, duration_seconds, tuning_deviation_hz).
    """
    y, actual_sr = librosa.load(audio_path, sr=sr)
    duration = float(len(y) / actual_sr)

    # Separate harmonic content
    y_harmonic = librosa.effects.harmonic(y, margin=8.0)

    # Extract chroma via CQT
    chroma = librosa.feature.chroma_cqt(y=y_harmonic, sr=actual_sr)
    chroma_mean = np.mean(chroma, axis=1)

    # Estimate tuning deviation
    tuning = float(librosa.estimate_tuning(y=y_harmonic, sr=actual_sr))

    return chroma_mean, duration, tuning


def analyze_key(chroma_mean: np.ndarray) -> list[KeyMatch]:
    """Run Krumhansl-Schmuckler against all 24 key profiles.

    Args:
        chroma_mean: 12-element chroma vector.

    Returns:
        List of 24 KeyMatch objects sorted by correlation descending.
    """
    candidates: list[KeyMatch] = []

    for mode, profile in [("major", MAJOR_PROFILE), ("minor", MINOR_PROFILE)]:
        for rotation in range(12):
            # Rotate profile to test each possible root
            rotated = np.roll(profile, rotation)
            corr = _pearson_correlation(chroma_mean, rotated)

            candidates.append(
                KeyMatch(
                    key=NOTE_NAMES[rotation],
                    mode=mode,
                    correlation=corr,
                    camelot=camelot_notation(rotation, mode),
                )
            )

    candidates.sort(key=lambda m: m.correlation, reverse=True)
    return candidates


def detect_key(audio_path: str) -> KeyResult:
    """Detect the musical key of an audio file.

    Args:
        audio_path: Path to audio file.

    Returns:
        KeyResult with best match, top alternatives, and metadata.
    """
    chroma_mean, duration, tuning = extract_chroma(audio_path)
    candidates = analyze_key(chroma_mean)

    best = candidates[0]
    # Top 3 alternatives (excluding the best)
    alternatives = tuple(candidates[1:4])

    return KeyResult(
        key=best.key,
        mode=best.mode,
        confidence=best.correlation,
        camelot=best.camelot,
        tuning=tuning,
        alternatives=alternatives,
        duration=duration,
        path=audio_path,
    )
