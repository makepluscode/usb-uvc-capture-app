"""Application configuration and constants."""
from typing import NamedTuple


class Resolution(NamedTuple):
    """Video resolution configuration."""
    name: str
    width: int
    height: int


# Application constants
APP_NAME = "UVCViewer"
APP_ORG = "UVCViewer"

# Available video resolutions
RESOLUTIONS = [
    Resolution("640×480", 640, 480),
    Resolution("1280×720", 1280, 720),
    Resolution("1920×1080 (FHD)", 1920, 1080),
    Resolution("2560×1440 (QHD)", 2560, 1440),
    Resolution("3840×2160 (4K)", 3840, 2160),
]

# Default settings
DEFAULT_RESOLUTION_INDEX = 2  # 1920×1080 (FHD)
# Device detection
DEVICE_SEARCH_RANGE = range(4)  # Probe devices 0, 1, 2, 3
PREFERRED_WIDTH = 1920
PREFERRED_HEIGHT = 1080
MAX_DEVICE_PROBE_INDEX = 6  # Probe devices 0..5

# UI constants
CAPTURE_BUTTON_SIZE = 32  # 32px circle button
TIME_UPDATE_INTERVAL = 1000  # milliseconds

# Video preview size
PREVIEW_WIDTH = 1280
PREVIEW_HEIGHT = 720

# File format
IMAGE_FILE_EXTENSION = ".png"
TIMESTAMP_FORMAT = "UVC_%Y%m%d_%H%M%S_%f"
TIMESTAMP_MICROSECOND_TRIM = -3  # Remove last 3 digits from microseconds
