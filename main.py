import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QMessageBox
)
from PyQt6.QtGui import QFont
import matrix as core


class MatrixApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Матричный калькулятор")
        self.resize(950, 700)

        main_layout = QVBoxLayout()

        main_layout.addWidget(QLabel("Матрица A (по одной строке, числа через пробел):"))
        self.input_A = QTextEdit()
        self.input_A.setFont(QFont("Consolas", 12))
        self.input_A.setPlainText("1 2 3\n0 1 4\n5 6 0")
        self.input_A.setFixedHeight(120)
        main_layout.addWidget(self.input_A)

        main_layout.addWidget(QLabel("Вектор b (для СЛАУ, числа через пробел):"))
        self.input_b = QLineEdit("1 2 3")
        self.input_b.setFont(QFont("Consolas", 12))
        main_layout.addWidget(self.input_b)

        btn_layout = QHBoxLayout()
        buttons = [
            ("Миноры и определитель", self.on_minors),
            ("Обратная матрица", self.on_inverse),
            ("Метод Гаусса (СЛАУ)", self.on_gauss),
            ("Ранг матрицы", self.on_rank),
            ("Очистить", self.on_clear),
        ]
        for text, handler in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(handler)
            btn_layout.addWidget(btn)
        main_layout.addLayout(btn_layout)

        main_layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 11))
        main_layout.addWidget(self.output)

        self.setLayout(main_layout)

    def get_matrix(self):
        try:
            return core.build_matrix(self.input_A.toPlainText())
        except Exception as e:
            QMessageBox.critical(self, "Ошибка ввода матрицы", str(e))
            return None

    def get_vector(self):
        try:
            return core.build_vector(self.input_b.text())
        except Exception as e:
            QMessageBox.critical(self, "Ошибка ввода вектора b", str(e))
            return None

    def on_minors(self):
        A = self.get_matrix()
        if A is not None:
            self.output.setPlainText(core.calc_minors_and_det(A))

    def on_inverse(self):
        A = self.get_matrix()
        if A is not None:
            self.output.setPlainText(core.calc_inverse(A))

    def on_gauss(self):
        A = self.get_matrix()
        b = self.get_vector()
        if A is not None and b is not None:
            self.output.setPlainText(core.calc_gauss(A, b))

    def on_rank(self):
        A = self.get_matrix()
        if A is not None:
            self.output.setPlainText(core.calc_rank(A))

    def on_clear(self):
        self.output.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MatrixApp()
    window.show()
    sys.exit(app.exec())