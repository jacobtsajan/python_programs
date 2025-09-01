from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QWidget, QVBoxLayout
from keyboard import Keyboard
from ripple_effect import RippleEffect
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RGB QWERTY Keyboard")
        self.setGeometry(100, 100, 800, 600)

        self.ripple_effect = RippleEffect()
        self.keyboard = Keyboard(self.ripple_effect)

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        layout = QVBoxLayout()

        self.text_field = QLineEdit()
        self.text_field.setPlaceholderText("Type here...")
        self.text_field.textChanged.connect(self.on_text_changed)

        layout.addWidget(self.text_field)
        layout.addWidget(self.keyboard)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def on_text_changed(self, text):
        if text:
            last_char = text[-1]
            self.keyboard.highlight_key(last_char)
            # No need to call self.ripple_effect.trigger_ripple(last_char)
            # Ripple is triggered inside highlight_key

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())