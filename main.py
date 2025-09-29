def sarrus_recursive(matrix, row=0, cols=None, sign=1):
    if cols is None:
        cols = list(range(3))
    if row == 3:
        prod = 1
        for r, c in enumerate(cols):
            prod *= matrix[r][c]
        return sign * prod
    det = 0
    for i in range(3):
        if i not in cols:
            continue
        new_cols = cols.copy()
        new_cols.remove(i)
        det += sarrus_recursive(matrix, row + 1, new_cols, sign)
    return det

def sarrus_iterative(matrix):
    det = 0
    # Diagonals from top-left to bottom-right
    for i in range(3):
        prod = 1
        for j in range(3):
            prod *= matrix[j][(i + j) % 3]
        det += prod
    # Diagonals from top-right to bottom-left
    for i in range(3):
        prod = 1
        for j in range(3):
            prod *= matrix[j][(i - j) % 3]
        det -= prod
    return det

# Ejemplo de uso:
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Determinante (recursivo):", sarrus_recursive(matriz))
print("Determinante (iterativo):", sarrus_iterative(matriz))