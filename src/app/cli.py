"""Entry point for the config_ex CLI application"""

from __future__ import annotations

import click

from .commands import add, status
from .search import search

# removed require_config -> config


@click.group()
def cli() -> None:
    """Entry point to click and config example."""


# @cli.command("init")
# @click.option("--force", is_flag=True, help="Overwrite an existing config file.")
# def init(force: bool) -> None:
#     """Create the config directory and config.ini with default values."""
#     try:
#         path = create_config(force=force)
#     except ConfigError as exc:
#         raise click.ClickException(str(exc)) from exc
#     click.echo(f"Created {path}")


@cli.command("init")
@click.option(
    "--force",
    is_flag=True,
    help="Overwrite an existing config file.",
)
def init(force: bool) -> None:
    """Create the config directory and config.ini with default values."""
    # TODO: Write this stub
    path = "Configuration file full path"
    click.echo(f"Configuration created in {path}")


# Register commands
cli.add_command(status)
cli.add_command(add)
cli.add_command(search)

if __name__ == "__main__":
    cli()
