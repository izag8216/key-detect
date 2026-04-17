"""Pytest configuration and shared fixtures."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

SAMPLERATE = 22050
DURATION = 2.0


def _make_sine(freq: float, sr: int = SAMPLERATE, dur: float = DURATION) -> np.ndarray:
    """Generate a sine wave."""
    t = np.linspace(0, dur, int(sr * dur), endpoint=False)
    return np.sin(2 * np.pi * freq * t)


def _make_chord(
    freqs: list[float], sr: int = SAMPLERATE, dur: float = DURATION
) -> np.ndarray:
    """Generate a chord as sum of sines."""
    return sum(_make_sine(f, sr, dur) for f in freqs)


@pytest.fixture
def tmp_audio_dir(tmp_path: Path) -> Path:
    """Create a temporary directory with synthetic audio files."""
    import soundfile as sf

    sr = SAMPLERATE

    # C major chord: C4(261.63), E4(329.63), G4(392.00)
    c_major = _make_chord([261.63, 329.63, 392.00], sr)
    sf.write(str(tmp_path / "c_major.wav"), c_major, sr)

    # A minor chord: A3(220.00), C4(261.63), E4(329.63)
    a_minor = _make_chord([220.00, 261.63, 329.63], sr)
    sf.write(str(tmp_path / "a_minor.wav"), a_minor, sr)

    # Silence
    silence = np.zeros(int(sr * DURATION))
    sf.write(str(tmp_path / "silence.wav"), silence, sr)

    # G major chord: G3(196.00), B3(246.94), D4(293.66)
    g_major = _make_chord([196.00, 246.94, 293.66], sr)
    sf.write(str(tmp_path / "g_major.wav"), g_major, sr)

    return tmp_path


@pytest.fixture
def c_major_wav(tmp_audio_dir: Path) -> Path:
    return tmp_audio_dir / "c_major.wav"


@pytest.fixture
def a_minor_wav(tmp_audio_dir: Path) -> Path:
    return tmp_audio_dir / "a_minor.wav"


@pytest.fixture
def silence_wav(tmp_audio_dir: Path) -> Path:
    return tmp_audio_dir / "silence.wav"
