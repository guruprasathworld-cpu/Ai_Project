# Expense Tracker (Python)

A small command-line project for recording daily expenses and viewing spending summaries.

## Features

- Add an expense with an amount, category, and optional note.
- View all saved expenses.
- Calculate total spending.
- View spending grouped by category.
- Store records locally in a JSON file.

## Requirements

- Python 3.8 or newer
- No external packages

## Run the project

Open a terminal in this folder and run:

```bash
python app.py add 120 Food "Lunch"
python app.py add 50 Travel "Bus ticket"
python app.py list
python app.py summary
```

On Windows, use `py` instead of `python` if required.

## Data storage

The application creates `expenses.json` in this folder when the first expense is added. The file is local to your computer and is excluded from Git tracking.

## Concepts practised

- Python functions
- Lists and dictionaries
- Reading and writing JSON
- Command-line arguments with argparse
- Date handling
- Basic error handling

## Learning challenge

Add a command to delete an expense, then add a date filter to show expenses from a selected day.
