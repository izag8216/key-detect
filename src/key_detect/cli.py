"""Click CLI for key-detect."""

from __future__ import annotations

import click

from key_detect import __version__
from key_detect.core import analyze_batch, analyze_file
from key_detect.formatters import (
    format_json,
    format_json_batch,
    format_rich_table,
    format_text,
    format_text_batch,
)


@click.group()
@click.version_option(version=__version__, prog_name="key-detect")
def main() -> None:
    """Music key detection using Krumhansl-Schmuckler algorithm."""


@main.command()
@click.argument("file", type=click.Path(exists=True))
@click.option(
    "--format",
    "fmt",
    type=click.Choice(["text", "json", "rich"]),
    default="text",
    help="Output format.",
)
@click.option("--verbose", "-v", is_flag=True, help="Show alternatives and tuning.")
def detect(file: str, fmt: str, verbose: bool) -> None:
    """Detect the musical key of an audio file."""
    result = analyze_file(file)

    if fmt == "json":
        click.echo(format_json(result))
    elif fmt == "rich":
        format_rich_table([result])
    else:
        click.echo(format_text(result, verbose=verbose))


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--recursive", "-r", is_flag=True, help="Search subdirectories.")
@click.option(
    "--format",
    "fmt",
    type=click.Choice(["text", "json", "rich"]),
    default="text",
    help="Output format.",
)
@click.option(
    "--min-confidence",
    type=float,
    default=0.0,
    help="Minimum confidence threshold (0.0-1.0).",
)
@click.option(
    "--sort",
    "sort_by",
    type=click.Choice(["file", "key", "confidence"]),
    default="file",
    help="Sort results.",
)
def batch(
    path: str,
    recursive: bool,
    fmt: str,
    min_confidence: float,
    sort_by: str,
) -> None:
    """Batch detect keys for multiple audio files."""
    results = analyze_batch(
        path,
        recursive=recursive,
        min_confidence=min_confidence,
        sort_by=sort_by,
    )

    if not results:
        click.echo("No audio files found matching criteria.", err=True)
        raise SystemExit(1)

    if fmt == "json":
        click.echo(format_json_batch(results))
    elif fmt == "rich":
        format_rich_table(results)
    else:
        click.echo(format_text_batch(results))


@main.command()
def keys() -> None:
    """Display the Camelot wheel reference table."""
    click.echo("Camelot Wheel Reference")
    click.echo("=" * 50)
    click.echo()
    click.echo(f"{'Major (B)':<20} {'Minor (A)':<20}")
    click.echo("-" * 40)

    camelot_data = [
        ("8B  C major", "8A  A minor"),
        ("9B  G major", "9A  E minor"),
        ("10B D major", "10A B minor"),
        ("11B A major", "11A F# minor"),
        ("12B E major", "12A C# minor"),
        ("1B  B major", "1A  G# minor"),
        ("2B  F# major", "2A  D# minor"),
        ("3B  C# major", "3A  A# minor"),
        ("4B  G# major", "4A  F minor"),
        ("5B  D# major", "5A  C minor"),
        ("6B  A# major", "6A  G minor"),
        ("7B  F major", "7A  D minor"),
    ]
    for major, minor in camelot_data:
        click.echo(f"{major:<20} {minor:<20}")

    click.echo()
    click.echo("Compatible keys: same number, or +/- 1.")


if __name__ == "__main__":
    main()
