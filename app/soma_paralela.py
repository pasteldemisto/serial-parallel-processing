# soma_paralela.py
import multiprocessing

def worker(args):
    linha_a, linha_b = args
    return [a + b for a, b in zip(linha_a, linha_b)]

def soma_paralela(A, B, pool):
    linhas = len(A)
    tarefas = [(A[i], B[i]) for i in range(linhas)]
    return pool.map(worker, tarefas)