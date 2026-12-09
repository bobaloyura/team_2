"""
Модуль для перевірки зв'язності графів
"""


def get_visited(graph: dict[int, set[int]], start: int) -> set[int]:
    """
    Знаходить всі вершини, до яких можна дійти з start
    """
    visited = {start}
    to_visit = [start]

    while to_visit:
        current = to_visit.pop()
        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                to_visit.append(neighbour)
    return visited


def is_connected(graph: dict[int, set[int]], directed: bool = False) -> bool:
    """
    Перевіряє, чи граф є зв'язним.

    Перевіряє зв'язність для неорієнтованого графа і
    перевіряє сильну зв'язність для орієнтованого графа.
    Для порожнього графа повертає False

    >>> is_connected({})
    False
    >>> is_connected({1: set()})
    True
    >>> is_connected({1: {2}, 2: {3}, 3: {1}}, directed=True)
    True
    >>> is_connected({1: {2}, 2: {3}, 3: set()}, directed=True)
    False
    """
    if not graph:
        return False

    start = list(graph.keys())[0]
    visited = get_visited(graph, start)

    if len(visited) != len(graph):
        return False
    if not directed:
        return True

    reverse_graph = {}
    for vert in graph:
        reverse_graph[vert] = set()

    for vert, neighbours in graph.items():
        for neighbour in neighbours:
            reverse_graph[neighbour].add(vert)

    reverse_visited = get_visited(reverse_graph, start)
    return len(reverse_visited) == len(graph)


def is_weakly_connected(graph: dict[int, set[int]]) -> bool:
    """
    Перевіряє, чи є орієнтований граф слабко зв'язаним.
    Для порожнього графа повертає False

    >>> is_weakly_connected({})
    False
    >>> is_weakly_connected({1: {2}, 2: {3}, 3: set()})
    True
    >>> is_weakly_connected({1: {3}, 2: set(), 3: {1}})
    False
    """
    if not graph:
        return False

    new_graph = {}
    for vert in graph:
        new_graph[vert] = set()

    for vert, neighbours in graph.items():
        for neighbour in neighbours:
            new_graph[vert].add(neighbour)
            new_graph.setdefault(neighbour, set())
            new_graph[neighbour].add(vert)
    return is_connected(new_graph)
