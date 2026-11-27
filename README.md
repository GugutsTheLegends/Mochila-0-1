# Problema da Mochila 0-1: Guloso × Programação Dinâmica

Projeto de Aplicação da disciplina **Projeto e Análise de Algoritmos**.

Implementa duas estratégias para o Problema da Mochila 0-1 (cada item é levado inteiro ou deixado para trás) e compara os resultados:

| | Guloso | Programação Dinâmica |
|---|---|---|
| Ideia | Pega primeiro os itens com maior valor/peso | Tabela `dp[i][w]` com o melhor valor para cada prefixo de itens e capacidade |
| Garante o ótimo? | Não | Sim |
| Tempo | O(n log n) | O(n · W) |
| Memória | O(n) | O(n · W) |

## Como executar

Requer apenas Python 3.8+ (sem bibliotecas externas).

```bash
python mochila.py              # teste prático: guloso é enganado, PD acerta
python mochila.py --benchmark  # compara tempo e memória em instâncias maiores
```

Para regenerar o relatório em PDF (requer `pip install reportlab`):

```bash
# edite INTEGRANTES e LINK_GITHUB no topo do arquivo antes
python gerar_relatorio.py
```

## Teste prático (capacidade = 50 kg)

| Item | Peso (kg) | Valor (R$) | Valor/Peso |
|---|---|---|---|
| Notebook | 10 | 60 | 6,00 |
| Câmera | 20 | 100 | 5,00 |
| Joias | 30 | 120 | 4,00 |
| Violão | 40 | 80 | 2,00 |
| Monitor | 45 | 90 | 2,00 |
| Mala de roupas | 35 | 63 | 1,80 |
| Cobertor | 25 | 40 | 1,60 |

| Algoritmo | Itens | Peso | Valor |
|---|---|---|---|
| Guloso | Notebook, Câmera | 30 kg | R$ 160 |
| Programação Dinâmica | Câmera, Joias | 50 kg | **R$ 220** |

O guloso pega o Notebook e a Câmera (melhores razões), e as Joias deixam de caber. A PD descobre que abrir mão do Notebook permite levar Câmera + Joias e encher a mochila com R$ 60 a mais.

## Arquivos

- `mochila.py`: os dois algoritmos, o teste prático e o benchmark
- `gerar_relatorio.py`: gera `relatorio_mochila.pdf` com os resultados reais do código
- `relatorio_mochila.pdf`: relatório da entrega

## Integrantes

- Nome 1
- Nome 2
- Nome 3
