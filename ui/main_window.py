import cv2
from datetime import datetime
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QImage
from ui.styles import (
    TIME_LABEL_STYLE, CAPTURE_BUTTON_STYLE,
    VIDEO_LABEL_STYLE
)
from utils.paths import generate_unique_filename
from utils.config import (
    RESOLUTIONS, DEFAULT_RESOLUTION_INDEX,
    CAPTURE_BUTTON_SIZE, TIME_UPDATE_INTERVAL, FIXED_DEVICE_INDEX,
    PREVIEW_WIDTH, PREVIEW_HEIGHT
)


class MainWindow(QMainWindow):
    """Main application window with video preview and controls."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("USB UVC Viewer")

        # Capture components
        self.cap = None
        self.latest_frame = None

        self._init_ui()
        self._init_timer()

        # Auto-start capture
        QTimer.singleShot(100, self._auto_start_capture)
    
    def _init_ui(self):
        """Initialize the user interface with 3-row layout."""
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)

        # Main vertical layout (3 rows)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        central.setLayout(main_layout)

        # Row 1: Time label (centered)
        time_row = QHBoxLayout()
        time_row.addStretch()
        self.time_label = QLabel("00:00:00")
        self.time_label.setStyleSheet(TIME_LABEL_STYLE)
        time_row.addWidget(self.time_label)
        time_row.addStretch()
        main_layout.addLayout(time_row)

        # Row 2: Video preview (fixed size 1280x720)
        self.video_label = QLabel()
        self.video_label.setFixedSize(PREVIEW_WIDTH, PREVIEW_HEIGHT)
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setStyleSheet(VIDEO_LABEL_STYLE)
        self.video_label.setScaledContents(False)

        # Center the video label
        video_row = QHBoxLayout()
        video_row.addStretch()
        video_row.addWidget(self.video_label)
        video_row.addStretch()
        main_layout.addLayout(video_row)

        # Row 3: Capture button (centered)
        button_row = QHBoxLayout()
        button_row.addStretch()
        self.capture_btn = QPushButton()
        self.capture_btn.setFixedSize(CAPTURE_BUTTON_SIZE, CAPTURE_BUTTON_SIZE)
        self.capture_btn.setStyleSheet(CAPTURE_BUTTON_STYLE)
        self.capture_btn.clicked.connect(self._capture_image)
        button_row.addWidget(self.capture_btn)
        button_row.addStretch()
        main_layout.addLayout(button_row)

        # Adjust window size to fit content
        self.adjustSize()
        self.setFixedSize(self.sizeHint())
    
    def _init_timer(self):
        """Initialize timers for time display and frame capture."""
        # Time update timer
        self.time_timer = QTimer()
        self.time_timer.timeout.connect(self._update_time)
        self.time_timer.start(TIME_UPDATE_INTERVAL)

        # Frame capture timer (10Hz = 100ms)
        self.capture_timer = QTimer()
        self.capture_timer.timeout.connect(self._update_frame)
        self.capture_timer.start(100)  # 10Hz

    def _update_time(self):
        """Update the time label with current time."""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.setText(current_time)

    def _update_frame(self):
        """Capture and display a frame from the camera."""
        if self.cap is None or not self.cap.isOpened():
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        # Store latest frame for snapshot
        self.latest_frame = frame.copy()

        # Convert BGR to RGB for display
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_frame.shape
        bytes_per_line = ch * w

        # Create QImage
        qimg = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format_RGB888).copy()

        # Scale to fit the label
        scaled_pixmap = QPixmap.fromImage(qimg).scaled(
            self.video_label.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.video_label.setPixmap(scaled_pixmap)
    
    def _auto_start_capture(self):
        """Auto-start capture from fixed device (Device 0 - HDMI capture card)."""
        # Always use Device 0 and default resolution
        resolution = RESOLUTIONS[DEFAULT_RESOLUTION_INDEX]
        width, height = resolution.width, resolution.height

        # Open capture device
        self.cap = cv2.VideoCapture(FIXED_DEVICE_INDEX)

        if not self.cap.isOpened():
            QMessageBox.critical(self, "Capture Error", f"Failed to open device {FIXED_DEVICE_INDEX}")
            return

        # Set resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        print(f"✓ Capture started: Device {FIXED_DEVICE_INDEX} at {actual_width}×{actual_height}, Preview: 10Hz")
    
    def _capture_image(self):
        """Capture and save the current frame."""
        if self.latest_frame is None:
            QMessageBox.warning(self, "Capture Failed", "No frame available.")
            return

        try:
            # Generate unique filename
            output_path = generate_unique_filename()

            # Save the frame (BGR format)
            cv2.imwrite(str(output_path), self.latest_frame)

            # Show success message
            print(f"✓ Image saved: {output_path}")

        except Exception as e:
            print(f"✗ Save failed: {e}")
            QMessageBox.critical(self, "Save Failed", f"Failed to save image: {str(e)}")

    def closeEvent(self, event):
        """Handle window close event."""
        # Stop timers
        if hasattr(self, 'time_timer'):
            self.time_timer.stop()
        if hasattr(self, 'capture_timer'):
            self.capture_timer.stop()

        # Release camera
        if self.cap is not None:
            self.cap.release()
            print("✓ Camera released")

        event.accept()

