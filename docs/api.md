# API Reference

## `key_detect.core`

### `analyze_file(path)`

Analyze the musical key of a single audio file.

**Parameters:**
- `path` (str | Path) -- Path to audio file

**Returns:** `KeyResult`

**Raises:**
- `FileNotFoundError` -- If file does not exist
- `ValueError` -- If file format is unsupported

### `analyze_batch(path, recursive=False, min_confidence=0.0, sort_by="file")`

Analyze musical keys for multiple audio files.

**Parameters:**
- `path` (str | Path) -- File or directory path
- `recursive` (bool) -- Search subdirectories
- `min_confidence` (float) -- Minimum confidence threshold (0.0-1.0)
- `sort_by` (str) -- Sort mode: "file", "key", or "confidence"

**Returns:** `list[KeyResult]`

## `key_detect.analyzer`

### `KeyResult`

Frozen dataclass with fields:
- `key` (str) -- Detected key name (e.g., "C", "G#")
- `mode` (str) -- "major" or "minor"
- `confidence` (float) -- Detection confidence [0.0, 1.0]
- `camelot` (str) -- Camelot wheel notation (e.g., "8B")
- `tuning` (float) -- Tuning deviation in Hz
- `alternatives` (tuple[KeyMatch, ...]) -- Top 3 alternative matches
- `duration` (float) -- Audio duration in seconds
- `path` (str) -- Analyzed file path

### `KeyMatch`

Frozen dataclass with fields:
- `key` (str) -- Key name
- `mode` (str) -- "major" or "minor"
- `correlation` (float) -- Correlation score
- `camelot` (str) -- Camelot notation
