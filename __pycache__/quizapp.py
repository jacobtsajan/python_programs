import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QRadioButton,
    QLineEdit, QMessageBox, QButtonGroup, QComboBox, QTextEdit, QSpinBox, QHBoxLayout, QSizePolicy
)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QPalette, QColor, QIcon

class QsysScoringSystem:
    def __init__(self, score_per_question=10, negative_mark=0):
        self.score = 0
        self.score_per_question = score_per_question
        self.negative_mark = negative_mark

    def update_score(self, correct):
        self.score += self.score_per_question if correct else -self.negative_mark

    def get_score(self):
        return max(0, self.score)

    def reset(self):
        self.score = 0

class QuizApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Qsys Quiz App")
        self.setGeometry(100, 100, 900, 700)
        self.setWindowIcon(QIcon())  # You can set a custom icon here

        # Set background color and font globally
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor("#f0f4f8"))
        self.setPalette(palette)
        self.setFont(QFont("Segoe UI", 14))

        self.default_questions = [
            {"question": "What is the capital of France?",
             "options": ["Paris", "Rome", "Berlin", "Madrid"], "answer": "Paris"},
            {"question": "What is 2 + 2?",
             "options": ["3", "4", "5", "6"], "answer": "4"}
        ]

        self.questions = []
        self.current_index = 0
        self.score_system = QsysScoringSystem()

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.time_limit = 15
        self.remaining_time = self.time_limit
        self.timer_label = QLabel()

        self.init_menu()

    def init_menu(self):
        self.layout = QVBoxLayout()
        self.layout.setSpacing(30)
        self.layout.setContentsMargins(60, 60, 60, 60)

        title = QLabel("📚 Qsys Quiz Platform")
        title.setStyleSheet("font-size: 36px; font-weight: bold; color: #2d3a4b;")
        title.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(title)

        btn_default = QPushButton("▶ Start Default Quiz")
        btn_default.setStyleSheet(self.button_style())
        btn_default.setMinimumHeight(60)
        btn_default.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_default.clicked.connect(self.start_default_quiz)

        btn_custom = QPushButton("🛠 Create Custom Quiz")
        btn_custom.setStyleSheet(self.button_style())
        btn_custom.setMinimumHeight(60)
        btn_custom.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_custom.clicked.connect(self.open_custom_creator)

        btn_admin = QPushButton("🔧 Admin Panel")
        btn_admin.setStyleSheet(self.button_style())
        btn_admin.setMinimumHeight(60)
        btn_admin.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_admin.clicked.connect(self.open_admin_panel)

        self.layout.addWidget(btn_default)
        self.layout.addWidget(btn_custom)
        self.layout.addWidget(btn_admin)

        self.setLayout(self.layout)

    def button_style(self):
        return """
            QPushButton {
                background-color: #4f8cff;
                color: white;
                border-radius: 12px;
                border: 2px solid #3a6ea5;
            }
            QPushButton:hover {
                background-color: #357ae8;
            }
        """

    def start_default_quiz(self):
        self.questions = self.default_questions.copy()
        self.start_quiz()

    def start_quiz(self):
        self.current_index = 0
        self.score_system.reset()
        self.show_quiz_ui()

    def show_quiz_ui(self):
        self.clear_layout()

        self.timer_label.setStyleSheet("font-size: 22px; color: #e67e22; font-weight: bold;")
        self.timer_label.setAlignment(Qt.AlignRight)
        self.layout.addWidget(self.timer_label)

        self.question_label = QLabel()
        self.question_label.setWordWrap(True)
        self.question_label.setStyleSheet("font-size: 28px; font-weight: bold; color: #2d3a4b; margin-bottom: 20px;")
        self.layout.addWidget(self.question_label)

        self.option_buttons = []
        self.button_group = QButtonGroup()
        options_layout = QVBoxLayout()
        options_layout.setSpacing(20)
        for _ in range(4):
            btn = QRadioButton()
            btn.setStyleSheet("""
                QRadioButton {
                    font-size: 22px;
                    padding: 12px 20px;
                    background: #e3eafc;
                    border-radius: 10px;
                }
                QRadioButton::indicator {
                    width: 28px;
                    height: 28px;
                }
                QRadioButton:checked {
                    background: #b3d1ff;
                }
            """)
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
            self.option_buttons.append(btn)
            self.button_group.addButton(btn)
            options_layout.addWidget(btn)
        self.layout.addLayout(options_layout)

        self.submit_btn = QPushButton("Submit")
        self.submit_btn.setStyleSheet(self.button_style())
        self.submit_btn.setMinimumHeight(50)
        self.submit_btn.setFont(QFont("Segoe UI", 18, QFont.Bold))
        self.submit_btn.clicked.connect(self.submit_answer)
        self.layout.addWidget(self.submit_btn)

        self.load_question()

    def load_question(self):
        q = self.questions[self.current_index]
        self.question_label.setText(f"Q{self.current_index + 1}: {q['question']}")
        for i, opt in enumerate(q["options"]):
            self.option_buttons[i].setText(opt)
            self.option_buttons[i].setChecked(False)

        self.remaining_time = self.time_limit
        self.update_timer_display()
        self.timer.start(1000)

    def update_timer_display(self):
        self.timer_label.setText(f"⏱ Time Left: {self.remaining_time}s")

    def update_timer(self):
        self.remaining_time -= 1
        self.update_timer_display()
        if self.remaining_time <= 0:
            self.timer.stop()
            QMessageBox.information(self, "Time's Up", "Time is up for this question!")
            self.submit_answer(auto=True)

    def submit_answer(self, auto=False):
        self.timer.stop()
        selected = self.button_group.checkedButton()

        if not selected and not auto:
            QMessageBox.warning(self, "Select", "Please select an answer.")
            self.timer.start(1000)
            return

        selected_text = selected.text() if selected else ""
        correct = selected_text == self.questions[self.current_index]["answer"]
        self.score_system.update_score(correct)

        self.current_index += 1
        if self.current_index < len(self.questions):
            self.load_question()
        else:
            score = self.score_system.get_score()
            # Custom big message box for results
            msg = QMessageBox(self)
            msg.setWindowTitle("Finished")
            msg.setText(f"🎉 Quiz complete!\n\nYour score is {score}")
            msg.setIcon(QMessageBox.Information)
            msg.setStyleSheet("""
                QMessageBox {
                    font-size: 28px;
                    min-width: 500px;
                    min-height: 300px;
                }
                QLabel {
                    font-size: 32px;
                    color: #2d3a4b;                                                                                                                                                                                                                                                                             
                }
                QPushButton {
                    font-size: 24px;
                    min-width: 120px;
                    min-height: 50px;
                }
            """)
            msg.exec_()
            self.close()

    def clear_layout(self):
        for i in reversed(range(self.layout.count())):
            item = self.layout.itemAt(i)
            widget = item.widget()
            if widget:
                widget.setParent(None)
            else:
                # Remove nested layouts (like options_layout)
                sublayout = item.layout()
                if sublayout:
                    while sublayout.count():
                        subitem = sublayout.takeAt(0)
                        if subitem.widget():
                            subitem.widget().setParent(None)
                    self.layout.removeItem(sublayout)

    def open_admin_panel(self):
        self.admin_window = AdminPanel(self.default_questions)
        self.admin_window.show()

    def open_custom_creator(self):
        self.custom_window = CustomQuizBuilder(self)
        self.custom_window.show()

class AdminPanel(QWidget):
    def __init__(self, question_list):
        super().__init__()
        self.setWindowTitle("Admin Panel - Add to Default Quiz")
        self.setGeometry(150, 150, 700, 600)
        self.question_list = question_list
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(20)

        self.q_input = QTextEdit()
        self.q_input.setPlaceholderText("Enter your question...")
        self.q_input.setFont(QFont("Segoe UI", 16))
        self.layout.addWidget(QLabel("Question:"))
        self.layout.addWidget(self.q_input)

        self.options = []
        for i in range(4):
            opt = QLineEdit()
            opt.setPlaceholderText(f"Option {i + 1}")
            opt.setFont(QFont("Segoe UI", 14))
            self.options.append(opt)
            self.layout.addWidget(opt)

        self.correct_box = QComboBox()
        self.correct_box.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        self.layout.addWidget(QLabel("Correct Option:"))
        self.layout.addWidget(self.correct_box)

        add_btn = QPushButton("Add Question to Default")
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #4f8cff;
                color: white;
                border-radius: 10px;
                font-size: 18px;
                padding: 10px 0;
            }
            QPushButton:hover {
                background-color: #357ae8;
            }
        """)
        add_btn.clicked.connect(self.add_question)
        self.layout.addWidget(add_btn)

        self.setLayout(self.layout)

    def add_question(self):
        question = self.q_input.toPlainText().strip()
        opts = [o.text().strip() for o in self.options]
        correct_index = self.correct_box.currentIndex()

        if not question or any(not opt for opt in opts):
            QMessageBox.warning(self, "Incomplete", "Fill all fields.")
            return

        self.question_list.append({
            "question": question,
            "options": opts,
            "answer": opts[correct_index]
        })

        QMessageBox.information(self, "Success", "Question added.")
        self.q_input.clear()
        for o in self.options:
            o.clear()

class CustomQuizBuilder(QWidget):
    def __init__(self, quiz_app):
        super().__init__()
        self.setWindowTitle("Create Custom Quiz")
        self.setGeometry(150, 150, 700, 700)
        self.quiz_app = quiz_app
        self.custom_questions = []

        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(20)

        self.q_input = QTextEdit()
        self.q_input.setPlaceholderText("Enter question...")
        self.q_input.setFont(QFont("Segoe UI", 16))
        self.layout.addWidget(QLabel("Question:"))
        self.layout.addWidget(self.q_input)

        self.options = []
        for i in range(4):
            opt = QLineEdit()
            opt.setPlaceholderText(f"Option {i + 1}")
            opt.setFont(QFont("Segoe UI", 14))
            self.options.append(opt)
            self.layout.addWidget(opt)

        self.correct_box = QComboBox()
        self.correct_box.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        self.layout.addWidget(QLabel("Correct Option:"))
        self.layout.addWidget(self.correct_box)

        self.score_input = QSpinBox()
        self.score_input.setRange(1, 100)
        self.score_input.setValue(10)
        self.score_input.setFont(QFont("Segoe UI", 14))
        self.layout.addWidget(QLabel("Score per Question:"))
        self.layout.addWidget(self.score_input)

        btn_add = QPushButton("Add Question")
        btn_add.setStyleSheet("""
            QPushButton {
                background-color: #4f8cff;
                color: white;
                border-radius: 10px;
                font-size: 18px;
                padding: 10px 0;
            }
            QPushButton:hover {
                background-color: #357ae8;
            }
        """)
        btn_add.clicked.connect(self.add_question)
        self.layout.addWidget(btn_add)

        btn_start = QPushButton("Start This Quiz")
        btn_start.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border-radius: 10px;
                font-size: 18px;
                padding: 10px 0;
            }
            QPushButton:hover {
                background-color: #219150;
            }
        """)
        btn_start.clicked.connect(self.start_custom_quiz)
        self.layout.addWidget(btn_start)

        self.setLayout(self.layout)

    def add_question(self):
        q_text = self.q_input.toPlainText().strip()
        opts = [o.text().strip() for o in self.options]
        correct = self.correct_box.currentIndex()

        if not q_text or any(not o for o in opts):
            QMessageBox.warning(self, "Incomplete", "Please fill all fields.")
            return

        self.custom_questions.append({
            "question": q_text,
            "options": opts,
            "answer": opts[correct]
        })

        QMessageBox.information(self, "Added", "Question added to custom quiz.")
        self.q_input.clear()
        for o in self.options:
            o.clear()

    def start_custom_quiz(self):
        if not self.custom_questions:
            QMessageBox.warning(self, "Empty", "Add at least one question.")
            return

        # Apply scoring
        self.quiz_app.questions = self.custom_questions
        self.quiz_app.score_system = QsysScoringSystem(
            score_per_question=self.score_input.value(),
            negative_mark=0
        )
        self.quiz_app.start_quiz()
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QuizApp()
    window.show()
    sys.exit(app.exec_())