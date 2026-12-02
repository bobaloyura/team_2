# team_2

Проєкт з дискретки, графи.

## Розподіл

- Anastasia - читання графа з файлу, ейлерів цикл
- Юра - дводольність
- Тойво - ізоморфізм
- veneoti - гамільтонів цикл
- Misha - розфарбування в 3 кольори, запис графа у файл

## Функції

- read_graph(path, directed=False)
- write_graph(graph, path, directed=False)
- euler_cycle(graph)
- hamiltonian_cycle(graph)
- is_bipartite(graph)
- are_isomorphic(graph1, graph2)
- three_coloring(graph)

граф зберігаємо як словник {вершина: set сусідів}, у csv кожен рядок це ребро `a,b`

## Запуск

```
python3 main.py examples/triangle.csv --coloring
```

## TODO

- читання/запис
- алгоритми
- тести
- звіт

дедлайн 10.12
