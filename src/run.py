from capture import Capture
from overlay import Overlay
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer
import sys
import signal 
from region import Region

def signal_handler(signum, frame):
    sys.exit(0)

class Run: 
    def __init__(self, overlay):
        self.capturer = Capture()
        self.overlay = overlay

    def step(self): 
        try: 
          captured_text = self.capturer.capture()
        except Exception as e: 
            captured_text = ""

        if captured_text.strip() == "":
            return None
        
        if captured_text != self.capturer.previous_text:
            translated_text = self.capturer.translate(captured_text)
            self.capturer.previous_text = captured_text
            self.overlay.updateLabel(translated_text)
        return None

# Entry point
# Capture text. If text differs from previous capture, translate and update overlay.
if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)

    # Prompt Caption region selection
    region = Region()

    # Start main application
    app = QApplication(sys.argv)
    runner = Run(None)
    runner.overlay = Overlay("", runner.capturer.monitor)

    # Qt Timer polls captures 
    timer = QTimer()
    timer.timeout.connect(lambda: runner.step())
    timer.start(1000)  # Poll every 1000 ms

    sys.exit(app.exec())