# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

USB UVC Viewer is a macOS desktop application for real-time USB UVC video capture with image capture functionality. Built using PySide6 (Qt for Python) and OpenCV for video processing.

## Development Setup

### Prerequisites
- Python 3.11+
- uv package manager (https://astral.sh/uv)
- macOS with camera permissions

### Environment Setup
```bash
uv sync  # Install dependencies and create virtual environment
```

## Common Commands

### Running the Application
```bash
uv run python main.py
```

### Building for macOS
```bash
./build_macos.sh  # Creates dist/UVCViewer.app with camera permissions
```

Or manually:
```bash
uv run pyinstaller --windowed --name UVCViewer main.py
```

## Git Commit Guidelines

### Commit Message Format
```
<type>: <subject>

<body (optional)>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `refactor`: Code refactoring (no functional changes)
- `style`: Code style changes (formatting, missing semicolons, etc.)
- `docs`: Documentation changes
- `chore`: Build process or auxiliary tool changes
- `perf`: Performance improvements

### Examples
```
feat: add 10Hz preview update rate

refactor: simplify architecture with QTimer-based capture

fix: resolve app freezing issue on startup

docs: update README with new usage instructions
```

### Guidelines
- Use imperative mood in subject line ("add" not "added")
- Keep subject line under 50 characters
- Separate subject from body with a blank line
- Wrap body at 72 characters
- Focus on why the change was made, not what was changed

## Architecture

### Application Structure

**Simplified Two-Package Architecture:**
- `ui/` - Qt-based user interface components
- `utils/` - Shared utilities (file paths, configuration)

### Key Components

**Main Application Flow:**
1. `main.py` - Entry point, initializes Qt application with signal handlers for graceful shutdown (Ctrl+C)
2. `ui/main_window.py` - Main window with QTimer-based video capture and 3-row layout
3. `ui/styles.py` - CSS stylesheets for UI components
4. `utils/config.py` - Centralized configuration constants
5. `utils/paths.py` - File path generation utilities

**Simple QTimer-Based Architecture:**
- Main thread: UI rendering, event handling, and video capture (via QTimer polling)
- No separate capture thread - simplified from previous QThread/QWorker approach
- QTimer triggers frame capture every 100ms (10Hz preview rate)

**Fixed Configuration:**
- Always uses Device 0 (HDMI capture card)
- Default resolution: 1280×720
- No settings dialog - simplified UX

### Video Capture Pipeline

1. `MainWindow._auto_start_capture()` opens cv2.VideoCapture(0) on startup
2. QTimer calls `_update_frame()` every 100ms (10Hz)
3. Reads frame in BGR format and stores as `latest_frame`
4. Converts BGR→RGB for display
5. Scales to fit 1280×720 preview window with aspect ratio preserved

### Image Capture

- Capture button saves the latest frame stored in `self.latest_frame`
- `utils/paths.py` generates timestamped unique filenames (UVC_YYYYMMDD_HHMMSS_fff.png)
- Default save location: ~/Pictures/UVCViewer
- Uses cv2.imwrite() to save raw BGR frame as PNG

### UI Layout

**3-Row Vertical Layout:**
1. **Row 1**: Time display (HH:MM:SS) - centered, updates every 1000ms
2. **Row 2**: Video preview - fixed 1280×720, centered, with black background
3. **Row 3**: Capture button - 32px red circle, centered

## Important Implementation Details

### macOS Permissions
The build script (`build_macos.sh`) adds NSCameraUsageDescription to Info.plist for camera access. This is required for macOS 10.14+.

### Graceful Shutdown
- Signal handlers (SIGINT, SIGTERM) for Ctrl+C termination
- Properly stops timers and releases camera on exit
- No hanging or freezing issues

### Fixed Device Configuration
- Always uses Device 0 (configured in `utils/config.py`)
- HDMI capture card expected on Device 0
- Preview window fixed at 1280×720
- Capture button fixed at 32px diameter
