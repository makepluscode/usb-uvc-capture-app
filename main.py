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

    # Allow Ctrl+C to work
    import signal as sig_module
    timer = QApplication.instance().startTimer(500)
    def timer_event():
        pass
    app.timerEvent = lambda event: timer_event()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

