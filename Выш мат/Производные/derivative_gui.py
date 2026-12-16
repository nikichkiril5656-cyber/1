import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QGroupBox
)
from PyQt6.QtGui import QFont
import derivative_core as core


class DerivativeApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор производных")
        self.resize(900, 700)

        layout = QVBoxLayout()

        # ===== ПРОИЗВОДНАЯ ВЫСШЕГО ПОРЯДКА =====
        deriv_box = QGroupBox("Производная высшего порядка")
        deriv_layout = QVBoxLayout()

        deriv_layout.addWidget(QLabel("Функция f(x) или f(x, y):"))
        self.input_f = QLineEdit("x**3 * sin(x)")
        self.input_f.setFont(QFont("Consolas", 12))
        deriv_layout.addWidget(self.input_f)

        order_layout = QHBoxLayout()
        order_layout.addWidget(QLabel("Порядок:"))
        self.input_order = QLineEdit("1")
        self.input_order.setFont(QFont("Consolas", 12))
        self.input_order.setFixedWidth(80)
        order_layout.addWidget(self.input_order)

        order_layout.addWidget(QLabel("Переменная (пусто — авто):"))
        self.input_var = QLineEdit("")
        self.input_var.setFont(QFont("Consolas", 12))
        self.input_var.setFixedWidth(80)
        order_layout.addWidget(self.input_var)
        order_layout.addStretch()
        deriv_layout.addLayout(order_layout)

        btn_layout = QHBoxLayout()
        btn_calc = QPushButton("Вычислить производную")
        btn_calc.clicked.connect(self.on_derivative)
        btn_layout.addWidget(btn_calc)

        btn_steps = QPushButton("Пошагово")
        btn_steps.clicked.connect(self.on_steps)
        btn_layout.addWidget(btn_steps)
        deriv_layout.addLayout(btn_layout)

        deriv_box.setLayout(deriv_layout)
        layout.addWidget(deriv_box)

        # ===== ЧАСТНАЯ ПРОИЗВОДНАЯ =====
        partial_box = QGroupBox("Частная производная (по x и y)")
        partial_layout = QVBoxLayout()

        partial_layout.addWidget(QLabel("Функция f(x, y):"))
        self.input_partial_f = QLineEdit("x**2 * y**3")
        self.input_partial_f.setFont(QFont("Consolas", 12))
        partial_layout.addWidget(self.input_partial_f)

        partial_order_layout = QHBoxLayout()
        partial_order_layout.addWidget(QLabel("Порядок по x:"))
        self.input_nx = QLineEdit("1")
        self.input_nx.setFont(QFont("Consolas", 12))
        self.input_nx.setFixedWidth(80)
        partial_order_layout.addWidget(self.input_nx)

        partial_order_layout.addWidget(QLabel("Порядок по y:"))
        self.input_ny = QLineEdit("1")
        self.input_ny.setFont(QFont("Consolas", 12))
        self.input_ny.setFixedWidth(80)
        partial_order_layout.addWidget(self.input_ny)
        partial_order_layout.addStretch()
        partial_layout.addLayout(partial_order_layout)

        btn_partial = QPushButton("Вычислить частную производную")
        btn_partial.clicked.connect(self.on_partial)
        partial_layout.addWidget(btn_partial)

        partial_box.setLayout(partial_layout)
        layout.addWidget(partial_box)

        # ===== РЕЗУЛЬТАТ =====
        layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 12))
        self.output.setFixedHeight(180)
        layout.addWidget(self.output)

        btn_clear = QPushButton("Очистить")
        btn_clear.clicked.connect(self.on_clear)
        layout.addWidget(btn_clear)

        self.setLayout(layout)

    def on_derivative(self):
        result = core.calc_derivative(
            self.input_f.text(),
            self.input_order.text(),
            self.input_var.text()
        )
        self.output.setPlainText(result)

    def on_steps(self):
        result = core.calc_derivative_steps(
            self.input_f.text(),
            self.input_order.text(),
            self.input_var.text()
        )
        self.output.setPlainText(result)

    def on_partial(self):
        result = core.calc_partial(
            self.input_partial_f.text(),
            self.input_nx.text(),
            self.input_ny.text()
        )
        self.output.setPlainText(result)

    def on_clear(self):
        self.output.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DerivativeApp()
    window.show()
    sys.exit(app.exec())
