# Бібліотека для роботи з графами

Проєкт з дискретної математики команди №2.

## Розподіл роботи

- Ігнатович Анастасія - читання графа з файлу, ейлерів цикл
- Бобало Юрій - дводольність
- Ковалко Захар - ізоморфізм
- Жаворонков Юрій - гамільтонів цикл, зв'язність
- Левінський Михайло - розфарбування в 3 кольори, запис графа у файл

## Функції

- `read_graph(path, directed=False)` - читає граф з csv файлу
- `write_graph(graph, path, directed=False)` - записує граф у csv файл
- `euler_cycle(graph, directed=False)` - шукає ейлерів цикл
- `hamiltonian_cycle(graph, directed=False)` - шукає гамільтонів цикл
- `is_bipartite(graph)` - перевіряє дводольність
- `are_isomorphic(graph1, graph2, directed=False)` - перевіряє ізоморфність
- `three_coloring(graph)` - розфарбовує граф у 3 кольори
- `is_connected(graph, directed=False)` - перевіряє зв'язність
- `is_weakly_connected(graph)` - перевіряє слабку зв'язність

Граф зберігається як словник `{вершина: множина сусідів}`. У csv кожен рядок - це ребро `a,b`, вершини - цілі числа.

## Запуск програми

K4: ейлерового циклу немає, гамільтонів є
```
python main.py examples/k4.csv --euler --hamilton
```

Орієнтований трикутник: сильно і слабко зв'язний
```
python main.py examples/triangle.csv --directed --connected --weakly
```

Графи не ізоморфні
```
python main.py examples/triangle_tail.csv --isomorphic examples/triangle.csv
```

Розфарбування, дводольність і запис графа у файл
```
python main.py examples/triangle.csv --coloring --bipartite -o result.csv
```

Усі параметри
```
python main.py --help
```

## Алгоритми

### Ейлерів цикл


### Гамільтонів цикл


### Дводольність
Перевіряє, чи є неорієнтований граф дводольним, за допомогою **обходу в глибину (DFS)**.

### Ізоморфізм


### Розфарбування в 3 кольори


### Зв'язність


## Тестування

```
python -m doctest euler.py graph_io.py hamilton.py coloring.py bipartite.py connectivity.py isomorphism.py
```

## Враження та фідбек
