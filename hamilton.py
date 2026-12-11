"""
Модуль для знаходження Гамільтонового циклу у графі.
"""


def hamiltonian_cycle(
    graph: dict[int, set[int]], directed: bool = False
) -> list[int] | str:
    """
    Знаходить Гамільтоновий цикл у графі.

    Повертає список вершин, що утворюють Гамільтоновий цикл (дублює початкову вершину в кінці),
    або "Гамільтоновий цикл відсутній" якщо циклу не існує.
    Args:
        graph(dict): Граф у вигляді словника суміжності
        directed(bool): Прапорець орієнтованості графа(за замовченням False)
    Returns:
        list[int] | str: Список вершин, що утворюють Гамільтоновий цикл
        (з початковою вершиною в кінці), або "Гамільтоновий цикл відсутній",
        якщо циклу не існує.

    >>> hamiltonian_cycle({})
    'Гамільтоновий цикл відсутній'
    >>> hamiltonian_cycle({1: {2}, 2: {1}}, directed=True)
    [1, 2, 1]
    >>> hamiltonian_cycle({1: {2}, 2: {1}}, directed=False)
    'Гамільтоновий цикл відсутній'
    >>> hamiltonian_cycle({1: {2, 4}, 2: {1, 3}, 3: {2, 4}, 4: {1, 3}})
    [1, 2, 3, 4, 1]
    """
    vert_am = len(graph)

    if vert_am == 0 or (not directed and vert_am < 3) or (directed and vert_am < 2):
        return "Гамільтоновий цикл відсутній"

    start = list(graph.keys())[0]
    path = [start]

    def hamilt_helper(current: int) -> bool:
        if len(path) == vert_am:
            if start in graph[current]:
                path.append(start)
                return True
            return False
        for neighbour in graph[current]:
            if neighbour not in path:
                path.append(neighbour)
                if hamilt_helper(neighbour):
                    return True
                path.pop()
        return False

    if hamilt_helper(start):
        return path
    return "Гамільтоновий цикл відсутній"
