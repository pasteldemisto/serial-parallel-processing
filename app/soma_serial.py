def soma_serial(A, B):
    """Soma de Matrizes elemento por elemento."""
    
    rows = len(A)
    columns = len(A[0])

    C = [[0] * columns for _ in range(rows)]

    for i in range(rows):
        for j in range(rows):
            C[i][j] = A[i][j] + B[i][j]

    return C