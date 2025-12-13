"""UI stylesheet definitions."""

# Time label style
TIME_LABEL_STYLE = """
    QLabel {
        color: white;
        background-color: rgba(0, 0, 0, 120);
        padding: 8px 16px;
        border-radius: 4px;
        font-size: 16px;
        font-weight: bold;
    }
"""

# Settings button style
SETTINGS_BUTTON_STYLE = """
    QPushButton {
        background-color: rgba(0, 0, 0, 120);
        color: white;
        border: 2px solid white;
        border-radius: 25px;
        font-size: 24px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: rgba(40, 40, 40, 180);
    }
    QPushButton:pressed {
        background-color: rgba(60, 60, 60, 200);
    }
"""

# Capture button style (32px circle)
CAPTURE_BUTTON_STYLE = """
    QPushButton {
        background-color: #e53935;
        border: 2px solid white;
        border-radius: 16px;
    }
    QPushButton:hover {
        background-color: #d32f2f;
    }
    QPushButton:pressed {
        background-color: #c62828;
    }
"""

# Video container style
VIDEO_CONTAINER_STYLE = "background-color: black;"

# Video label style
VIDEO_LABEL_STYLE = "background-color: black;"

# Info label style (Top Left)
INFO_LABEL_STYLE = """
    QLabel {
        color: #aaaaaa;
        background-color: transparent;
        padding: 8px 0px;
        font-size: 14px;
        font-weight: normal;
    }
"""
