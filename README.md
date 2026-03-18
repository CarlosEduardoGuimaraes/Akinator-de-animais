# Sistema de Adivinhação de Animais com DFS e BFS

## Descrição

Este projeto apresenta um sistema simples de adivinhação de animais
desenvolvido em Python, inspirado na lógica de jogos de perguntas e
respostas. A ideia central é utilizar uma árvore de decisão para
representar diferentes possibilidades e, a partir disso, conduzir o
usuário até um resultado com base nas respostas fornecidas.

Durante a execução, o sistema pede que o usuário pense em um animal e,
em seguida, começa a fazer perguntas que devem ser respondidas com "s"
para sim ou "n" para não. Essas respostas guiam o percurso dentro da
árvore, seguindo um caminho específico até chegar a um animal
correspondente. Esse processo é realizado utilizando o algoritmo de
busca em profundidade, conhecido como DFS, que percorre a estrutura de
forma direta até encontrar um resultado.

Depois disso, o sistema utiliza o algoritmo de busca em largura, o BFS,
para percorrer toda a árvore e verificar se o mesmo caminho seguido
anteriormente também leva ao mesmo animal. Dessa forma, é possível
comparar na prática como os dois algoritmos funcionam e observar que,
apesar de seguirem estratégias diferentes, podem chegar ao mesmo
resultado.

O projeto foi pensado com foco educacional, servindo como uma forma
prática de entender estruturas de dados, especialmente árvores, e também
de visualizar o funcionamento de algoritmos clássicos de busca. A
implementação é simples, mas suficiente para demonstrar claramente os
conceitos envolvidos.

Para executar o sistema, basta ter o Python instalado e rodar o arquivo
do código. A interação acontece diretamente no terminal, de forma
intuitiva.

## Autor

Carlos Eduardo de Almeida Guimarães
