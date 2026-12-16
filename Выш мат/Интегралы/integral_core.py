import sympy as sp

x = sp.Symbol('x')
y = sp.Symbol('y')


def parse_expr(text):
    """Парсит выражение, заменяя ^ на **."""
    text = text.replace("^", "**").strip()
    if not text:
        raise ValueError("Пустое выражение")
    return sp.sympify(text)


def parse_limit(text):
    """Парсит предел. Пустая строка -> None."""
    text = text.strip()
    if not text:
        return None
    return sp.sympify(text)


# ==================== ОДИНАРНЫЙ ИНТЕГРАЛ ====================

def calc_indefinite(f_text):
    """Неопределённый интеграл ∫ f(x) dx."""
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
    """Определённый интеграл ∫_a^b f(x) dx."""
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


# ==================== ДВОЙНОЙ ИНТЕГРАЛ ====================

def parse_double_limits(text):
    """
    Парсит 4 предела для двойного интеграла.
    Формат: 'a; b; c; d' (x от a до b, y от c до d).
    Пустая строка -> (None, None, None, None).
    """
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
    """Двойной интеграл: ∫_a^b ∫_c^d f(x, y) dy dx."""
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
