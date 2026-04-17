# Usage Guide

## Installation

```bash
pip install key-detect
```

## Commands

### detect

Detect the key of a single audio file.

```bash
key-detect detect <file> [--format text|json|rich] [--verbose]
```

| Option | Default | Description |
|--------|---------|-------------|
| `--format` | `text` | Output format |
| `--verbose` / `-v` | off | Show alternatives, tuning, duration |

### batch

Analyze multiple audio files.

```bash
key-detect batch <path> [--recursive] [--format text|json|rich] [--min-confidence N] [--sort file|key|confidence]
```

| Option | Default | Description |
|--------|---------|-------------|
| `--recursive` / `-r` | off | Search subdirectories |
| `--format` | `text` | Output format |
| `--min-confidence` | `0.0` | Filter by confidence |
| `--sort` | `file` | Sort order |

### keys

Display the Camelot wheel reference table.

```bash
key-detect keys
```

## Python API

```python
from key_detect.core import analyze_file, analyze_batch

# Single file
result = analyze_file("song.wav")
print(result.key, result.mode, result.camelot, result.confidence)

# Batch
results = analyze_batch("./music/", recursive=True, min_confidence=0.5)
for r in results:
    print(f"{r.path}: {r.key} {r.mode} ({r.camelot}) {r.confidence:.1%}")
```

## Use Cases

### DJ Harmonic Mixing

Use Camelot notation to find compatible tracks:

```bash
key-detect batch ./tracks/ --format json | jq '.[] | select(.camelot == "8B" or .camelot == "9B" or .camelot == "8A")'
```

### Music Production Pipeline

```bash
key-detect detect recording.wav --format json > key_info.json
```

### Sample Library Management

```bash
key-detect batch ./samples/ -r --sort key --format json > library_keys.json
```
