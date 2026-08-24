# 📂 Smart Downloads Organizer

Smart Downloads Organizer is a simple Windows application that automatically keeps your folders organized.

It watches a folder — such as your **Downloads** folder — and automatically moves new files into the correct category.

For example:

```text
photo.png      → Images/
homework.pdf   → Documents/
video.mp4      → Videos/
project.zip    → Archives/
setup.exe      → Applications/
```

No more manually sorting a messy Downloads folder.

---

## 🖥️ Preview

![Smart Downloads Organizer Dashboard](screenshots/dashboard.png)

---

# ✨ Features

Smart Downloads Organizer includes:

- 📂 Automatic file organization
- 👀 Real-time folder monitoring
- 🖥️ Modern graphical interface
- 🌙 Dark Mode
- ☀️ Light Mode
- 🪟 System theme
- 📁 Choose any folder to monitor
- 💾 Remembers your selected folder
- 📊 File organization statistics
- 🕒 Recent activity overview
- 🧪 Dry Run mode
- 📝 Activity logging
- 🔁 Duplicate filename protection
- ♻️ Reset statistics
- ⚙️ Customizable file categories
- 🪟 Windows executable support

---

# 🚀 Quick Start

There are two ways to use Smart Downloads Organizer.

### Option 1 — Windows application

This is the easiest method and is recommended if you just want to use the program.

You do **not** need to know Python or programming.

### Option 2 — Run from Python

This method is useful for developers or people who want to modify the source code.

Both methods are explained below.

---

# 🪟 Option 1 — Windows EXE

## Step 1 — Download the application

Go to the **Releases** section of this GitHub repository.

Download:

```text
SmartDownloadsOrganizer.exe
```

You will also need:

```text
config.json
```

Keep both files inside the **same folder**.

For example:

```text
SmartDownloadsOrganizer/
│
├── SmartDownloadsOrganizer.exe
└── config.json
```

> Important: `config.json` must stay next to the `.exe`.

---

## Step 2 — Start the application

Double-click:

```text
SmartDownloadsOrganizer.exe
```

The dashboard should open.

You do not need to open PowerShell or run Python.

---

## Step 3 — Choose a folder

By default, Smart Downloads Organizer attempts to use your Windows **Downloads** folder.

You can select another folder by clicking:

```text
📁 Choose Folder
```

Select the folder you want the application to monitor.

For example:

```text
Downloads
Desktop
Documents
Pictures
```

Your selection is saved automatically.

The application will remember it the next time you open it.

---

## Step 4 — Start the organizer

Click:

```text
▶ Start Organizer
```

The status will change from:

```text
● Stopped
```

to:

```text
● Running
```

The application is now watching the selected folder.

---

## Step 5 — That's it!

You can now download or copy files into the monitored folder.

For example, if you add:

```text
holiday.jpg
```

the application can automatically create:

```text
Images/
```

and move the file to:

```text
Images/holiday.jpg
```

Your folder therefore becomes organized automatically.

---

# 📁 Example

Imagine your Downloads folder initially looks like this:

```text
Downloads/
│
├── holiday.jpg
├── invoice.pdf
├── assignment.docx
├── movie.mp4
├── program.exe
└── project.zip
```

After Smart Downloads Organizer processes the files, it can become:

```text
Downloads/
│
├── Images/
│   └── holiday.jpg
│
├── Documents/
│   ├── invoice.pdf
│   └── assignment.docx
│
├── Videos/
│   └── movie.mp4
│
├── Applications/
│   └── program.exe
│
└── Archives/
    └── project.zip
```

---

# 🧪 What is Dry Run?

The application includes a **Dry Run** mode.

This is useful if you want to test the organizer without actually moving your files.

Enable:

```text
Dry Run
```

Then start the organizer.

If you add:

```text
photo.png
```

the activity panel might show:

```text
DRY RUN
photo.png
→ Images
```

But `photo.png` will **not actually be moved**.

This lets you safely test your configuration before allowing the organizer to modify your folders.

---

# 📊 Statistics

The dashboard keeps track of how many files have been organized.

For example:

```text
FILES ORGANIZED

25
```

And the Categories section may show:

```text
Images          10
Documents        8
Videos           3
Archives         3
Other            1
```

These statistics are stored locally on your computer.

---

# ♻️ Reset Statistics

Want to start the counter again from zero?

Click:

```text
↺ Reset Statistics
```

The application will ask you to confirm before deleting the statistics.

This does **not** delete your organized files.

It only resets the counters.

---

# 📂 Open Folder

Click:

```text
📂 Open Folder
```

to immediately open the folder currently being monitored in Windows File Explorer.

---

# 🌙 Dark and Light Mode

Smart Downloads Organizer supports three appearance modes:

```text
Dark
Light
System
```

Use the **Appearance** menu at the bottom-left of the application.

### Dark

Uses the application's dark interface.

### Light

Uses the light interface.

### System

Attempts to follow your operating system appearance.

---

# 🔁 What happens if two files have the same name?

Smart Downloads Organizer is designed to avoid overwriting existing files.

Suppose this file already exists:

```text
Images/photo.png
```

If another file named:

```text
photo.png
```

needs to be moved into Images, the organizer will create:

```text
photo_1.png
```

If that also exists:

```text
photo_2.png
```

and so on.

This helps prevent accidentally replacing an existing file.

---

# ⚙️ Configuration

Smart Downloads Organizer uses:

```text
config.json
```

to store its configuration.

The file contains the folder being monitored and the file categories.

A simplified example looks like this:

```json
{
    "watch_folder": "",
    "categories": {
        "Images": [
            ".png",
            ".jpg",
            ".jpeg",
            ".gif"
        ],
        "Documents": [
            ".pdf",
            ".docx",
            ".txt"
        ],
        "Videos": [
            ".mp4",
            ".mkv"
        ],
        "Archives": [
            ".zip",
            ".rar",
            ".7z"
        ]
    }
}
```

You normally do **not** need to edit this file manually.

The **Choose Folder** button automatically updates the monitored folder.

Advanced users can modify the categories and extensions.

---

# ➕ Adding your own file types

Suppose you want `.webp` images to go into the Images folder.

Find:

```json
"Images": [
    ".png",
    ".jpg",
    ".jpeg",
    ".gif"
]
```

and change it to:

```json
"Images": [
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp"
]
```

Save `config.json`.

`.webp` files can now be recognized as images.

---

# ❓ What happens to unknown file types?

If a file extension does not belong to one of your configured categories, the application places it in:

```text
Other/
```

This means uncommon files do not simply disappear.

---

# 📝 Activity Log

The application records successful file movements in:

```text
activity.log
```

Example:

```text
2026-08-24 18:30:12 - INFO - Moved photo.png -> Images/photo.png
```

This can be useful if you want to see what the organizer previously did.

---

# 💾 Statistics File

Statistics are stored in:

```text
stats.json
```

Example:

```json
{
    "Images": 12,
    "Documents": 7,
    "Archives": 3
}
```

You normally do not need to edit this file manually.

Both `activity.log` and `stats.json` are generated automatically.

---

# 👨‍💻 Option 2 — Run From Source

If you are a developer or want to inspect/modify the Python code, you can run Smart Downloads Organizer directly from the source.

---

## Requirements

You need:

- Windows
- Python 3
- pip
- Git (recommended)

Check whether Python is installed:

```bash
python --version
```

You can also check pip:

```bash
pip --version
```

---

## Step 1 — Clone the repository

Open PowerShell or a terminal and run:

```bash
git clone https://github.com/Adambck/smart-downloads-organizer.git
```

Then enter the project:

```bash
cd smart-downloads-organizer
```

If you do not use Git, you can also download the repository as a ZIP from GitHub and extract it.

---

## Step 2 — Install dependencies

Run:

```bash
pip install -r requirements.txt
```

This installs the Python libraries required by the application.

The main dependencies are:

```text
customtkinter
watchdog
```

---

## Step 3 — Start the GUI

Run:

```bash
python gui.py
```

The Smart Downloads Organizer dashboard should open.

You can now select a folder and click:

```text
Start Organizer
```

---

# 🛠️ Running Without the GUI

The project also contains the underlying organizer logic separately from the graphical interface.

Depending on the project version, the command-line watcher can be started with:

```bash
python main.py
```

A safe test can be performed with:

```bash
python main.py --dry-run
```

Dry Run shows what the organizer would do without moving files.

---

# 📦 Building the EXE Yourself

Developers can build their own Windows executable using PyInstaller.

First install PyInstaller:

```bash
pip install pyinstaller
```

Then run:

```bash
pyinstaller --noconfirm --onefile --windowed --name "SmartDownloadsOrganizer" --collect-all customtkinter gui.py
```

PyInstaller will create:

```text
build/
dist/
SmartDownloadsOrganizer.spec
```

Your executable will be located at:

```text
dist/SmartDownloadsOrganizer.exe
```

Copy `config.json` into the `dist` folder.

Your final folder should look like:

```text
dist/
│
├── SmartDownloadsOrganizer.exe
└── config.json
```

You can now launch the compiled application.

---

# 🗂️ Project Structure

```text
smart-downloads-organizer/
│
├── gui.py
│   └── Graphical user interface
│
├── organizer.py
│   └── File organization logic
│
├── main.py
│   └── Command-line folder watcher
│
├── config.json
│   └── Categories and application configuration
│
├── requirements.txt
│   └── Python dependencies
│
├── README.md
│   └── Project documentation
│
├── .gitignore
│   └── Files that should not be uploaded to Git
│
└── screenshots/
    └── dashboard.png
```

---

# 🧠 How the Application Works

The basic flow is:

```text
New file detected
        │
        ▼
Read file extension
        │
        ▼
Check config.json
        │
        ▼
Determine category
        │
        ▼
Create category folder
        │
        ▼
Check for duplicate filename
        │
        ▼
Move file
        │
        ▼
Write activity log
        │
        ▼
Update statistics
        │
        ▼
Update dashboard
```

Folder monitoring is handled using **Watchdog**.

The modern interface is built using **CustomTkinter**.

The application itself is written in **Python**.

---

# 🛡️ Privacy

Smart Downloads Organizer works locally on your computer.

The organizer itself does not require an account to sort local files and does not need your files to be uploaded to a cloud service for its core functionality.

It works directly with the folder you select.

---

# ⚠️ Important

Although the organizer includes duplicate filename protection and a Dry Run mode, it is always a good idea to test the application on non-important files first.

Use **Dry Run** if you want to check your configuration before allowing files to be moved.

---

# 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Modern desktop GUI |
| Watchdog | Real-time filesystem monitoring |
| Tkinter | Dialogs and native GUI functionality |
| JSON | Configuration and statistics |
| PyInstaller | Building the Windows executable |

---

# 🗺️ Future Ideas

Possible future improvements:

- 🔔 Windows notifications
- ↩️ Undo last move
- 🖥️ System tray mode
- 🚀 Start automatically with Windows
- ⚙️ Category editor inside the GUI
- ➕ Create custom rules from the GUI
- 📜 Full organization history
- 🔍 Search activity history
- 📊 More advanced statistics
- 🎨 More themes
- 📦 Windows installer
- ⏸️ Temporarily pause individual categories
- 🧠 Smarter file classification

---

# 🐛 Found a Problem?

If something does not work, you can open an **Issue** on this GitHub repository.

When reporting a problem, it helps to include:

- Your Windows version
- What you were trying to do
- What you expected to happen
- What actually happened
- The error message, if there is one

Please do **not** include private files or sensitive personal information in an issue.

---

# 🤝 Contributions

Contributions and suggestions are welcome.

If you want to improve the project, you can:

1. Fork the repository.
2. Create your changes.
3. Test them.
4. Open a Pull Request.

---

# 📄 License

This project is currently intended for educational and personal use.

---

# 👤 Author

Developed by **Adambck**.

Built as a Python project to learn and demonstrate:

- desktop application development
- filesystem automation
- real-time event monitoring
- GUI development
- configuration management
- Windows application packaging