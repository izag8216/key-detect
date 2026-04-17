"""Utility functions for key-detect."""

from __future__ import annotations

from pathlib import Path

AUDIO_EXTENSIONS = frozenset({
    ".wav", ".mp3", ".flac", ".ogg", ".aiff", ".au",
    ".m4a", ".wma", ".aac", ".opus",
})

NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")

# Camelot wheel: Circle of Fifths ordering.
# Pitch class -> Camelot number: C=8, G=9, D=10, A=11, E=12, B=1,
#                                   F#=2, C#=3, G#=4, D#=5, A#=6, F=7
# Major -> B suffix, Minor -> A suffix
CAMELOT_MAJOR = {
    0: "8B",   # C
    7: "9B",   # G
    2: "10B",  # D
    9: "11B",  # A
    4: "12B",  # E
    11: "1B",  # B
    6: "2B",   # F#
    1: "3B",   # C#
    8: "4B",   # G#
    3: "5B",   # D#
    10: "6B",  # A#
    5: "7B",   # F
}
CAMELOT_MINOR = {
    0: "8A",   # C
    7: "9A",   # G
    2: "10A",  # D
    9: "11A",  # A
    4: "12A",  # E
    11: "1A",  # B
    6: "2A",   # F#
    1: "3A",   # C#
    8: "4A",   # G#
    3: "5A",   # D#
    10: "6A",  # A#
    5: "7A",   # F
}


def validate_audio_file(path: str | Path) -> Path:
    """Validate that a path points to a readable audio file.

    Args:
        path: File path to validate.

    Returns:
        Resolved Path object.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file extension is not a supported audio format.
    """
    p = Path(path).resolve()
    if not p.exists():
        raise FileNotFoundError(f"File not found: {p}")
    if not p.is_file():
        raise ValueError(f"Not a file: {p}")
    if p.suffix.lower() not in AUDIO_EXTENSIONS:
        raise ValueError(
            f"Unsupported format: {p.suffix}. "
            f"Supported: {', '.join(sorted(AUDIO_EXTENSIONS))}"
        )
    return p


def resolve_audio_paths(
    path: str | Path,
    recursive: bool = False,
) -> list[Path]:
    """Resolve a path to a list of audio files.

    Args:
        path: File or directory path.
        recursive: If True, search subdirectories.

    Returns:
        Sorted list of audio file paths.

    Raises:
        FileNotFoundError: If the path does not exist.
        ValueError: If no audio files found.
    """
    p = Path(path).resolve()
    if not p.exists():
        raise FileNotFoundError(f"Path not found: {p}")

    if p.is_file():
        validate_audio_file(p)
        return [p]

    # Directory: glob for audio files
    pattern = "**/*" if recursive else "*"
    found = sorted(
        q
        for q in p.glob(pattern)
        if q.is_file() and q.suffix.lower() in AUDIO_EXTENSIONS
    )
    if not found:
        raise ValueError(f"No audio files found in: {p}")
    return found


def format_duration(seconds: float) -> str:
    """Format seconds to MM:SS string.

    Args:
        seconds: Duration in seconds.

    Returns:
        Formatted duration string.
    """
    minutes = int(seconds) // 60
    secs = int(seconds) % 60
    return f"{minutes}:{secs:02d}"


def note_name(index: int) -> str:
    """Convert pitch class index (0-11) to note name.

    Args:
        index: Pitch class index (C=0, C#=1, ..., B=11).

    Returns:
        Note name string.
    """
    return NOTE_NAMES[index % 12]


def camelot_notation(key_index: int, mode: str) -> str:
    """Convert key index and mode to Camelot wheel notation.

    Args:
        key_index: Pitch class index (0-11).
        mode: Either 'major' or 'minor'.

    Returns:
        Camelot notation string (e.g., '8B' for C major).
    """
    if mode == "major":
        return CAMELOT_MAJOR[key_index % 12]
    return CAMELOT_MINOR[key_index % 12]
