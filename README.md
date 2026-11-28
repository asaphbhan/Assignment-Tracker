# Assignment-Tracker
Modular Python CLI tool to track assignments, deadlines, and priorities with JSON persistence.

# Assignment Deadline Tracker

**Assignment Deadline Tracker** is a modular Python command-line application built to help students organize academic assignments and stay ahead of submission deadlines. It supports adding, viewing, searching, completing, and deleting assignments, alongside upcoming and overdue deadline tracking with local JSON persistence.

## Key Features
- **Assignment Management:** Add, view (sorted chronologically by deadline), search by subject or title, mark completed, and delete assignments.
- **Deadline Monitoring:** Automatically identifies upcoming and overdue pending tasks with remaining or overdue day calculations.
- **Input Validation & Persistence:** Validates dates (`DD-MM-YYYY`) and priority levels (`Low`, `Medium`, `High`), saving all changes automatically to `data/assignments.json`.

## Tech Stack
- **Language:** Python 3
- **Modules / Storage:** `datetime`, `json`, Command-Line Interface (CLI)
