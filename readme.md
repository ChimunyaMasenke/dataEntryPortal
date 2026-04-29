# Student AID Data Entry Portal

A desktop data entry application built with Python and [Flet](https://flet.dev/). This tool provides a UI for controllers to accurately capture student demographic details and securely persist them into a local CSV file with strict validation and unique constraints.

## Architecture & File Structure

The project is structured to keep UI, validation, and database operations decoupled:

*   **`main.py`**: The application entry point. Initializes the Flet app and routes it to the main UI.
*   **`dataEntery.py`**: Contains the Flet UI components (text fields, dropdowns, buttons) and the event handlers (e.g., `submitClicked`) that orchestrate validation and data saving.
*   **`validate.py`**: A utility module utilizing Regular Expressions to validate formatting for specific Zambian standards and system rules (NRC format, 10-digit phone numbers, 8-digit student IDs).
*   **`csv_db.py`**: Handles all file-system write operations. Creates `studentsData.csv` (if it doesn't exist), verifies uniqueness against `studID` and `studNRC`, and appends new records. It is smart enough to handle paths correctly whether run as a script or a frozen executable.
*   **`csv_reader.py`**: A dedicated, separate module used strictly for reading data out of `studentsData.csv`. Returns the data as a list of dictionaries to populate the UI's data table.
*   **`compile.sh`**: A shell script that utilizes `flet pack` (which wraps PyInstaller) to bundle the application into a standalone `.app` (or `.exe` on Windows) executable.
*   **`linker.py`**: (Deprecated/Placeholder) Originally intended for linking validation rules before refactoring.

## Development Setup

### Prerequisites
*   Python 3.8+
*   `flet` library (`pip install flet`)

### Running Locally
To run the app in development mode, simply execute:
```bash
python main.py
```

### Building for Production
To package the app into a standalone executable, run the compile script:
```bash
./compile.sh
```
*Note: This will output the executable into the `dist/` directory. Build artifacts in `build/`, `dist/`, and the generated `*.spec` file are ignored by version control.*

## Data Persistence
Data is stored locally in `studentsData.csv`. The `csv_db.py` module uses `sys.frozen` to dynamically calculate the correct directory path so that when packaged, the CSV file is generated alongside the application bundle rather than inside the read-only internals.
