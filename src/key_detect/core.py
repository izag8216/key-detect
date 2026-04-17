"""Public API for key-detect: analyze_file, analyze_batch, KeyResult."""

from __future__ import annotations

from pathlib import Path

from key_detect.analyzer import KeyResult, detect_key
from key_detect.utils import resolve_audio_paths, validate_audio_file


def analyze_file(path: str | Path) -> KeyResult:
    """Analyze the musical key of a single audio file.

    Args:
        path: Path to audio file.

    Returns:
        KeyResult with detection details.

    Raises:
        FileNotFoundError: If file does not exist.
        ValueError: If file format is unsupported.
    """
    validated = validate_audio_file(path)
    return detect_key(str(validated))


def analyze_batch(
    path: str | Path,
    recursive: bool = False,
    min_confidence: float = 0.0,
    sort_by: str = "file",
) -> list[KeyResult]:
    """Analyze musical keys for multiple audio files.

    Args:
        path: File or directory path.
        recursive: Search subdirectories.
        min_confidence: Minimum confidence threshold (0.0-1.0).
        sort_by: Sort mode - "file", "key", or "confidence".

    Returns:
        List of KeyResult objects.

    Raises:
        FileNotFoundError: If path does not exist.
        ValueError: If no audio files found.
    """
    paths = resolve_audio_paths(path, recursive=recursive)
    results: list[KeyResult] = []

    for p in paths:
        result = detect_key(str(p))
        if result.confidence >= min_confidence:
            results.append(result)

    if sort_by == "key":
        results.sort(key=lambda r: r.key)
    elif sort_by == "confidence":
        results.sort(key=lambda r: r.confidence, reverse=True)
    # "file" -> already sorted by resolve_audio_paths

    return results
