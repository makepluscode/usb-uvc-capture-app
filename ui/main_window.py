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
    VIDEO_LABEL_STYLE, INFO_LABEL_STYLE
)
from utils.paths import generate_unique_filename
from utils.config import (
    CAPTURE_BUTTON_SIZE, TIME_UPDATE_INTERVAL,
    PREVIEW_WIDTH, PREVIEW_HEIGHT,
    DEVICE_SEARCH_RANGE, PREFERRED_WIDTH, PREFERRED_HEIGHT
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

        # Row 1: Info label + Time label
        time_row = QHBoxLayout()
        
        # Info Label (Left)
        self.info_label = QLabel("Ready")
        self.info_label.setStyleSheet(INFO_LABEL_STYLE)
        time_row.addWidget(self.info_label)
        
        time_row.addStretch()
        
        # Time Label (Center)
        self.time_label = QLabel("00:00:00")
        self.time_label.setStyleSheet(TIME_LABEL_STYLE)
        time_row.addWidget(self.time_label)
        
        time_row.addStretch()
        # Add dummy widget to balance the center layout if needed, or just stretch
        # For true centering of time label, we'd need a balanced layout.
        # But simple stretch is fine for now as info label is small.
        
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
        """Auto-start capture by scanning for preferred device."""
        selected_device_index = -1
        selected_cap = None
        fallback_cap = None
        fallback_index = -1
        
        print("\nCreating capture session...")
        print(f"Searching for device supporting {PREFERRED_WIDTH}x{PREFERRED_HEIGHT}...")

        # 1. Iterate through potential device indexes
        for device_index in DEVICE_SEARCH_RANGE:
            temp_cap = cv2.VideoCapture(device_index)
            
            if not temp_cap.isOpened():
                continue
            
            # Try to set preferred resolution (1080p)
            temp_cap.set(cv2.CAP_PROP_FRAME_WIDTH, PREFERRED_WIDTH)
            temp_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, PREFERRED_HEIGHT)
            
            actual_w = int(temp_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            actual_h = int(temp_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            print(f"  - Device {device_index}: {actual_w}x{actual_h}")
            
            # Check if this device matches our preferred resolution
            if actual_w == PREFERRED_WIDTH and actual_h == PREFERRED_HEIGHT:
                selected_device_index = device_index
                selected_cap = temp_cap
                print(f"  -> Found preferred device at index {device_index}!")
                break
            
            # Keep the first working device as fallback
            if fallback_cap is None:
                fallback_cap = temp_cap
                fallback_index = device_index
            else:
                # Close other non-matching devices
                temp_cap.release()

        # 2. Decide which device to use
        if selected_cap is not None:
            self.cap = selected_cap
            final_index = selected_device_index
        elif fallback_cap is not None:
            print(f"  -> Preferred device not found. Using fallback device {fallback_index}.")
            self.cap = fallback_cap
            final_index = fallback_index
        else:
            QMessageBox.critical(self, "Capture Error", "No suitable camera found.")
            return

        # 3. Final configuration check
        actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = self.cap.get(cv2.CAP_PROP_FPS)
        
        # Try to read FourCC
        fourcc_val = self.cap.get(cv2.CAP_PROP_FOURCC)
        fourcc_str = ""
        try:
            fourcc_int = int(fourcc_val)
            fourcc_str = "".join([chr((fourcc_int >> 8 * i) & 0xFF) for i in range(4)])
        except:
            fourcc_str = "?"
            
        print(f"✓ Capture started: Device {final_index} at {actual_width}×{actual_height}, Preview: {fps} FPS, Format: {fourcc_str}")
        
        # Update UI info
        self.info_label.setText(f"{actual_width} x {actual_height} {int(fps)}Hz")
    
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
            
    def keyPressEvent(self, event):
        """Handle key press events."""
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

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

