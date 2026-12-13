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
- euler_cycle(graph, directed=False)
- hamiltonian_cycle(graph, directed=False)
- is_bipartite(graph)
- are_isomorphic(graph1, graph2, directed=False)
- three_coloring(graph)
- is_connected(graph, directed=False)
- is_weakly_connected(graph)

Граф зберігається як словник {вершина: set сусідів}, у csv кожен рядок це ребро `a,b`

## Запуск програми:

### python main.py examples/k4.csv --euler --hamilton
- K4: ейлерового циклу немає, гамільтонів є
### python main.py examples/triangle.csv --directed --connected --weakly
- Орієнтований трикутник: сильно і слабко зв'язний
### python main.py examples/triangle_tail.csv --isomorphic examples/triangle.csv
- Графи не ізоморфні (False)

## Алгоритми:

- Ейлерів цикл -
- Гамільтонів цикл -
- Дводольність -
- Ізоморфізм -
- Розфарбування графа в 3 кольори -
- Зв'язність графа -

## TODO
- читання/запис
- обов'язковий функціонал
- тести
- звіт
