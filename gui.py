import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QMessageBox
)
from PyQt6.QtGui import QFont
import integrals as core

try:
    import matplotlib

    matplotlib.use('QtAgg')
    from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
    from matplotlib.figure import Figure
    import numpy as np

    HAS_PLOT = True
except ImportError:
    HAS_PLOT = False


class IntegralApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор интегралов")
        self.resize(950, 750)

        layout = QVBoxLayout()

        # Ввод функции
        layout.addWidget(QLabel("Функция f(x) (например: x**2 * sin(x) или exp(-x**2)):"))
        self.input_f = QLineEdit("x**2 * sin(x)")
        self.input_f.setFont(QFont("Consolas", 12))
        layout.addWidget(self.input_f)

        # Пределы
        limits_layout = QHBoxLayout()
        limits_layout.addWidget(QLabel("Нижний предел (пусто для неопределённого):"))
        self.input_a = QLineEdit("")
        self.input_a.setFont(QFont("Consolas", 12))
        self.input_a.setFixedWidth(100)
        limits_layout.addWidget(self.input_a)

        limits_layout.addWidget(QLabel("Верхний предел:"))
        self.input_b = QLineEdit("")
        self.input_b.setFont(QFont("Consolas", 12))
        self.input_b.setFixedWidth(100)
        limits_layout.addWidget(self.input_b)
        limits_layout.addStretch()
        layout.addLayout(limits_layout)

        # Кнопки
        btn_layout = QHBoxLayout()
        buttons = [
            ("Вычислить интеграл", self.on_integrate),
            ("Пошагово", self.on_steps),
            ("Очистить", self.on_clear),
        ]
        for text, handler in buttons:
            btn = QPushButton(text)
            btn.clicked.connect(handler)
            btn_layout.addWidget(btn)

        if HAS_PLOT:
            btn_plot = QPushButton("График")
            btn_plot.clicked.connect(self.on_plot)
            btn_layout.addWidget(btn_plot)

        layout.addLayout(btn_layout)

        # Вывод текста
        layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 12))
        self.output.setFixedHeight(150)
        layout.addWidget(self.output)

        # График
        if HAS_PLOT:
            self.figure = Figure(figsize=(5, 3))
            self.canvas = FigureCanvas(self.figure)
            layout.addWidget(self.canvas)

        self.setLayout(layout)

    def on_integrate(self):
        result = core.calc_integral(
            self.input_f.text(),
            self.input_a.text(),
            self.input_b.text()
        )
        self.output.setPlainText(result)

    def on_steps(self):
        result = core.calc_steps(
            self.input_f.text(),
            self.input_a.text(),
            self.input_b.text()
        )
        self.output.setPlainText(result)

    def on_plot(self):
        if not HAS_PLOT:
            return

        f_expr, a_val, b_val = core.get_plot_data(
            self.input_f.text(),
            self.input_a.text(),
            self.input_b.text()
        )

        if f_expr is None:
            QMessageBox.critical(self, "Ошибка", "Не удалось распознать функцию.")
            return

        try:
            self.figure.clear()
            ax = self.figure.add_subplot(111)

            x_vals = np.linspace(a_val, b_val, 400)
            # Превращаем sympy в numpy-функцию
            f_lambdified = core.sp.lambdify(core.x, f_expr, 'numpy')
            y_vals = f_lambdified(x_vals)

            if np.isscalar(y_vals):
                y_vals = np.full_like(x_vals, y_vals)

            ax.plot(x_vals, y_vals, color='blue', linewidth=2, label=f'f(x) = {f_expr}')

            # Закрашиваем площадь
            if self.input_a.text().strip() and self.input_b.text().strip():
                ax.fill_between(x_vals, 0, y_vals, alpha=0.3, color='orange', label='Площадь')

            ax.axhline(0, color='black', linewidth=0.8)
            ax.axvline(0, color='black', linewidth=0.8)
            ax.grid(True, linestyle='--', alpha=0.6)
            ax.legend()
            ax.set_title("График функции")

            self.canvas.draw()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка графика", str(e))

    def on_clear(self):
        self.output.clear()
        if HAS_PLOT:
            self.figure.clear()
            self.canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = IntegralApp()
    window.show()
    sys.exit(app.exec())