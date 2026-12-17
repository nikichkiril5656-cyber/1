import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton
)
from PyQt6.QtGui import QFont
import derivative_core as core


class DerivativeApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор производных")
        self.resize(900, 600)

        layout = QVBoxLayout()

        # Ввод функции
        layout.addWidget(QLabel("Функция f(x) или f(x, y):"))
        self.input_f = QLineEdit("x**3 * sin(x)")
        self.input_f.setFont(QFont("Consolas", 12))
        layout.addWidget(self.input_f)

        # Порядок и переменная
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
        layout.addLayout(order_layout)

        # Кнопки
        btn_layout = QHBoxLayout()
        btn_calc = QPushButton("Вычислить производную")
        btn_calc.clicked.connect(self.on_derivative)
        btn_layout.addWidget(btn_calc)

        btn_steps = QPushButton("Пошагово")
        btn_steps.clicked.connect(self.on_steps)
        btn_layout.addWidget(btn_steps)

        btn_clear = QPushButton("Очистить")
        btn_clear.clicked.connect(self.on_clear)
        btn_layout.addWidget(btn_clear)

        layout.addLayout(btn_layout)

        # Результат
        layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 12))
        self.output.setFixedHeight(180)
        layout.addWidget(self.output)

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

    def on_clear(self):
        self.output.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DerivativeApp()
    window.show()
    sys.exit(app.exec())