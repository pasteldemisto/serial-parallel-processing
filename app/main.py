import time
import multiprocessing
from matrizes import create_matrix
from soma_serial import soma_serial
from soma_paralela import soma_paralela

TAMANHO = 5000
REPETICOES = 10

if __name__ == '__main__':
    
    print(f'Gerando matrizes {TAMANHO}x{TAMANHO}...')
    A = create_matrix(TAMANHO, TAMANHO)
    B = create_matrix(TAMANHO, TAMANHO)
    print(f'Quantidade de Cores disponíveis: {multiprocessing.cpu_count()}')
    print('-=' * 20)

    # --- SERIAL ---
    print(f'Executando serial ({REPETICOES} execuções)...')
    tempos_serial = []
    for _ in range(REPETICOES):
        inicio = time.time()
        resultado_serial = soma_serial(A, B)
        tempos_serial.append(time.time() - inicio)

    media_serial = sum(tempos_serial) / len(tempos_serial)
    print(f'Tempo médio:  {media_serial:.4f}s')
    print(f'Tempo mínimo: {min(tempos_serial):.4f}s')
    print(f'Tempo máximo: {max(tempos_serial):.4f}s')
    print('-=' * 20)

    # --- PARALELO ---
    print(f'Executando paralelo ({REPETICOES} execuções)...')
    tempos_paralelo = []
    with multiprocessing.Pool() as pool:
        for _ in range(REPETICOES):
            inicio = time.time()
            resultado_paralelo = soma_paralela(A, B, pool)
            tempos_paralelo.append(time.time() - inicio)

    media_paralelo = sum(tempos_paralelo) / len(tempos_paralelo)
    print(f'Tempo médio:  {media_paralelo:.4f}s')
    print(f'Tempo mínimo: {min(tempos_paralelo):.4f}s')
    print(f'Tempo máximo: {max(tempos_paralelo):.4f}s')
    print('-=' * 20)

    # --- VALIDAÇÃO ---
    print('Validando resultados...')
    if resultado_serial == resultado_paralelo:
        print('SUCESSO: os resultados serial e paralelo são idênticos!')
    else:
        print('ERRO: os resultados não batem. Verifique a implementação.')
    print('-=' * 20)

    # --- SPEEDUP ---
    speedup = media_serial / media_paralelo
    print(f'Speedup: {speedup:.2f}x')
    if speedup > 1:
        print(f'O paralelo foi {speedup:.2f}x mais rápido que o serial.')
    else:
        print(f'O serial foi mais rápido. Overhead do multiprocessing superou o ganho.')