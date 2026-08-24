import json
import logging
import shutil
import sys
from pathlib import Path


# =========================================================
# PATHS
# =========================================================

def get_base_path():
    """
    Returns the folder where the app is running.

    - When running normally with Python:
      the folder of organizer.py

    - When running as a PyInstaller .exe:
      the folder containing the .exe
    """

    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent

    return Path(__file__).parent


BASE_PATH = get_base_path()

CONFIG_FILE = BASE_PATH / "config.json"
STATS_FILE = BASE_PATH / "stats.json"
LOG_FILE = BASE_PATH / "activity.log"


# =========================================================
# LOGGING
# =========================================================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================================================
# CONFIG
# =========================================================

def load_config():

    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"config.json was not found in: {BASE_PATH}"
        )

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# =========================================================
# CATEGORY DETECTION
# =========================================================

def get_category(
    file_path: Path,
    categories: dict
):

    extension = file_path.suffix.lower()

    for category, extensions in categories.items():

        if extension in extensions:
            return category

    return "Other"


# =========================================================
# DUPLICATE FILE HANDLING
# =========================================================

def get_unique_destination(
    destination: Path
):

    if not destination.exists():
        return destination

    counter = 1

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent

    while True:

        new_destination = (
            parent
            / f"{stem}_{counter}{suffix}"
        )

        if not new_destination.exists():
            return new_destination

        counter += 1


# =========================================================
# STATISTICS
# =========================================================

def update_stats(
    category
):

    if STATS_FILE.exists():

        try:

            with open(
                STATS_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                stats = json.load(file)

        except Exception:

            stats = {}

    else:

        stats = {}

    stats[category] = (
        stats.get(category, 0) + 1
    )

    with open(
        STATS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            stats,
            file,
            indent=4
        )


# =========================================================
# ORGANIZE FILE
# =========================================================

def organize_file(
    file_path,
    dry_run=False
):

    file_path = Path(file_path)

    if not file_path.exists():
        return

    if file_path.is_dir():
        return

    config = load_config()

    watch_folder = Path(
        config["watch_folder"]
    )

    categories = config[
        "categories"
    ]

    category = get_category(
        file_path,
        categories
    )

    destination_folder = (
        watch_folder
        / category
    )

    destination = (
        destination_folder
        / file_path.name
    )

    # =====================================================
    # DRY RUN
    # =====================================================

    if dry_run:

        print(
            f"[DRY RUN] "
            f"{file_path.name} "
            f"-> "
            f"{category}/{file_path.name}"
        )

        return

    # =====================================================
    # CREATE DESTINATION FOLDER
    # =====================================================

    destination_folder.mkdir(
        exist_ok=True
    )

    # =====================================================
    # PREVENT OVERWRITING
    # =====================================================

    destination = (
        get_unique_destination(
            destination
        )
    )

    # =====================================================
    # MOVE FILE
    # =====================================================

    shutil.move(
        str(file_path),
        str(destination)
    )

    # =====================================================
    # LOG ACTION
    # =====================================================

    logging.info(
        f"Moved "
        f"{file_path.name} "
        f"-> "
        f"{category}/"
        f"{destination.name}"
    )

    # =====================================================
    # UPDATE STATISTICS
    # =====================================================

    update_stats(
        category
    )

    print(
        f"Moved: "
        f"{file_path.name} "
        f"-> "
        f"{category}/"
        f"{destination.name}"
    )