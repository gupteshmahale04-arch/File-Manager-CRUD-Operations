# 🗂️ File Manager — CRUD Operations

> A Python project demonstrating **Create, Read, Update, and Delete** (CRUD) operations on files. Available as both a command-line app and a Streamlit web UI.

---

## 📁 Project Structure

```
file-manager/
├── Main.py        # Command-line CRUD interface
├── UI.py          # Streamlit web UI interface
├── fm_files/      # Auto-created folder where managed files are stored
└── README.md
```

---

## ✨ Features

### CLI Version (`Main.py`)
- Lists all files and folders in the current directory before each operation
- **Create** — Write a new file with custom content
- **Read** — View the full contents of any existing file
- **Update** — Overwrite a file's content or append new content to it
- **Delete** — Permanently remove a file from the filesystem
- Duplicate file detection on create
- Error handling with try/except throughout

### Web UI Version (`UI.py`)
- **Create** — Name and write a new file with a live text editor
- **Read** — View file contents in a syntax-styled viewer with file size, line count, and last modified date; supports file download
- **Update** — Choose between Overwrite mode (edit full content) or Append mode (add to the end)
- **Delete** — Preview file before deletion; requires confirmation checkbox to prevent accidents
- Sidebar showing all files with size and timestamps
- Dashboard metrics: total file count, total storage used, and currently active file
- Files are stored in a dedicated `fm_files/` workspace folder

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- `streamlit` (web UI only)

Install dependencies:

```bash
pip install streamlit
```

### Run the CLI version

```bash
python Main.py
```

Follow the on-screen menu to choose an operation (1–4) or press `0` to exit.

### Run the Web UI

```bash
streamlit run UI.py
```

Then open your browser at `http://localhost:8501`.

---

## 🖥️ CLI Menu Options

| Option | Operation | Description |
|--------|-----------|-------------|
| `1` | Create | Create a new file with content |
| `2` | Read | View the contents of a file |
| `3` | Update | Overwrite or append to a file |
| `4` | Delete | Permanently delete a file |
| `0` | Exit | Quit the program |

---

## 📝 Notes

- The CLI version operates on files in the **current working directory**.
- The Web UI version stores all files inside a `fm_files/` folder created automatically at startup.
- Deleted files are permanently removed — there is no recycle bin or undo.

---

## 🛠️ Built With

- **Python** — Core logic and file I/O (`pathlib`, `os`)
- **Streamlit** — Web UI framework
- **pathlib** — Cross-platform file path handling

---

*File Manager · CRUD Project · Built with Python & Streamlit*