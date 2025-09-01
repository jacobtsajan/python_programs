from PyQt5.QtWidgets import QWidget, QGridLayout, QPushButton
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QPainter

class Keyboard(QWidget):
    def __init__(self, ripple_effect=None):
        super().__init__()
        self.ripple_effect = ripple_effect
        self.layout_data = [
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]
        self.buttons = {}
        layout = QGridLayout()
        for row, row_keys in enumerate(self.layout_data):
            for col, key in enumerate(row_keys):
                btn = QPushButton(key)
                layout.addWidget(btn, row, col)
                self.buttons[key] = btn
        self.setLayout(layout)

        # Timer for ripple animation
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_ripples)
        self.timer.start(16)  # ~60 FPS

    def highlight_key(self, key):
        key = key.upper()
        if key in self.buttons:
            btn = self.buttons[key]
            btn.setStyleSheet("background-color: rgb(0,255,0);")
            # Get button position for ripple
            pos = btn.mapTo(self, btn.rect().center())
            if self.ripple_effect:
                self.ripple_effect.create_ripple((pos.x(), pos.y()))
            self.update()

    def update_ripples(self):
        if self.ripple_effect:
            self.ripple_effect.update_ripples()
            self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if self.ripple_effect:
            painter = QPainter(self)
            self.ripple_effect.draw_ripples(painter)