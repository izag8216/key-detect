# Basic Usage Examples

## Detect a single file

```bash
key-detect detect song.wav
```

Output:
```
File:   song.wav
Key:    C major
Camelot: 8B
Confidence: 85.23%
```

## Verbose output

```bash
key-detect detect song.wav -v
```

Output:
```
File:   song.wav
Key:    C major
Camelot: 8B
Confidence: 85.23%
Tuning: +0.12 Hz
Duration: 234.5s
Alternatives:
  G major (9B) 72.15%
  A minor (11A) 65.34%
  F major (7B) 55.12%
```

## JSON output

```bash
key-detect detect song.wav --format json
```

## Batch analysis

```bash
key-detect batch ./music/ --recursive --format json > keys.json
```

## Python API

```python
from key_detect.core import analyze_file

result = analyze_file("song.wav")
print(f"Key: {result.key} {result.mode}")
print(f"Camelot: {result.camelot}")
print(f"Confidence: {result.confidence:.1%}")
```
