import sympy as sp

x = sp.Symbol('x')


def parse_expr(text):
    text = text.replace("^", "**")
    return sp.sympify(text)


def parse_limit(text):
    text = text.strip()
    if not text:
        return None
    return sp.sympify(text)


def calc_integral(f_text, a_text="", b_text=""):
    lines = []
    try:
        f = parse_expr(f_text)
        a = parse_limit(a_text)
        b = parse_limit(b_text)
    except Exception as e:
        return f"Ошибка ввода: {e}"

    lines.append(f"Функция: f(x) = {f}")

    try:
        if a is None or b is None:
            res = sp.integrate(f, x)
            lines.append("\nНеопределённый интеграл:")
            lines.append(f"∫ {f} dx = {res} + C")
        else:
            res = sp.integrate(f, (x, a, b))
            lines.append(f"\nОпределённый интеграл от {a} до {b}:")
            lines.append(f"∫ f(x) dx = {res}")
            if res.is_number:
                lines.append(f"Приближённо: {float(res.evalf()):.6f}")
    except Exception as e:
        lines.append(f"\nНе удалось взять интеграл: {e}")

    return "\n".join(lines)


def calc_steps(f_text, a_text="", b_text=""):
    lines = []
    try:
        f = parse_expr(f_text)
        a = parse_limit(a_text)
        b = parse_limit(b_text)
    except Exception as e:
        return f"Ошибка ввода: {e}"

    try:
        if a is None or b is None:
            lines.append(f"Функция: f(x) = {f}")
            lines.append("Ищем первообразную...")
            res = sp.integrate(f, x)
            lines.append(f"Результат: {res} + C\n")
            if isinstance(res, sp.Add):
                lines.append("Разложение ответа на слагаемые:")
                for term in res.args:
                    lines.append(f"  + {term}")
        else:
            F = sp.integrate(f, x)
            lines.append(f"Определённый интеграл от {f} на [{a}, {b}]:")
            lines.append(f"1. Первообразная F(x) = {F}")
            lines.append(f"2. Верхний предел: F({b}) = {F.subs(x, b)}")
            lines.append(f"3. Нижний предел: F({a}) = {F.subs(x, a)}")
            res = F.subs(x, b) - F.subs(x, a)
            lines.append(f"4. Ответ: F({b}) - F({a}) = {sp.simplify(res)}")
    except Exception as e:
        lines.append(f"\nОшибка шагов: {e}")

    return "\n".join(lines)


def get_plot_data(f_text, a_text="", b_text="", default_range=(-10, 10)):
    try:
        f = parse_expr(f_text)
        a = parse_limit(a_text)
        b = parse_limit(b_text)

        if a is None or b is None:
            a_val, b_val = default_range
        else:
            a_val, b_val = float(a.evalf()), float(b.evalf())

        return f, a_val, b_val
    except Exception:
        return None, 0, 0