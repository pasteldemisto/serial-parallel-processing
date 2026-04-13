# Computação Paralela e Concorrente

Trabalho da disciplina de Computação Paralela e Concorrente da Unifor.
Implementação de soma de matrizes em modo serial e paralelo, aplicando a Metodologia de Foster.

## Objetivo

Comparar o desempenho de uma mesma operação (soma de matrizes) executada de forma
sequencial e paralelizada, medindo o tempo de execução e calculando o speedup obtido.

## Tecnologias

- Python 3.12
- multiprocessing (stdlib)
- Metodologia de Foster (PCAM)

## Estrutura do projeto

```
app/
├── matrizes.py       # Geração das matrizes aleatórias
├── soma_serial.py    # Soma de matrizes de forma sequencial
├── soma_paralela.py  # Soma de matrizes com multiprocessing
└── main.py           # Execução, medição de tempo, validação e speedup
```

## Como executar

**1. Clone o repositório**
```bash
git clone https://github.com/pasteldemisto/serial-parallel-processing
cd serial-parallel-processing
```

**2. Crie e ative o ambiente virtual**
```bash
python -m venv env
env\Scripts\activate
```

**3. Execute**
```bash
cd app
py main.py
```

## Resultados obtidos

Testes executados com 10 repetições cada, em uma máquina com 4 núcleos disponíveis.

| Tamanho | Tempo Serial | Tempo Paralelo | Speedup | Observação |
|---|---|---|---|---|
| 50x50 | ~0.0000s | 0.0417s | 0.00x | Overhead domina completamente |
| 500x500 | 0.0725s | 0.0705s | 1.03x | Quase empatado |
| 1000x1000 | 0.1829s | 0.1687s | 1.08x | Paralelo começa a ganhar |
| 2000x2000 | 0.7064s | 0.5740s | 1.23x | Ponto ótimo de desempenho |
| 5000x5000 | 4.3888s | 4.1525s | 1.06x | Speedup começa a cair |
| 10000x10000 | 19.5378s | 18.5516s | 1.05x | Overhead de serialização domina |

### Análise dos resultados

Os resultados evidenciam duas fases distintas:

**Fase 1 - crescimento do speedup (50 até 2000):** conforme o volume de dados aumenta,
o ganho do paralelismo supera o overhead de criação e gerenciamento dos processos.
O ponto ótimo foi atingido em 2000x2000, com speedup de 1.23x.

**Fase 2 - queda do speedup (2000 até 10000):** matrizes muito grandes precisam ser
serializadas (via pickle) para serem enviadas entre processos, já que o multiprocessing
não compartilha memória diretamente. Esse custo de comunicação cresce com o tamanho
da matriz e reduz o ganho real do paralelismo.

Esse comportamento é previsto pela **Lei de Amdahl**, que estabelece que o speedup
máximo de um programa paralelo é limitado pela fração serial do código, incluindo
o overhead de comunicação entre processos.

## Metodologia de Foster (PCAM)

- **Particionamento** - cada linha da matriz é uma tarefa independente
- **Comunicação** - tarefas não trocam dados entre si durante a execução
- **Aglomeração** - linhas agrupadas em lotes pelo Pool automaticamente
- **Mapeamento** - lotes distribuídos entre os 4 núcleos disponíveis via pool.map
