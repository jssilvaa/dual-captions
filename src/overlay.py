import sys 
from PyQt6 import QtWidgets 
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt

class Overlay(QWidget): 
    def __init__(self, translated_text, monitor): 
        super().__init__() 
        self.setGeometry(
            monitor["left"], 
            monitor["top"] + monitor["height"],
            monitor["width"], 
            100 # fixed overlay height
        ) 
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint) 
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground) 
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground) 

        layout = QtWidgets.QVBoxLayout() 
        self.setLayout(layout) 
        translated_label = QtWidgets.QLabel(translated_text) 
        translated_label.setStyleSheet("""
            QLabel { 
                color : white; 
                font-size: 24pt;
                font-weight: bold; 
                background-color: rgba(0, 0, 0, 180); 
                padding: 10px; 
                border-radius: 5px; 
            }
        """)
        layout.addWidget(translated_label)
        self.show()

    def updateLabel(self, new_text): 
        for i in range(self.layout().count()): 
            widget = self.layout().itemAt(i).widget() 
            if isinstance(widget, QtWidgets.QLabel): 
                widget.setText(new_text) 
                widget.adjustSize() 
                break