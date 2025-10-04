#!/bin/bash
# Build script for macOS app bundle

echo "Building UVCViewer for macOS..."

# Ensure dependencies are installed
uv sync

# Build with PyInstaller
uv run pyinstaller --windowed --name UVCViewer --noconfirm main.py

# Add camera permission to Info.plist
PLIST_PATH="dist/UVCViewer.app/Contents/Info.plist"

if [ -f "$PLIST_PATH" ]; then
    echo "Adding NSCameraUsageDescription to Info.plist..."
    
    # Use PlistBuddy to add camera usage description
    /usr/libexec/PlistBuddy -c "Add :NSCameraUsageDescription string 'This app needs camera access for USB video capture preview.'" "$PLIST_PATH" 2>/dev/null || \
    /usr/libexec/PlistBuddy -c "Set :NSCameraUsageDescription 'This app needs camera access for USB video capture preview.'" "$PLIST_PATH"
    
    echo "Build complete! App bundle: dist/UVCViewer.app"
else
    echo "Warning: Info.plist not found at $PLIST_PATH"
fi

echo ""
echo "To run the app: open dist/UVCViewer.app"

