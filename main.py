#!/usr/bin/env python3
"""
USB UVC Viewer - Main entry point
"""
import sys
import signal
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow


def main():
    """Main application entry point."""
    app = QApplication(sys.argv)
    app.setApplicationName("UVCViewer")
    app.setOrganizationName("UVCViewer")

    window = MainWindow()

    # Handle Ctrl+C gracefully
    def signal_handler(sig, frame):
        print("\n✓ Shutting down gracefully...")
        window.close()
        app.quit()

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    # Handle Ctrl+Z (SIGTSTP) as graceful exit too
    signal.signal(signal.SIGTSTP, signal_handler)

    # Allow Ctrl+C to work
    timer = QApplication.instance().startTimer(500)
    def timer_event():
        pass
    app.timerEvent = lambda event: timer_event()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

