# Problema das N‑Rainhas — Trabalho de Inteligência Artificial ✅

**Descrição**

Este README documenta o código `nQuens/nQuens.py`, desenvolvido como parte de um trabalho de **Inteligência Artificial** do curso de **Análise e Desenvolvimento de Sistemas**. O objetivo é implementar e comparar técnicas de busca (A* e Busca Gulosa) para resolver o problema das N‑rainhas.

---

## Estrutura do diretório 🔧

```
nQuens/
├─ nQuens.py        # Implementação dos algoritmos e utilitários
└─ README_nquens.md # Este arquivo (documentação específica)
```

---

## Como executar ▶️

Requisitos:
- Python 3.8+ (Windows, Linux, macOS)
- Apenas biblioteca padrão do Python

Execução:

```bash
python nQuens/nQuens.py
```

O programa solicitará que você digite o número de rainhas `n` e então executará A* e Busca Gulosa, exibindo se foi encontrada solução, número de expansões e tempo gasto.

---

## Descrição do algoritmo e implementação 💡

- Representação do estado: uma tupla `estado` onde o índice é a coluna e o valor é a linha da rainha naquela coluna. Ex.: `(0, 2, 4, ...)`.

- Heurística — `contage_de_pares_atacante(estado)`: conta o número de pares de rainhas que se atacam (mesma linha ou mesmas diagonais). Essa contagem é usada como função heurística `h` (quanto menor, melhor).

- A* (`A_estrela`): custo `g` = número de rainhas colocadas (profundidade), `h` = número de pares atacantes. A avaliação `f = g + h` guia a expansão. A implementação usa uma fila de prioridade (`heapq`) para os nós abertos e um dicionário `g_visitados` para controlar o melhor custo `g` conhecido para cada estado.

- Busca Gulosa (`busca_gulosa`): expande sempre o nó com menor `h` (ignora `g`). Usa um heap para escolher os nós e um conjunto `visitado` para evitar reexpansões.

- Função `mostrar_tabuleiro` apresenta a solução de forma visual (linha por linha) quando encontrada.

---

## Métricas e experimentos 📊

O código fornece a função `executar_experimentos` que executa A* e Busca Gulosa para vários valores de `n` e imprime:
- Se foi encontrada solução
- Número de expansões
- Tempo gasto (segundos)

Observações gerais:
- A* tende a ser **completa** e encontra solução sempre que a heurística e o custo guiam eficientemente, mas pode exigir muitas expansões para `n` grandes.
- Busca Gulosa é tipicamente mais rápida em termos de expansões, mas **não é completa** e pode falhar em encontrar solução mesmo quando ela existe.

---

## Exemplo de uso 🔍

1. Execute `python nQuens/nQuens.py` e digite `8` quando solicitado.
2. O programa exibirá o resultado do A* e da Busca Gulosa e, para `n` pequenos, mostrará o tabuleiro solução.

---

## Informações do trabalho 📝

**Trabalho:** Problema das N‑rainhas — A* e Busca Gulosa

**Disciplina:** Inteligência Artificial

**Curso:** Análise e Desenvolvimento de Sistemas (ADS)

**Autor:** Antonio Matheus  

---