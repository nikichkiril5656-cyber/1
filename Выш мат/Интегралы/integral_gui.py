import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QGroupBox
)
from PyQt6.QtGui import QFont
import integral_core as core


class IntegralApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор интегралов")
        self.resize(900, 700)

        layout = QVBoxLayout()

        # ===== НЕОПРЕДЕЛЁННЫЙ ИНТЕГРАЛ =====
        indef_box = QGroupBox("Неопределённый интеграл")
        indef_layout = QVBoxLayout()

        indef_layout.addWidget(QLabel("Функция f(x):"))
        self.input_indef = QLineEdit("x**2 * sin(x)")
        self.input_indef.setFont(QFont("Consolas", 12))
        indef_layout.addWidget(self.input_indef)

        btn_indef = QPushButton("Вычислить неопределённый")
        btn_indef.clicked.connect(self.on_indefinite)
        indef_layout.addWidget(btn_indef)

        indef_box.setLayout(indef_layout)
        layout.addWidget(indef_box)

        # ===== ОПРЕДЕЛЁННЫЙ ИНТЕГРАЛ =====
        def_box = QGroupBox("Определённый интеграл")
        def_layout = QVBoxLayout()

        def_layout.addWidget(QLabel("Функция f(x):"))
        self.input_def = QLineEdit("x**2")
        self.input_def.setFont(QFont("Consolas", 12))
        def_layout.addWidget(self.input_def)

        def_limits_layout = QHBoxLayout()
        def_limits_layout.addWidget(QLabel("Нижний предел:"))
        self.input_a = QLineEdit("0")
        self.input_a.setFont(QFont("Consolas", 12))
        self.input_a.setFixedWidth(100)
        def_limits_layout.addWidget(self.input_a)

        def_limits_layout.addWidget(QLabel("Верхний предел:"))
        self.input_b = QLineEdit("1")
        self.input_b.setFont(QFont("Consolas", 12))
        self.input_b.setFixedWidth(100)
        def_limits_layout.addWidget(self.input_b)
        def_limits_layout.addStretch()
        def_layout.addLayout(def_limits_layout)

        btn_def = QPushButton("Вычислить определённый")
        btn_def.clicked.connect(self.on_definite)
        def_layout.addWidget(btn_def)

        def_box.setLayout(def_layout)
        layout.addWidget(def_box)

        # ===== ДВОЙНОЙ ИНТЕГРАЛ =====
        double_box = QGroupBox("Двойной интеграл")
        double_layout = QVBoxLayout()

        double_layout.addWidget(QLabel("Функция f(x, y):"))
        self.input_double = QLineEdit("x*y")
        self.input_double.setFont(QFont("Consolas", 12))
        double_layout.addWidget(self.input_double)

        double_layout.addWidget(QLabel(
            "Пределы (a; b; c; d) — x от a до b, y от c до d "
            "(пусто для неопределённого):"
        ))
        self.input_double_limits = QLineEdit("0; 1; 0; 1")
        self.input_double_limits.setFont(QFont("Consolas", 12))
        double_layout.addWidget(self.input_double_limits)

        btn_double = QPushButton("Вычислить двойной")
        btn_double.clicked.connect(self.on_double)
        double_layout.addWidget(btn_double)

        double_box.setLayout(double_layout)
        layout.addWidget(double_box)

        # ===== РЕЗУЛЬТАТ =====
        layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 12))
        self.output.setFixedHeight(180)
        layout.addWidget(self.output)

        # Кнопка очистки
        btn_clear = QPushButton("Очистить")
        btn_clear.clicked.connect(self.on_clear)
        layout.addWidget(btn_clear)

        self.setLayout(layout)

    def on_indefinite(self):
        result = core.calc_indefinite(self.input_indef.text())
        self.output.setPlainText(result)

    def on_definite(self):
        result = core.calc_definite(
            self.input_def.text(),
            self.input_a.text(),
            self.input_b.text()
        )
        self.output.setPlainText(result)

    def on_double(self):
        result = core.calc_double(
            self.input_double.text(),
            self.input_double_limits.text()
        )
        self.output.setPlainText(result)

    def on_clear(self):
        self.output.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = IntegralApp()
    window.show()
    sys.exit(app.exec())
