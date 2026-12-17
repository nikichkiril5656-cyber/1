import sympy as sp

x = sp.Symbol('x')
y = sp.Symbol('y')


def parse_expr(text):
    text = text.replace("^", "**").strip()
    if not text:
        raise ValueError("Пустое выражение")
    return sp.sympify(text)


def parse_order(text, default=1):
    text = text.strip()
    if not text:
        return default
    try:
        n = int(text)
    except ValueError:
        raise ValueError("Порядок производной должен быть целым числом")
    if n < 0:
        raise ValueError("Порядок производной не может быть отрицательным")
    return n


def detect_variable(expr):
    if y in expr.free_symbols:
        return y
    return x


# ПРОИЗВОДНАЯ ВЫСШЕГО ПОРЯДКА

def calc_derivative(f_text, order_text="", var_text=""):
    lines = []
    try:
        f = parse_expr(f_text)
    except Exception as e:
        return f"Ошибка ввода функции: {e}"

    try:
        n = parse_order(order_text, default=1)
    except Exception as e:
        return f"Ошибка ввода порядка: {e}"

    var_text = var_text.strip()
    if var_text:
        try:
            var = sp.Symbol(var_text)
        except Exception as e:
            return f"Ошибка ввода переменной: {e}"
    else:
        var = detect_variable(f)

    lines.append(f"Функция: f = {f}")
    lines.append(f"Переменная: {var}")
    lines.append(f"Порядок: {n}")

    free = f.free_symbols - {var}
    if free:
        lines.append(f"Примечание: выражение также содержит {free} (считаются константами)")

    try:
        res = sp.diff(f, var, n)
        lines.append(f"\nПроизводная {n}-го порядка:")
        lines.append(f"d^{n}/d{var}^{n} ({f}) = {res}")

        simplified = sp.simplify(res)
        if simplified != res:
            lines.append(f"Упрощённо: {simplified}")

        if res.is_number:
            lines.append(f"Приближённо: {float(res.evalf()):.6f}")
    except Exception as e:
        lines.append(f"\nНе удалось вычислить производную: {e}")

    return "\n".join(lines)


def calc_derivative_steps(f_text, order_text="", var_text=""):
    lines = []
    try:
        f = parse_expr(f_text)
    except Exception as e:
        return f"Ошибка ввода функции: {e}"

    try:
        n = parse_order(order_text, default=1)
    except Exception as e:
        return f"Ошибка ввода порядка: {e}"

    var_text = var_text.strip()
    if var_text:
        try:
            var = sp.Symbol(var_text)
        except Exception as e:
            return f"Ошибка ввода переменной: {e}"
    else:
        var = detect_variable(f)

    lines.append(f"Функция: f = {f}")
    lines.append(f"Переменная: {var}")
    lines.append(f"Порядок: {n}")
    lines.append("")

    try:
        current = f
        for i in range(1, n + 1):
            current = sp.diff(current, var)
            lines.append(f"Шаг {i}: d/d{var} = {current}")

        lines.append(f"\nИтог: d^{n}/d{var}^{n} ({f}) = {current}")
        simplified = sp.simplify(current)
        if simplified != current:
            lines.append(f"Упрощённо: {simplified}")
    except Exception as e:
        lines.append(f"\nОшибка шагов: {e}")

    return "\n".join(lines)