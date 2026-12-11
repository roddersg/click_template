"""Search command with sub-commands: actor, code, rls."""

from __future__ import annotations

from pathlib import Path

import click


def search_options(fn):
    fn = click.option(
        "--sort",
        type=click.Choice(["rls", "post", "code"], case_sensitive=False),
        default=None,
        help="Sort results by the given field.",
    )(fn)
    fn = click.option(
        "--html",
        "html_path",
        type=click.Path(dir_okay=False, writable=True, path_type=Path),
        default=None,
        help="Write output to an HTML file at PATH.",
    )(fn)
    fn = click.option(
        "--verbose",
        is_flag=True,
        default=False,
        help="Output in verbose mode.",
    )(fn)
    fn = click.option(
        "--limit",
        type=click.IntRange(min=1),
        default=None,
        help="Limit results.",
    )(fn)
    fn = click.option(
        "--status",
        type=click.Choice([0, 1, 66, 99]),
        default=0,
        show_default=True,
        help="Filter by status code.",
    )(fn)
    return fn


@click.group("search")
def search() -> None:
    """Search the database by different criteria."""


@search.command("actor")
@click.argument("query")
@search_options
def search_actor(
    query: str,
    status: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search for entries by ACTOR using QUERY"""
    click.echo("Command: search actor <query> <options>")
    click.echo(f"actor search {query!r} against <database.url>")


@search.command("code")
@click.argument("query")
@search_options
def search_code(
    query: str,
    status: int,
    limit: int | None,
    html_path: Path | None,
    verbose: bool,
    sort: str | None,
) -> None:
    """Search for entries by CODE using QUERY"""
    click.echo("Command: search actor <query> <options>")
    click.echo(
        f"actor search {query!r} against <database.url>",
    )  # ...identical stubs for search_code and search_rls...
