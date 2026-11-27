"""
Problema da Mochila 0-1: Algoritmo Guloso x Programação Dinâmica
Disciplina: Projeto e Análise de Algoritmos

Uso:
    python mochila.py              # roda o teste prático (itens do relatório)
    python mochila.py --benchmark  # compara tempo e memória em instâncias grandes
"""

import random
import sys
import time
import tracemalloc
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    nome: str
    peso: int    # inteiro (kg), necessário para indexar a tabela da PD
    valor: int   # valor financeiro (R$)

    @property
    def razao(self) -> float:
        return self.valor / self.peso


# ---------------------------------------------------------------------------
# Abordagem 1: Algoritmo Guloso
# ---------------------------------------------------------------------------
def mochila_gulosa(itens, capacidade):
    """
    Ordena os itens pela razão valor/peso (maior primeiro) e vai colocando
    na mochila cada item que ainda couber. Nunca volta atrás.

    Complexidade: O(n log n) em tempo (por causa da ordenação), O(n) em espaço.
    NÃO garante a solução ótima.
    """
    ordenados = sorted(itens, key=lambda it: it.razao, reverse=True)
    escolhidos, peso_total, valor_total = [], 0, 0

    for it in ordenados:
        if peso_total + it.peso <= capacidade:
            escolhidos.append(it)
            peso_total += it.peso
            valor_total += it.valor

    return valor_total, peso_total, escolhidos


# ---------------------------------------------------------------------------
# Abordagem 2: Programação Dinâmica
# ---------------------------------------------------------------------------
def mochila_dp(itens, capacidade, retornar_tabela=False):
    """
    Constrói a tabela dp[i][w] = melhor valor possível usando apenas os
    primeiros i itens com uma mochila de capacidade w.

        dp[i][w] = dp[i-1][w]                                   se peso_i > w
        dp[i][w] = max(dp[i-1][w], valor_i + dp[i-1][w-peso_i]) caso contrário

    Depois reconstrói quais itens foram escolhidos percorrendo a tabela
    de trás para frente.

    Complexidade: O(n * W) em tempo e em espaço (W = capacidade).
    Garante a solução ótima.
    """
    n = len(itens)
    dp = [[0] * (capacidade + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        it = itens[i - 1]
        for w in range(capacidade + 1):
            dp[i][w] = dp[i - 1][w]                       # não leva o item (0)
            if it.peso <= w:
                levando = it.valor + dp[i - 1][w - it.peso]  # leva o item (1)
                if levando > dp[i][w]:
                    dp[i][w] = levando

    # Reconstrução da solução
    escolhidos, w = [], capacidade
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:      # o item i foi necessário
            escolhidos.append(itens[i - 1])
            w -= itens[i - 1].peso
    escolhidos.reverse()

    peso_total = sum(it.peso for it in escolhidos)
    resultado = (dp[n][capacidade], peso_total, escolhidos)
    return (*resultado, dp) if retornar_tabela else resultado


# ---------------------------------------------------------------------------
# Teste prático (os mesmos itens do relatório em PDF)
# ---------------------------------------------------------------------------
CAPACIDADE_TESTE = 50

ITENS_TESTE = [
    Item("Notebook",       10,  60),
    Item("Câmera",         20, 100),
    Item("Joias",          30, 120),
    Item("Violão",         40,  80),
    Item("Monitor",        45,  90),
    Item("Mala de roupas", 35,  63),
    Item("Cobertor",       25,  40),
]


def mostrar(titulo, resultado):
    valor, peso, escolhidos = resultado
    print(f"\n{titulo}")
    print("-" * len(titulo))
    for it in escolhidos:
        print(f"  + {it.nome:<15} peso={it.peso:>2} kg  valor=R$ {it.valor}")
    print(f"  Peso total : {peso} kg")
    print(f"  Valor total: R$ {valor}")


def teste_pratico():
    print(f"Capacidade da mochila: {CAPACIDADE_TESTE} kg\n")
    print(f"{'Item':<16}{'Peso (kg)':>10}{'Valor (R$)':>12}{'Valor/Peso':>12}")
    for it in ITENS_TESTE:
        print(f"{it.nome:<16}{it.peso:>10}{it.valor:>12}{it.razao:>12.2f}")

    guloso = mochila_gulosa(ITENS_TESTE, CAPACIDADE_TESTE)
    dinamico = mochila_dp(ITENS_TESTE, CAPACIDADE_TESTE)

    mostrar("Algoritmo Guloso (maior valor/peso primeiro)", guloso)
    mostrar("Programação Dinâmica", dinamico)

    print("\nComparação")
    print("----------")
    print(f"  Guloso   : R$ {guloso[0]}")
    print(f"  PD       : R$ {dinamico[0]}")
    if guloso[0] < dinamico[0]:
        perda = dinamico[0] - guloso[0]
        pct = 100 * perda / dinamico[0]
        print(f"  O guloso foi ENGANADO: perdeu R$ {perda} ({pct:.1f}% do ótimo).")
    else:
        print("  Neste caso o guloso encontrou o ótimo.")


# ---------------------------------------------------------------------------
# Benchmark opcional: tempo e memória
# ---------------------------------------------------------------------------
def benchmark():
    random.seed(42)
    print(f"{'n':>6}{'W':>8} | {'Guloso (ms)':>12}{'PD (ms)':>10} | "
          f"{'Mem guloso':>11}{'Mem PD':>11} | {'Valor G':>8}{'Valor PD':>9}")
    for n, W in [(50, 500), (200, 2000), (500, 5000)]:
        itens = [Item(f"i{k}", random.randint(1, 100), random.randint(1, 500))
                 for k in range(n)]

        tracemalloc.start()
        t0 = time.perf_counter()
        g = mochila_gulosa(itens, W)
        tg = (time.perf_counter() - t0) * 1000
        mg = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()

        tracemalloc.start()
        t0 = time.perf_counter()
        d = mochila_dp(itens, W)
        td = (time.perf_counter() - t0) * 1000
        md = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()

        print(f"{n:>6}{W:>8} | {tg:>12.3f}{td:>10.1f} | "
              f"{mg/1024:>8.1f} KB{md/1024:>8.0f} KB | {g[0]:>8}{d[0]:>9}")


if __name__ == "__main__":
    if "--benchmark" in sys.argv:
        benchmark()
    else:
        teste_pratico()
