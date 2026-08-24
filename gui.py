import json
import os
import threading
import time
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox

import customtkinter as ctk

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from organizer import (
    organize_file,
    load_config,
    CONFIG_FILE,
    STATS_FILE
)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

SECONDARY_TEXT = ("gray25", "gray75")


class DownloadHandler(FileSystemEventHandler):

    def __init__(self, app):
        self.app = app

    def on_created(self, event):

        if event.is_directory:
            return

        time.sleep(1)

        try:
            file_path = Path(event.src_path)

            config = load_config()
            categories = config["categories"]

            extension = file_path.suffix.lower()
            category = "Other"

            for cat, extensions in categories.items():
                if extension in extensions:
                    category = cat
                    break

            organize_file(
                event.src_path,
                dry_run=self.app.dry_run_var.get()
            )

            self.app.root.after(
                0,
                lambda: self.app.add_activity(
                    file_path.name,
                    category
                )
            )

        except Exception as error:
            self.app.root.after(
                0,
                lambda: self.app.add_error(
                    str(error)
                )
            )


class SmartDownloadsApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Smart Downloads Organizer"
        )

        self.root.geometry(
            "1050x720"
        )

        self.root.minsize(
            950,
            650
        )

        self.observer = None
        self.running = False

        self.config = load_config()

        saved_folder = self.config.get(
            "watch_folder",
            ""
        )

        if saved_folder and Path(saved_folder).exists():
            self.watch_folder = Path(saved_folder)

        else:
            self.watch_folder = (
                Path.home()
                / "Downloads"
            )

            self.config["watch_folder"] = str(
                self.watch_folder
            )

            self.save_config()

        self.dry_run_var = ctk.BooleanVar(
            value=False
        )

        self.build_ui()
        self.update_stats()

    # =====================================================
    # SAVE CONFIG
    # =====================================================

    def save_config(self):

        with open(
            CONFIG_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.config,
                file,
                indent=4
            )

    # =====================================================
    # BUILD UI
    # =====================================================

    def build_ui(self):

        self.root.grid_columnconfigure(
            1,
            weight=1
        )

        self.root.grid_rowconfigure(
            0,
            weight=1
        )

        # =================================================
        # SIDEBAR
        # =================================================

        self.sidebar = ctk.CTkFrame(
            self.root,
            width=230,
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_rowconfigure(
            12,
            weight=1
        )

        logo = ctk.CTkLabel(
            self.sidebar,
            text="Smart Organizer",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        logo.grid(
            row=0,
            column=0,
            padx=20,
            pady=(30, 30)
        )

        self.start_button = ctk.CTkButton(
            self.sidebar,
            text="▶  Start Organizer",
            height=42,
            corner_radius=10,
            command=self.start_organizer
        )

        self.start_button.grid(
            row=1,
            column=0,
            padx=20,
            pady=8,
            sticky="ew"
        )

        self.stop_button = ctk.CTkButton(
            self.sidebar,
            text="■  Stop Organizer",
            height=42,
            corner_radius=10,
            fg_color=("gray85", "gray20"),
            hover_color=("gray75", "gray30"),
            text_color=("gray10", "gray90"),
            command=self.stop_organizer,
            state="disabled"
        )

        self.stop_button.grid(
            row=2,
            column=0,
            padx=20,
            pady=8,
            sticky="ew"
        )

        self.open_folder_button = ctk.CTkButton(
            self.sidebar,
            text="📂  Open Folder",
            height=42,
            corner_radius=10,
            fg_color=("gray85", "gray20"),
            hover_color=("gray75", "gray30"),
            text_color=("gray10", "gray90"),
            command=self.open_folder
        )

        self.open_folder_button.grid(
            row=3,
            column=0,
            padx=20,
            pady=8,
            sticky="ew"
        )

        self.choose_folder_button = ctk.CTkButton(
            self.sidebar,
            text="📁  Choose Folder",
            height=42,
            corner_radius=10,
            fg_color=("gray85", "gray20"),
            hover_color=("gray75", "gray30"),
            text_color=("gray10", "gray90"),
            command=self.choose_folder
        )

        self.choose_folder_button.grid(
            row=4,
            column=0,
            padx=20,
            pady=8,
            sticky="ew"
        )

        self.reset_stats_button = ctk.CTkButton(
            self.sidebar,
            text="↺  Reset Statistics",
            height=42,
            corner_radius=10,
            fg_color=("gray85", "gray20"),
            hover_color=("gray75", "gray30"),
            text_color=("gray10", "gray90"),
            command=self.reset_statistics
        )

        self.reset_stats_button.grid(
            row=5,
            column=0,
            padx=20,
            pady=8,
            sticky="ew"
        )

        self.dry_run_switch = ctk.CTkSwitch(
            self.sidebar,
            text="Dry Run",
            variable=self.dry_run_var
        )

        self.dry_run_switch.grid(
            row=6,
            column=0,
            padx=20,
            pady=(25, 10),
            sticky="w"
        )

        theme_label = ctk.CTkLabel(
            self.sidebar,
            text="Appearance",
            text_color=SECONDARY_TEXT
        )

        theme_label.grid(
            row=13,
            column=0,
            padx=20,
            pady=(10, 5),
            sticky="w"
        )

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=[
                "Dark",
                "Light",
                "System"
            ],
            command=self.change_theme
        )

        self.theme_menu.set("Dark")

        self.theme_menu.grid(
            row=14,
            column=0,
            padx=20,
            pady=(0, 25),
            sticky="ew"
        )

        # =================================================
        # MAIN CONTENT
        # =================================================

        self.main = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=25,
            pady=25
        )

        self.main.grid_columnconfigure(
            0,
            weight=1
        )

        self.main.grid_columnconfigure(
            1,
            weight=1
        )

        self.main.grid_rowconfigure(
            4,
            weight=1
        )

        title = ctk.CTkLabel(
            self.main,
            text="Downloads Dashboard",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        title.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 5)
        )

        self.folder_label = ctk.CTkLabel(
            self.main,
            text=str(
                self.watch_folder
            ),
            text_color=SECONDARY_TEXT
        )

        self.folder_label.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 20)
        )

        # =================================================
        # STATUS CARD
        # =================================================

        self.status_card = ctk.CTkFrame(
            self.main,
            corner_radius=16
        )

        self.status_card.grid(
            row=2,
            column=0,
            padx=(0, 10),
            pady=10,
            sticky="nsew"
        )

        status_title = ctk.CTkLabel(
            self.status_card,
            text="STATUS",
            text_color=SECONDARY_TEXT,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        status_title.pack(
            anchor="w",
            padx=20,
            pady=(18, 5)
        )

        self.status_label = ctk.CTkLabel(
            self.status_card,
            text="● Stopped",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )

        self.status_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 18)
        )

        # =================================================
        # TOTAL CARD
        # =================================================

        self.total_card = ctk.CTkFrame(
            self.main,
            corner_radius=16
        )

        self.total_card.grid(
            row=2,
            column=1,
            padx=(10, 0),
            pady=10,
            sticky="nsew"
        )

        total_title = ctk.CTkLabel(
            self.total_card,
            text="FILES ORGANIZED",
            text_color=SECONDARY_TEXT,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        total_title.pack(
            anchor="w",
            padx=20,
            pady=(18, 5)
        )

        self.total_label = ctk.CTkLabel(
            self.total_card,
            text="0",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        self.total_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 18)
        )

        stats_title = ctk.CTkLabel(
            self.main,
            text="Statistics",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        stats_title.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(20, 10)
        )

        self.stats_frame = ctk.CTkFrame(
            self.main,
            corner_radius=16
        )

        self.stats_frame.grid(
            row=4,
            column=0,
            sticky="nsew",
            padx=(0, 10),
            pady=(0, 10)
        )

        self.activity_frame = ctk.CTkFrame(
            self.main,
            corner_radius=16
        )

        self.activity_frame.grid(
            row=4,
            column=1,
            sticky="nsew",
            padx=(10, 0),
            pady=(0, 10)
        )

        activity_title = ctk.CTkLabel(
            self.activity_frame,
            text="Recent Activity",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        activity_title.pack(
            anchor="w",
            padx=20,
            pady=(18, 10)
        )

        self.activity_text = ctk.CTkTextbox(
            self.activity_frame,
            corner_radius=10
        )

        self.activity_text.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        self.activity_text.configure(
            state="disabled"
        )

    # =====================================================
    # START ORGANIZER
    # =====================================================

    def start_organizer(self):

        if self.running:
            return

        if not self.watch_folder.exists():

            messagebox.showerror(
                "Folder not found",
                "The selected folder does not exist."
            )

            return

        event_handler = DownloadHandler(
            self
        )

        self.observer = Observer()

        self.observer.schedule(
            event_handler,
            str(self.watch_folder),
            recursive=False
        )

        self.observer.start()

        self.running = True

        self.status_label.configure(
            text="● Running"
        )

        self.start_button.configure(
            state="disabled"
        )

        self.stop_button.configure(
            state="normal"
        )

        self.choose_folder_button.configure(
            state="disabled"
        )

        self.add_system_activity(
            "Organizer started"
        )

    # =====================================================
    # STOP ORGANIZER
    # =====================================================

    def stop_organizer(self):

        if not self.running:
            return

        self.observer.stop()

        threading.Thread(
            target=self.observer.join,
            daemon=True
        ).start()

        self.running = False

        self.status_label.configure(
            text="● Stopped"
        )

        self.start_button.configure(
            state="normal"
        )

        self.stop_button.configure(
            state="disabled"
        )

        self.choose_folder_button.configure(
            state="normal"
        )

        self.add_system_activity(
            "Organizer stopped"
        )

    # =====================================================
    # CHOOSE FOLDER
    # =====================================================

    def choose_folder(self):

        folder = filedialog.askdirectory(
            title="Choose a folder to organize"
        )

        if not folder:
            return

        self.watch_folder = Path(
            folder
        )

        self.config[
            "watch_folder"
        ] = str(
            self.watch_folder
        )

        self.save_config()

        self.folder_label.configure(
            text=str(
                self.watch_folder
            )
        )

        self.add_system_activity(
            f"Folder changed to "
            f"{self.watch_folder}"
        )

    # =====================================================
    # OPEN FOLDER
    # =====================================================

    def open_folder(self):

        if self.watch_folder.exists():

            os.startfile(
                self.watch_folder
            )

        else:

            messagebox.showerror(
                "Folder not found",
                "The selected folder does not exist."
            )

    # =====================================================
    # RESET STATISTICS
    # =====================================================

    def reset_statistics(self):

        confirm = messagebox.askyesno(
            "Reset Statistics",
            "Are you sure you want to reset all statistics?"
        )

        if not confirm:
            return

        if STATS_FILE.exists():
            STATS_FILE.unlink()

        self.total_label.configure(
            text="0"
        )

        self.update_stats()

        self.add_system_activity(
            "Statistics reset"
        )

    # =====================================================
    # ACTIVITY
    # =====================================================

    def add_activity(
        self,
        filename,
        category
    ):

        time_string = datetime.now().strftime(
            "%H:%M:%S"
        )

        if self.dry_run_var.get():

            message = (
                f"[{time_string}] DRY RUN\n"
                f"{filename}\n"
                f"→ {category}\n\n"
            )

        else:

            message = (
                f"[{time_string}]\n"
                f"{filename}\n"
                f"→ {category}\n\n"
            )

        self.activity_text.configure(
            state="normal"
        )

        self.activity_text.insert(
            "1.0",
            message
        )

        self.activity_text.configure(
            state="disabled"
        )

        self.update_stats()

    # =====================================================
    # SYSTEM ACTIVITY
    # =====================================================

    def add_system_activity(
        self,
        message
    ):

        time_string = datetime.now().strftime(
            "%H:%M:%S"
        )

        text = (
            f"[{time_string}] "
            f"{message}\n\n"
        )

        self.activity_text.configure(
            state="normal"
        )

        self.activity_text.insert(
            "1.0",
            text
        )

        self.activity_text.configure(
            state="disabled"
        )

    # =====================================================
    # ERRORS
    # =====================================================

    def add_error(
        self,
        error
    ):

        self.add_system_activity(
            f"ERROR: {error}"
        )

    # =====================================================
    # STATISTICS
    # =====================================================

    def update_stats(self):

        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        title = ctk.CTkLabel(
            self.stats_frame,
            text="Categories",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        title.pack(
            anchor="w",
            padx=20,
            pady=(18, 10)
        )

        if not STATS_FILE.exists():

            self.total_label.configure(
                text="0"
            )

            empty = ctk.CTkLabel(
                self.stats_frame,
                text="No files organized yet.",
                text_color=SECONDARY_TEXT
            )

            empty.pack(
                anchor="w",
                padx=20
            )

            return

        try:

            with open(
                STATS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                stats = json.load(
                    file
                )

            total = sum(
                stats.values()
            )

            self.total_label.configure(
                text=str(
                    total
                )
            )

            for category, count in stats.items():

                row = ctk.CTkFrame(
                    self.stats_frame,
                    fg_color="transparent"
                )

                row.pack(
                    fill="x",
                    padx=20,
                    pady=5
                )

                category_label = ctk.CTkLabel(
                    row,
                    text=category
                )

                category_label.pack(
                    side="left"
                )

                count_label = ctk.CTkLabel(
                    row,
                    text=str(
                        count
                    ),
                    font=ctk.CTkFont(
                        weight="bold"
                    )
                )

                count_label.pack(
                    side="right"
                )

        except Exception as error:

            self.add_error(
                str(error)
            )

    # =====================================================
    # THEME
    # =====================================================

    def change_theme(
        self,
        mode
    ):

        ctk.set_appearance_mode(
            mode.lower()
        )

    # =====================================================
    # CLOSE APP
    # =====================================================

    def on_close(self):

        if self.running:

            self.observer.stop()
            self.observer.join()

        self.root.destroy()


def main():

    root = ctk.CTk()

    app = SmartDownloadsApp(
        root
    )

    root.protocol(
        "WM_DELETE_WINDOW",
        app.on_close
    )

    root.mainloop()


if __name__ == "__main__":
    main()