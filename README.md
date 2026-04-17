<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:1a1a2e,100:7B2FBE&height=220&section=header&text=key-detect&fontSize=60&fontAlignY=42&desc=Music%20Key%20Detection%20CLI&descSize=18&descAlignY=62&fontColor=ffffff&descColor=ccccff" />

  [![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
  [![Tests](https://img.shields.io/badge/Tests-57%20passing-2EA043?style=for-the-badge&logo=pytest&logoColor=white)](https://github.com/izag8216/key-detect)
  [![Coverage](https://img.shields.io/badge/Coverage-80%25%2B-brightgreen?style=for-the-badge&logo=codecov&logoColor=white)](https://github.com/izag8216/key-detect)
  [![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](https://github.com/izag8216/key-detect/blob/main/LICENSE)
  [![Ruff](https://img.shields.io/badge/Linter-Ruff-FCC21B?style=for-the-badge&logo=ruff&logoColor=black)](https://docs.astral.sh/ruff/)
  [![Zero%20API](https://img.shields.io/badge/Zero_API_Keys-Required-FF6B6B?style=for-the-badge)](https://github.com/izag8216/key-detect)

  **[English](#features)** | **[日本語](README.ja.md)**

</div>

---

Detect the musical key of any audio file from the command line. Built on the **Krumhansl-Schmuckler** key-finding algorithm with chroma feature extraction via librosa.

Zero API keys required. Works offline. Free forever.

## Features

- **Single file detection** -- `key-detect detect song.wav`
- **Batch processing** -- `key-detect batch ./music/ --recursive`
- **Camelot wheel notation** -- Perfect for DJ harmonic mixing
- **Multiple output formats** -- Text, JSON, Rich table
- **Confidence scores** -- Know how certain the detection is
- **Tuning estimation** -- Detect pitch deviation
- **Top-3 alternatives** -- See the next best guesses

## Installation

```bash
pip install key-detect
```

Or install from source:

```bash
git clone https://github.com/izag8216/key-detect.git
cd key-detect
pip install -e .
```

## Quick Start

```bash
# Detect key of a single file
key-detect detect song.wav

# Verbose output with alternatives
key-detect detect song.wav -v

# JSON output for scripting
key-detect detect song.wav --format json

# Batch analyze a directory
key-detect batch ./samples/

# Recursive batch with JSON output
key-detect batch ./music/ -r --format json

# Filter by confidence
key-detect batch ./music/ --min-confidence 0.7 --sort confidence

# Show Camelot wheel reference
key-detect keys
```

## Output Examples

### Text Output

```
File:   song.wav
Key:    C major
Camelot: 8B
Confidence: 85.23%
```

### JSON Output

```json
{
  "path": "song.wav",
  "key": "C",
  "mode": "major",
  "camelot": "8B",
  "confidence": 0.8523,
  "tuning": 0.12,
  "duration": 234.5,
  "alternatives": [
    {"key": "G", "mode": "major", "camelot": "9B", "correlation": 0.72},
    {"key": "A", "mode": "minor", "camelot": "11A", "correlation": 0.65}
  ]
}
```

### Camelot Wheel Reference

```
key-detect keys
```

Displays the full 12-key Camelot wheel for harmonic mixing.

## How It Works

1. **Load** audio via librosa (preserving original sample rate)
2. **Separate** harmonic content from percussive elements
3. **Extract** chroma features using Constant-Q Transform
4. **Correlate** against 24 Krumhansl-Kessler key profiles (12 major + 12 minor)
5. **Map** best match to Camelot wheel notation
6. **Estimate** tuning deviation from A440

The **Krumhansl-Schmuckler** algorithm compares the distribution of pitch classes in the audio against known tonal profiles for each key. The key with the highest Pearson correlation is the detected key.

## Supported Formats

WAV, MP3, FLAC, OGG, AIFF, AU, M4A, WMA, AAC, OPUS

## Python API

```python
from key_detect.core import analyze_file, analyze_batch

# Single file
result = analyze_file("song.wav")
print(f"{result.key} {result.mode} ({result.camelot}) - {result.confidence:.1%}")

# Batch
results = analyze_batch("./music/", recursive=True, min_confidence=0.5)
for r in results:
    print(f"{r.path}: {r.key} {r.mode}")
```

## Development

```bash
pip install -e ".[dev]"
pytest --cov=key_detect --cov-report=term-missing
ruff check src/ tests/
```

## License

MIT License -- see [LICENSE](LICENSE) for details.

---

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:1a1a2e,100:7B2FBE&height=120&section=footer" />
</div>
