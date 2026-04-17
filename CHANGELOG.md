# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-04-17

### Added

- Krumhansl-Schmuckler key-finding algorithm with chroma CQT extraction
- CLI with `detect`, `batch`, and `keys` commands
- Text, JSON, and Rich table output formats
- Camelot wheel notation mapping (Circle of Fifths)
- Tuning deviation estimation
- Top-3 alternative key suggestions
- Confidence scores (Pearson correlation clamped to [0.0, 1.0])
- Batch processing with recursive directory scanning
- Sorting by file, key, or confidence
- Minimum confidence filtering
- Python API (`analyze_file`, `analyze_batch`)
- 57 tests with synthetic audio fixtures
