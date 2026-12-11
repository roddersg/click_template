# click-template

This set of files illustrates how to use the click module to write
commands and sub-commands.  It also shows how to use options and arguments
and can be used as a template to develop other click-cli-apps.

## Structure

```
├── src
│   └── app
│       ├── __init__.py
│       ├── cli.py
│       ├── commands.py
│       ├── config.py
│       └── search.py
├── pyproject.toml
├── README.md
├── test.txt
└── uv.lock
```

## Files

- cli.py is the main entry point 
- commands.py are the top-level commands
- search.py are the sub-level commands
- config.py (yet to be written)

- pyproject.toml the template that shows the structure, app
- test.txt empty file for testing path and file availability in the options.

- submitted to git/click-template for future use

## Use

1. Copy the structure, and files.
2. Edit the pyproject.toml to suit your project.


2026-12-11