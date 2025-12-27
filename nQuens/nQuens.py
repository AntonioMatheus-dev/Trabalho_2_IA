import time
import heapq
from collections import defaultdict
import matplotlib.pyplot as plt

# Essa função calcula ou prepara para calcular quantos pares de rainha se atacam
def contage_de_pares_atacante(estado):
    k = len(estado)
    if k <= 1:
        return 0
    
    contagem_linha = defaultdict(int)# Quantas rainhas existem em cada linha
    diag1_contagem = defaultdict(int)# Quantas rainhas existem na diagonal negativa
    diag2_contagem = defaultdict(int)# Quantas rainhas existem na diagonal positiva
    
    for c, r in enumerate(estado):
        contagem_linha[r] += 1 #conta quantas rainhas tem na mesma linha
        diag1_contagem [r - c] +=1 # quantas rainhas tem na diagonal negativa
        diag2_contagem [r + c] +=1 # quantas rainhas tem na diagonal positiva
        
        # A função calcula quantos pares podem ser formados a partir de contagem de itens
    def pares(contagem):
        return contagem * (contagem - 1)//2
    
    total  = 0
    for cnt in contagem_linha.values():
        total += pares(cnt)
    for cnt in diag1_contagem.values():
        total += pares(cnt)
    for cnt in diag2_contagem.values():
        total += pares(cnt)
        
    return total

def encontrado(estado, n):
    return len(estado) == n and contage_de_pares_atacante(estado) == 0

def sucessores(estado, n):
    col = len(estado)
    if col >= n:
        return []

    # Linhas e diagonais já ocupadas/atacadas
    linhas_ocupadas = set(estado)
    diag1_ocupadas = set()
    diag2_ocupadas = set()
    for c, r in enumerate(estado):
        diag1_ocupadas.add(r - c)
        diag2_ocupadas.add(r + c)

    for linha in range(n):
        if linha in linhas_ocupadas:
            continue
        if (linha - col) in diag1_ocupadas:
            continue
        if (linha + col) in diag2_ocupadas:
            continue
        yield estado + (linha,)

def A_estrela(n , expansao_maxima = None):
    iniciar_tempo = time.perf_counter()
    
    iniciar_estados = ()
    g_inicio = 0
    h_inicio = contage_de_pares_atacante(iniciar_estados)
    f_estados = g_inicio + h_inicio
    
    pilha_aberta = [(f_estados, g_inicio, iniciar_estados)]
    g_visitados = {iniciar_estados: g_inicio}
    
    expansoes = 0
    
    while pilha_aberta:
        f, g, estado = heapq.heappop(pilha_aberta)
        
        if expansao_maxima is not None and expansoes >= expansao_maxima:
            break
        
        # Se ja existe um g melhor, ignora este nó
        if g_visitados.get(estado, float("inf")) < g:
            continue
        
        expansoes += 1
        
        if encontrado(estado, n):
            passar = time.perf_counter() - iniciar_tempo
            
            return estado, expansoes, passar
        
        for suce in sucessores(estado, n):
            g_suce = g + 1 # custo de aresta = 1
            if g_suce < g_visitados.get(suce, float("inf")):
                g_visitados[suce] = g_suce
                h_suce = contage_de_pares_atacante(suce)
                f_suce = g_suce + h_suce
                heapq.heappush(pilha_aberta, (f_suce, g_suce, suce))
    passar= time.perf_counter() - iniciar_tempo
    return None, expansoes, passar

def busca_gulosa(n, expansao_maxima=None):
    
    iniciar_tempo = time.perf_counter()
    
    iniciar_estado = ()
    h_iniciado = contage_de_pares_atacante(iniciar_estado)
    
    # pilha de (h, estado)
    abrir_pilha = [(h_iniciado, iniciar_estado)]
    visitado = set([iniciar_estado])
    
    expansoes = 0
    
    while abrir_pilha:
        h, estado = heapq.heappop(abrir_pilha)
        
        if expansao_maxima is not None and expansoes >= expansao_maxima:
            break
        
        expansoes += 1
        
        if encontrado(estado, n):
            passar = time.perf_counter() - iniciar_tempo
            return estado, expansoes, passar
        
        for suce in sucessores (estado, n):
            if suce in visitado:
                continue
            visitado.add(suce)
            h_suce = contage_de_pares_atacante(suce)
            heapq.heappush(abrir_pilha, (h_suce, suce))
            
    passar = time.perf_counter() - iniciar_tempo
    return None, expansoes , passar

def mostrar_tabuleiro(solucao):
    if solucao is None:
        print("Nenhuma solução encontrada. ")
        return
    n = len(solucao)
    for r in range(n):
        linha = []
        for c in range(n):
            if c < len(solucao) and solucao[c] == r:
                linha.append(" Q ")
            else:
                linha.append("[ ]")
        print(" ".join(linha))
            
def executar_experimentos(ns=(8,80,800)):
    resultado = []
    
    for n in ns:
        print(f"\n===== n = {n} =====")
        
        # Pode ser necessário limitar expansões para n grandes
        max_exp = 5000
        
        print("A*: ")
        sol_a, exp_a, t_a = A_estrela(n, expansao_maxima=max_exp)
        print(f" Solução encontrada? {sol_a is not None}")
        print(f" Expansões: {exp_a}")
        print(f" Tempo (s): {t_a:.4f}")
        resultado.append(("A*",n,bool(sol_a), exp_a, t_a))
        
        print("Gulosa:")
        sol_g, exp_g, t_g = busca_gulosa(n, expansao_maxima=max_exp)
        print(f" Solução encontrada? {sol_g is not None}")
        print(f" Expansões: {exp_g}")
        print(f" Tempo (s): {t_g:.4f}")
        resultado.append(("Gulosa", n,bool(sol_g), exp_g, t_g))
        
          # Para n pequeno, pode imprimir o tabuleiro
        if n <= 8 and sol_a is not None:
            print("\nTabuleiro (A*):")
            mostrar_tabuleiro(sol_a)
        if n <= 8 and sol_g is not None:
            print("\nTabuleiro (Gulosa):")
            mostrar_tabuleiro(sol_g)
    return resultado


def gerar_graficos(resultados):
    # resultados: lista de tuplas (algoritmo, n, achou, expansoes, tempo)
    ns = sorted(set(r[1] for r in resultados))

    expansoes_a = []
    tempos_a = []
    expansoes_g = []
    tempos_g = []

    for n in ns:
        for alg, n_val, achou, exp, t in resultados:
            if n_val == n and alg == "A*":
                expansoes_a.append(exp)
                tempos_a.append(t)
            if n_val == n and alg == "Gulosa":
                expansoes_g.append(exp)
                tempos_g.append(t)

    # Gráfico de expansões
    plt.figure()
    plt.plot(ns, expansoes_a, marker='o', label='A* - expansões')
    plt.plot(ns, expansoes_g, marker='o', label='Gulosa - expansões')
    plt.xlabel('n (número de rainhas)')
    plt.ylabel('Número de expansões')
    plt.title('Expansões x n para A* e Busca Gulosa')
    plt.legend()
    plt.grid(True)
    plt.savefig('expansoes_vs_n.png')

    # Gráfico de tempos
    plt.figure()
    plt.plot(ns, tempos_a, marker='o', label='A* - tempo (s)')
    plt.plot(ns, tempos_g, marker='o', label='Gulosa - tempo (s)')
    plt.xlabel('n (número de rainhas)')
    plt.ylabel('Tempo (s)')
    plt.title('Tempo x n para A* e Busca Gulosa')
    plt.legend()
    plt.grid(True)
    plt.savefig('tempo_vs_n.png')


if __name__ == "__main__":
    # Entrada pelo usuário
    try:
        n = int(input("Digite o número de rainhas (n): ").strip())
    except Exception:
        print("Entrada inválida.")
        exit(1)

    print("\nExecutando A*...")
    sol_a, exp_a, t_a = A_estrela(n)
    print(f"A*: solução encontrada? {sol_a is not None}")
    print(f"A*: expansões = {exp_a}, tempo = {t_a:.4f} s")
    if n <= 20 and sol_a is not None:
        print("\nTabuleiro solução A*:")
        mostrar_tabuleiro(sol_a)

    print("\nExecutando Busca Gulosa...")
    sol_g, exp_g, t_g = busca_gulosa(n)
    print(f"Gulosa: solução encontrada? {sol_g is not None}")
    print(f"Gulosa: expansões = {exp_g}, tempo = {t_g:.4f} s")
    if n <= 20 and sol_g is not None:
        print("\nTabuleiro solução Gulosa:")
        mostrar_tabuleiro(sol_g)
    print("\n\n==== Executando experimentos para 8, 80, 800 rainhas ====")
    resultados = executar_experimentos((8, 80, 800))
    gerar_graficos(resultados)
    print("Gráficos gerados: 'expansoes_vs_n.png' e 'tempo_vs_n.png'")