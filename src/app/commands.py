"""Top-level app commands: add, status."""

from __future__ import annotations

from pathlib import Path

import click


# ----------------------------------------------------------------------------
# COMMAND: add
@click.command("add")
@click.argument(
    "file",
    type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path),
)
def add(file: Path) -> None:
    """Add contents of FILE to the database."""
    click.echo("Command ADD")
    # TODO: need to read/load configuration
    click.echo(f"Adds contents of {file} to database.")


# ----------------------------------------------------------------------------
# COMMAND: status
@click.command("status")
def status() -> None:
    """Show the status of the app and cnfig."""
    click.echo("Command STATUS")
    click.echo("Config file: <full pathname of config file>")
    click.echo("Database URL: <full database url")
