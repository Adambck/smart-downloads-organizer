import argparse
import time
from pathlib import Path

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from organizer import organize_file, load_config


class DownloadHandler(FileSystemEventHandler):

    def __init__(self, dry_run=False):
        self.dry_run = dry_run

    def on_created(self, event):
        if event.is_directory:
            return

        time.sleep(1)

        try:
            organize_file(
                event.src_path,
                dry_run=self.dry_run
            )

        except Exception as error:
            print(f"Error: {error}")


def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize your Downloads folder."
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would happen without moving files."
    )

    args = parser.parse_args()

    config = load_config()
    watch_folder = Path(config["watch_folder"])

    if not watch_folder.exists():
        raise FileNotFoundError(
            f"Folder does not exist: {watch_folder}"
        )

    event_handler = DownloadHandler(
        dry_run=args.dry_run
    )

    observer = Observer()

    observer.schedule(
        event_handler,
        str(watch_folder),
        recursive=False
    )

    observer.start()

    print("Smart Downloads Organizer is running.")
    print(f"Watching: {watch_folder}")

    if args.dry_run:
        print("DRY RUN MODE ENABLED")

    print("Press CTRL+C to stop.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()


if __name__ == "__main__":
    main()