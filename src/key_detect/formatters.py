"""Output formatters: text, JSON, rich table."""

from __future__ import annotations

import json

from key_detect.analyzer import KeyResult


def format_text(result: KeyResult, verbose: bool = False) -> str:
    """Format a single result as plain text.

    Args:
        result: KeyResult to format.
        verbose: Include alternatives and tuning.

    Returns:
        Formatted text string.
    """
    lines = [
        f"File:   {result.path}",
        f"Key:    {result.key} {result.mode}",
        f"Camelot: {result.camelot}",
        f"Confidence: {result.confidence:.2%}",
    ]
    if verbose:
        lines.append(f"Tuning: {result.tuning:+.2f} Hz")
        lines.append(f"Duration: {result.duration:.1f}s")
        if result.alternatives:
            lines.append("Alternatives:")
            for alt in result.alternatives:
                lines.append(
                    f"  {alt.key} {alt.mode}"
                    f" ({alt.camelot}) {alt.correlation:.2%}"
                )
    return "\n".join(lines)


def format_text_batch(results: list[KeyResult], verbose: bool = False) -> str:
    """Format multiple results as plain text.

    Args:
        results: List of KeyResult objects.
        verbose: Include details per file.

    Returns:
        Formatted text string.
    """
    parts = [format_text(r, verbose) for r in results]
    return "\n\n---\n\n".join(parts)


def format_json(result: KeyResult) -> str:
    """Format a single result as JSON.

    Args:
        result: KeyResult to format.

    Returns:
        JSON string.
    """
    data = _result_to_dict(result)
    return json.dumps(data, indent=2)


def format_json_batch(results: list[KeyResult]) -> str:
    """Format multiple results as JSON array.

    Args:
        results: List of KeyResult objects.

    Returns:
        JSON string.
    """
    data = [_result_to_dict(r) for r in results]
    return json.dumps(data, indent=2)


def format_rich_table(results: list[KeyResult]) -> str:
    """Format results as a Rich table (falls back to text if Rich unavailable).

    Args:
        results: List of KeyResult objects.

    Returns:
        Formatted string.
    """
    try:
        from rich.console import Console
        from rich.table import Table

        console = Console()
        table = Table(title="Key Detection Results")
        table.add_column("File", style="cyan")
        table.add_column("Key", style="green")
        table.add_column("Mode")
        table.add_column("Camelot", style="yellow")
        table.add_column("Confidence", style="magenta")

        for r in results:
            from pathlib import Path

            fname = Path(r.path).name
            table.add_row(
                fname,
                r.key,
                r.mode,
                r.camelot,
                f"{r.confidence:.2%}",
            )

        console.print(table)
        return ""
    except ImportError:
        return format_text_batch(results)


def _result_to_dict(result: KeyResult) -> dict:
    """Convert KeyResult to a JSON-serializable dict."""
    return {
        "path": result.path,
        "key": result.key,
        "mode": result.mode,
        "camelot": result.camelot,
        "confidence": round(result.confidence, 4),
        "tuning": round(result.tuning, 4),
        "duration": round(result.duration, 2),
        "alternatives": [
            {
                "key": a.key,
                "mode": a.mode,
                "camelot": a.camelot,
                "correlation": round(a.correlation, 4),
            }
            for a in result.alternatives
        ],
    }
