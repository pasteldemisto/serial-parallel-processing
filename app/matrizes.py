import random

def create_matrix(rows, columns):
    """Gera uma matriz IxJ preenchida com números inteiros aleatórios de 0 a 100."""
    return [[random.randint(0, 100) for _ in range(rows)] for _ in range(columns)]