import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton, QGroupBox, QMessageBox
)
from PyQt6.QtGui import QFont
import integral_core as core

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
        self.resize(900, 780)

        layout = QVBoxLayout()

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

        def_btn_layout = QHBoxLayout()
        btn_def = QPushButton("Вычислить определённый")
        btn_def.clicked.connect(self.on_definite)
        def_btn_layout.addWidget(btn_def)

        if HAS_PLOT:
            btn_plot1 = QPushButton("График f(x)")
            btn_plot1.clicked.connect(self.on_plot_1d)
            def_btn_layout.addWidget(btn_plot1)
        def_layout.addLayout(def_btn_layout)

        def_box.setLayout(def_layout)
        layout.addWidget(def_box)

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

        double_btn_layout = QHBoxLayout()
        btn_double = QPushButton("Вычислить двойной")
        btn_double.clicked.connect(self.on_double)
        double_btn_layout.addWidget(btn_double)

        if HAS_PLOT:
            btn_plot2 = QPushButton("График f(x, y)")
            btn_plot2.clicked.connect(self.on_plot_2d)
            double_btn_layout.addWidget(btn_plot2)
        double_layout.addLayout(double_btn_layout)

        double_box.setLayout(double_layout)
        layout.addWidget(double_box)

        layout.addWidget(QLabel("Результат:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 12))
        self.output.setFixedHeight(140)
        layout.addWidget(self.output)

        if HAS_PLOT:
            self.figure = Figure(figsize=(6, 3))
            self.canvas = FigureCanvas(self.figure)
            layout.addWidget(self.canvas)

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

    def on_plot_1d(self):
        if not HAS_PLOT:
            return

        f_expr, a_val, b_val = core.get_1d_plot_data(
            self.input_def.text(),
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
            f_lambdified = core.sp.lambdify(core.x, f_expr, 'numpy')
            y_vals = f_lambdified(x_vals)

            if np.isscalar(y_vals):
                y_vals = np.full_like(x_vals, y_vals, dtype=float)

            y_vals = np.asarray(y_vals, dtype=float)

            ax.plot(x_vals, y_vals, color='blue', linewidth=2,
                    label=f'f(x) = {f_expr}')

            if self.input_a.text().strip() and self.input_b.text().strip():
                ax.fill_between(x_vals, 0, y_vals, alpha=0.3,
                                color='orange', label='Площадь')

            ax.axhline(0, color='black', linewidth=0.8)
            ax.axvline(0, color='black', linewidth=0.8)
            ax.grid(True, linestyle='--', alpha=0.6)
            ax.legend()
            ax.set_title("График функции f(x)")

            self.canvas.draw()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка графика", str(e))

    def on_plot_2d(self):
        if not HAS_PLOT:
            return

        f_expr, a_val, b_val, c_val, d_val = core.get_2d_plot_data(
            self.input_double.text(),
            self.input_double_limits.text()
        )

        if f_expr is None:
            QMessageBox.critical(self, "Ошибка", "Не удалось распознать функцию.")
            return

        try:
            self.figure.clear()
            ax = self.figure.add_subplot(111, projection='3d')

            x_vals = np.linspace(a_val, b_val, 60)
            y_vals = np.linspace(c_val, d_val, 60)
            X, Y = np.meshgrid(x_vals, y_vals)

            f_lambdified = core.sp.lambdify((core.x, core.y), f_expr, 'numpy')
            Z = f_lambdified(X, Y)

            if np.isscalar(Z):
                Z = np.full_like(X, Z, dtype=float)
            Z = np.asarray(Z, dtype=float)

            ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
            ax.set_xlabel('x')
            ax.set_ylabel('y')
            ax.set_zlabel('f(x, y)')
            ax.set_title(f"f(x, y) = {f_expr}")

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