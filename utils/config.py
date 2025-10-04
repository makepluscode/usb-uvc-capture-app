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
]

# Default settings
DEFAULT_RESOLUTION_INDEX = 2  # 1920×1080 (FHD)
FIXED_DEVICE_INDEX = 0  # Always use Device 0 (HDMI capture card)
DEFAULT_FPS = 60
FALLBACK_FPS = 30

# Device detection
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
