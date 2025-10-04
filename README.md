# USB UVC Viewer

A minimal USB UVC video viewer with image capture functionality for macOS.

## Features

- Real-time 10Hz video preview from HDMI capture card (Device 0)
- Clean 3-row UI layout: time display / video preview / capture button
- Image capture with timestamped filenames
- Fixed 1280×720 preview window
- Auto-start capture on launch

## Requirements

- Python 3.11+
- macOS (with camera permissions)
- USB UVC capture device

## Installation

1. Install uv (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone and setup the project:
   ```bash
   git clone <repository-url>
   cd USBVideoCapture
   uv sync
   ```

## Usage

1. Connect your USB UVC capture device (HDMI capture card) to Device 0
2. Run the application:
   ```bash
   uv run python main.py
   ```
3. The app will auto-start with 10Hz preview
4. Click the red circle button to capture and save images
5. Press Ctrl+C to quit gracefully

Images are saved to `~/Pictures/UVCViewer/` with timestamped filenames.

## Building

To create a standalone macOS app:

```bash
uv run pyinstaller --windowed --name UVCViewer main.py
```

The app will be created in `dist/UVCViewer.app`.

## Permissions

On first run, macOS will request camera permissions. The app needs this to access UVC devices.

