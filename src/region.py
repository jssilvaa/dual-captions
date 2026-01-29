from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import QMouseEvent, QPainter, QColor
from json import dump as json_dump

class Region(QWidget):
    def __init__(self):
        self.app = QApplication([])
        super().__init__()
        self.monitor_number = 1 # Default monitor number, need to refactor this later to auto detect
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setWindowOpacity(0.3)
        self.showMaximized()
        self.begin = None
        self.end = None
        self.app.exec()

    def mousePressEvent(self, a0: QMouseEvent) -> None:
        self.begin = a0.pos()
    
    def mouseMoveEvent(self, a0: QMouseEvent) -> None:
        self.end = a0.pos()
        self.update()

    def mouseReleaseEvent(self, a0: QMouseEvent) -> None:
        if self.begin and self.end:
            rect = QRect(self.begin, self.end).normalized()
            with open('config.json', 'w') as f:
                json_dump({"monitors": {str(self.monitor_number): {"top": rect.top(), "left": rect.left(), "width": rect.width(), "height": rect.height()}}}, f, indent=4)
            self.close()

    def paintEvent(self, event):
        if self.begin and self.end:
            painter = QPainter(self)
            painter.setPen(QColor(255, 0, 0))
            painter.setBrush(QColor(255, 0, 0, 100))
            rect = QRect(self.begin, self.end).normalized()
            painter.drawRect(rect)