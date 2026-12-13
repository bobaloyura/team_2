"""
Функцiя приймає граф та перевiряє чи є вiн дводольним.
Повертає булеве значення
Автор - Бобало Юрій"""


def is_bipartite(graph: dict) -> bool:
    """Функцiя приймає граф та перевiряє чи є вiн дводольним.
    Повертає булеве значення
    Args:
        graph (dict): неорiєнтований граф у виглядi спискiв сумiжностi.
            Ключ - вершина, значення - список її сусiдiв. Кожна вершина
            має бути ключем, а кожне ребро записане в обох списках.

    Returns:
        bool: True, якщо граф дводольний, iнакше False.
    Examples:

    Порожнiй граф та одна вершина:
    >>> is_bipartite({})
    True
    >>> is_bipartite({1: []})
    True

    Одне ребро та "зiрка":
    >>> is_bipartite({1: [2], 2: [1]})
    True
    >>> is_bipartite({1: [2, 3], 2: [1], 3: [1]})
    True

    Цикл парної довжини та повний дводольний граф K(2,3):
    >>> is_bipartite({1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [3, 1]})
    True
    >>> is_bipartite({1: [3, 4, 5], 2: [3, 4, 5], 3: [1, 2], 4: [1, 2], 5: [1, 2]})
    True

    Цикли непарної довжини та петля:
    >>> is_bipartite({1: [2, 3], 2: [1, 3], 3: [1, 2]})
    False
    >>> is_bipartite({1: [2, 5], 2: [1, 3], 3: [2, 4], 4: [3, 5], 5: [4, 1]})
    False
    >>> is_bipartite({1: [1]})
    False

    Незв'язнi графи:
    >>> is_bipartite({1: [2], 2: [1], 3: []})
    True
    >>> is_bipartite({1: [2], 2: [1], 3: [4, 5], 4: [3, 5], 5: [3, 4]})
    False

    Вершини не обов'язково числа:
    >>> is_bipartite({"a": ["b"], "b": ["a"]})
    True
    """
    red = set()
    blue = set()

    for start in graph:
        if start in red or start in blue:
            continue

        red.add(start)

        stack = [start]

        while len(stack) > 0:
            current = stack.pop()
            is_red = current in red
            neigbors = graph[current]
            for neigbor in neigbors:
                if is_red and neigbor in red:
                    return False
                if not is_red and neigbor in blue:
                    return False

                if is_red and neigbor not in red and neigbor not in blue:
                    blue.add(neigbor)
                    stack.append(neigbor)

                elif neigbor not in red and neigbor not in blue:
                    red.add(neigbor)
                    stack.append(neigbor)

    return True


if __name__ == "__main__":
    import doctest

    print(doctest.testmod())
