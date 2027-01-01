# Focus Quest

A lightweight command-line focus timer that turns focused work sessions into quests.

## Features

- Named focus sessions with a configurable duration.
- Live countdown in the terminal.
- Completion sound on Windows.
- Tracking of completed and abandoned sessions.
- Local JSON session history displayed in a readable table.

Experience points, leveling, and achievements are planned but are not implemented in the current version.

## Getting started

Requires Python 3.9 or later and Windows, because the current timer uses the Windows `winsound` module.

Install the display dependency from the repository root:

```bash
python -m pip install -r requirements.txt
```

## Usage

Start a 25-minute session:

```bash
python src/focusquest.py start
```

Start a named session with a custom duration (in minutes):

```bash
python src/focusquest.py start --duration 30 --name "Thesis writing"
```

View the first ten saved sessions, or set a different limit:

```bash
python src/focusquest.py history
python src/focusquest.py history --limit 20
```

Press Ctrl+C during a timer to abandon it. Sessions are stored in `data/sessions.json` relative to the working directory.

For available options, run:

```bash
python src/focusquest.py --help
```

## Project structure

- `src/focusquest.py` — command-line arguments and timer logic.
- `src/display.py` — terminal output and formatting.
- `src/sessions.py` — local session storage.

## License

Licensed under the [MIT License](LICENSE.txt).