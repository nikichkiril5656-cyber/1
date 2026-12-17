import sympy as sp

x = sp.Symbol('x')
y = sp.Symbol('y')


def parse_expr(text):
    text = text.replace("^", "**").strip()
    if not text:
        raise ValueError("Пустое выражение")
    return sp.sympify(text)


def parse_limit(text):
    text = text.strip()
    if not text:
        return None
    return sp.sympify(text)


def calc_indefinite(f_text):
    lines = []
    try:
        f = parse_expr(f_text)
    except Exception as e:
        return f"Ошибка ввода: {e}"

    lines.append(f"Функция: f(x) = {f}")

    try:
        res = sp.integrate(f, x)
        lines.append("\nНеопределённый интеграл:")
        lines.append(f"∫ {f} dx = {res} + C")
    except Exception as e:
        lines.append(f"\nНе удалось взять интеграл: {e}")

    return "\n".join(lines)


def calc_definite(f_text, a_text, b_text):
    lines = []
    try:
        f = parse_expr(f_text)
        a = parse_limit(a_text)
        b = parse_limit(b_text)
    except Exception as e:
        return f"Ошибка ввода: {e}"

    if a is None or b is None:
        return "Ошибка: для определённого интеграла нужны оба предела."

    lines.append(f"Функция: f(x) = {f}")
    lines.append(f"Пределы: от {a} до {b}")

    try:
        res = sp.integrate(f, (x, a, b))
        lines.append(f"\nОпределённый интеграл:")
        lines.append(f"∫_{a}^{b} {f} dx = {res}")
        if res.is_number:
            lines.append(f"Приближённо: {float(res.evalf()):.6f}")
    except Exception as e:
        lines.append(f"\nНе удалось взять интеграл: {e}")

    return "\n".join(lines)


def parse_double_limits(text):
    text = text.strip()
    if not text:
        return None, None, None, None

    for sep in [";", ","]:
        if sep in text:
            parts = [p.strip() for p in text.split(sep)]
            break
    else:
        parts = text.split()

    if len(parts) != 4:
        raise ValueError(
            "Нужно 4 предела в формате: a; b; c; d "
            "(x от a до b, y от c до d)"
        )

    return tuple(sp.sympify(p) for p in parts)


def calc_double(f_text, limits_text):
    lines = []
    try:
        f = parse_expr(f_text)
    except Exception as e:
        return f"Ошибка ввода функции: {e}"

    lines.append(f"Функция: f(x, y) = {f}")

    try:
        a, b, c, d = parse_double_limits(limits_text)
    except Exception as e:
        return f"Ошибка ввода пределов: {e}"

    try:
        if a is None:
            lines.append("\nНеопределённый двойной интеграл:")
            res = sp.integrate(f, x, y)
            lines.append(f"∫∫ {f} dx dy = {res} + C")
        else:
            lines.append(f"\nОпределённый двойной интеграл:")
            lines.append(f"x от {a} до {b}, y от {c} до {d}")

            inner = sp.integrate(f, (y, c, d))
            lines.append(f"1. Внутренний интеграл по y: {inner}")

            res = sp.integrate(inner, (x, a, b))
            lines.append(f"2. Внешний интеграл по x: {res}")

            if res.is_number:
                lines.append(f"Приближённо: {float(res.evalf()):.6f}")
    except Exception as e:
        lines.append(f"\nНе удалось взять интеграл: {e}")

    return "\n".join(lines)


def get_1d_plot_data(f_text, a_text, b_text, default_range=(-10, 10)):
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


def get_2d_plot_data(f_text, limits_text, default_range=(-5, 5)):
    try:
        f = parse_expr(f_text)
        a, b, c, d = parse_double_limits(limits_text)

        if a is None:
            a_val, b_val = default_range
            c_val, d_val = default_range
        else:
            a_val, b_val = float(a.evalf()), float(b.evalf())
            c_val, d_val = float(c.evalf()), float(d.evalf())

        return f, a_val, b_val, c_val, d_val
    except Exception:
        return None, 0, 0, 0, 0