from pathlib import Path
from datetime import datetime
from PySide6.QtCore import QSettings
from utils.config import (
    APP_NAME, APP_ORG, IMAGE_FILE_EXTENSION,
    TIMESTAMP_FORMAT, TIMESTAMP_MICROSECOND_TRIM
)


def get_output_dir() -> Path:
    """Get the output directory from settings or default to ~/Pictures/UVCViewer."""
    settings = QSettings(APP_ORG, APP_NAME)
    saved_path = settings.value("save_folder", "")

    if saved_path and Path(saved_path).exists():
        return Path(saved_path)

    # Default to Pictures/UVCViewer
    default_path = Path.home() / "Pictures" / APP_NAME
    return default_path


def set_output_dir(path: Path):
    """Save the output directory to settings."""
    settings = QSettings(APP_ORG, APP_NAME)
    settings.setValue("save_folder", str(path))


def generate_unique_filename() -> Path:
    """Generate a unique timestamped filename for captured images."""
    base_dir = get_output_dir()
    base_dir.mkdir(parents=True, exist_ok=True)

    # Generate base filename with timestamp
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)[:TIMESTAMP_MICROSECOND_TRIM]
    filename = f"{timestamp}{IMAGE_FILE_EXTENSION}"
    path = base_dir / filename

    # Ensure uniqueness
    if path.exists():
        stem = path.stem
        for i in range(1, 1000):
            candidate = base_dir / f"{stem}-{i}{IMAGE_FILE_EXTENSION}"
            if not candidate.exists():
                return candidate

    return path

