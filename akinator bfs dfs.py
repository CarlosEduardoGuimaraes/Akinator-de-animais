from collections import deque

# Classe do nó
class Node:
    def __init__(self, pergunta=None, animal=None):
        self.pergunta = pergunta
        self.animal = animal
        self.sim = None
        self.nao = None


# Construção da árvore
def construir_arvore():
    raiz = Node("O animal é mamífero?")

    raiz.sim = Node("Ele é doméstico?")
    raiz.nao = Node("Ele vive na água?")

    # Mamíferos
    raiz.sim.sim = Node("Ele late?")
    raiz.sim.nao = Node("Ele é grande?")

    raiz.sim.sim.sim = Node(animal="Cachorro")
    raiz.sim.sim.nao = Node(animal="Gato")

    raiz.sim.nao.sim = Node(animal="Elefante")
    raiz.sim.nao.nao = Node(animal="Rato")

    # Não mamíferos
    raiz.nao.sim = Node("Ele é perigoso?")
    raiz.nao.nao = Node("Ele voa?")

    raiz.nao.sim.sim = Node(animal="Tubarão")
    raiz.nao.sim.nao = Node(animal="Peixe")

    raiz.nao.nao.sim = Node(animal="Águia")
    raiz.nao.nao.nao = Node(animal="Lagarto")

    return raiz


# DFS - coleta caminho baseado nas respostas
def jogar_dfs(no, caminho):
    if no.animal:
        return no

    resposta = input(no.pergunta + " (s/n): ").lower()

    if resposta == 's':
        caminho.append((no, 's'))
        return jogar_dfs(no.sim, caminho)
    else:
        caminho.append((no, 'n'))
        return jogar_dfs(no.nao, caminho)


# BFS - tenta encontrar o animal com base nas respostas dadas
def buscar_bfs(raiz, caminho):
    fila = deque([(raiz, [])])

    while fila:
        no, historico = fila.popleft()

        # Se chegou em um animal
        if no.animal:
            if historico == caminho:
                return no
            continue

        # Expandir filhos
        if no.sim:
            fila.append((no.sim, historico + [(no, 's')]))
        if no.nao:
            fila.append((no.nao, historico + [(no, 'n')]))

    return None


def main():
    arvore = construir_arvore()

    print("Pense em um animal.\n")

    caminho = []

    # DFS conduz o jogo
    resultado_dfs = jogar_dfs(arvore, caminho)

    print("\nResultado usando DFS:")
    print("Animal encontrado:", resultado_dfs.animal)

    # BFS tenta encontrar o mesmo resultado
    resultado_bfs = buscar_bfs(arvore, caminho)

    print("\nResultado usando BFS:")
    if resultado_bfs:
        print("Animal encontrado:", resultado_bfs.animal)
    else:
        print("Animal não encontrado.")

    # Comparação
    print("\nComparação:")
    if resultado_bfs and resultado_bfs.animal == resultado_dfs.animal:
        print("DFS e BFS chegaram ao mesmo resultado.")
    else:
        print("Resultados diferentes.")


if __name__ == "__main__":
    main()