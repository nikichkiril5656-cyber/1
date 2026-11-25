import sympy as sp


def build_matrix(text):
    rows = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        row = [sp.sympify(x) for x in line.replace(",", " ").split()]
        rows.append(row)
    return sp.Matrix(rows)


def build_vector(text):
    return [sp.sympify(x) for x in text.replace(",", " ").split()]


def calc_minors_and_det(A):
    A = sp.Matrix(A)
    n, m = A.shape
    lines = []
    lines.append(f"Размер: {n}x{m}")
    det = A.det()
    lines.append(f"det(A) = {det}")

    if n == m:
        lines.append("")
        lines.append("Миноры и алгебраические дополнения:")
        for i in range(n):
            for j in range(m):
                minor = A.minor(i, j)
                cof = A.cofactor(i, j)
                lines.append(f"  M[{i+1},{j+1}] = {minor}   A[{i+1},{j+1}] = {cof}")
        expansion = sum(A[0, j] * A.cofactor(0, j) for j in range(m))
        lines.append("")
        lines.append(f"Разложение по 1-й строке: det(A) = {expansion}")
    return "\n".join(lines)


def calc_inverse(A):
    A = sp.Matrix(A)
    lines = []
    det = A.det()
    lines.append(f"det(A) = {det}")
    if det == 0:
        lines.append("det(A) = 0 → обратной матрицы НЕ существует!")
        return "\n".join(lines)

    Ainv = A.inv()
    lines.append("")
    lines.append("A^(-1):")
    lines.append(str(Ainv))

    check = A * Ainv
    lines.append("")
    lines.append("Проверка A · A^(-1):")
    lines.append(str(check))

    n = A.shape[0]
    cof_matrix = sp.Matrix(n, n, lambda i, j: A.cofactor(i, j))
    adjugate = cof_matrix.T
    lines.append("")
    lines.append("Присоединённая матрица adj(A) = (A_ij)^T:")
    lines.append(str(adjugate))
    lines.append("")
    lines.append("A^(-1) = adj(A)/det(A):")
    lines.append(str(adjugate / det))
    return "\n".join(lines)


def calc_gauss(A, b):
    A = sp.Matrix(A)
    b = sp.Matrix(b)
    lines = []

    aug = A.row_join(b)
    lines.append("Расширенная матрица [A | b]:")
    lines.append(str(aug))

    rref, pivots = aug.rref()
    lines.append("")
    lines.append("Ступенчатый вид (rref):")
    lines.append(str(rref))
    lines.append(f"Ведущие столбцы (pivots): {pivots}")

    rank_A = A.rank()
    rank_aug = aug.rank()
    n = A.shape[1]
    lines.append("")
    lines.append(f"rank(A) = {rank_A}, rank(A|b) = {rank_aug}, неизвестных n = {n}")

    if rank_A != rank_aug:
        lines.append("→ Система НЕСОВМЕСТНА (решений нет)")
        return "\n".join(lines)
    elif rank_A == n:
        lines.append("→ Единственное решение:")
        x = A.solve(b)
        for i, val in enumerate(x):
            lines.append(f"   x{i+1} = {val}")
        return "\n".join(lines)
    else:
        lines.append("→ Бесконечно много решений (общее решение):")
        sol = sp.linsolve((A, b))
        lines.append(str(sol))
        return "\n".join(lines)


def calc_rank(A):
    A = sp.Matrix(A)
    rref, pivots = A.rref()
    lines = ["Ступенчатый вид:"]
    lines.append(str(rref))
    lines.append("")
    lines.append(f"rank(A) = {A.rank()}  (число ненулевых строк)")
    return "\n".join(lines)