# Бiблiотека для роботи з графами

Проєкт з дискретної математики команди №2

## Розподіл

- Ігнатович Анастасія - читання графа з файлу, ейлерів цикл
- Бобало Юрій - дводольність
- Ковалко Захар - ізоморфізм
- Жаворонков Юрій - гамільтонів цикл, зв'язність
- Левінський Михайло - розфарбування в 3 кольори, запис графа у файл

## Функції

- read_graph(path, directed=False)
- write_graph(graph, path, directed=False)
- euler_cycle(graph)
- hamiltonian_cycle(graph, directed=False)
- is_bipartite(graph)
- are_isomorphic(graph1, graph2, directed=False)
- three_coloring(graph)
- is_connected(graph, directed=False)
- is_weakly_connected(graph)

граф зберігається як словник {вершина: set сусідів}, у csv кожен рядок це ребро `a,b`

## TODO

- читання/запис
- обов'язковий функціонал
- тести
- звіт
