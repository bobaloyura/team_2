"""Пошук ейлерового циклу за алгоритмом Флері"""

from connectivity import is_connected, is_weakly_connected


def is_euler_undirected(graph: dict) -> bool:
    """
    Перевіряє неорієнтований граф на виконання умови існування
    ейлерового циклу: степінь кожної вершини має бути парним.

    Args:
        graph (dict): Неорієнтований граф у вигляді словника суміжності.

    Returns:
        bool: True, якщо степінь кожної вершини парний, інакше False.

    >>> is_euler_undirected({0: {1, 2}, 1: {0, 2}, 2: {0, 1}})
    True
    >>> is_euler_undirected({0: {1}, 1: {0, 2}, 2: {1}})
    False
    >>> is_euler_undirected({0: set(), 1: set()})
    True
    """
    for vert in graph:
        deg = len(graph[vert]) + (1 if vert in graph[vert] else 0)
        if deg % 2 != 0:
            return False
    return True


def is_euler_directed(graph: dict) -> bool:
    """
    Перевіряє орієнтований граф на виконання умови існування
    ейлерового циклу: вхідний степінь кожної вершини має дорівнювати
    її вихідному степеню.

    Args:
        graph (dict): Орієнтований граф у вигляді словника суміжності.

    Returns:
        bool: True, якщо вхідний степінь кожної вершини дорівнює
        вихідному, інакше False.

    >>> is_euler_directed({0: {1}, 1: {2}, 2: {0}})
    True
    >>> is_euler_directed({0: {1, 2}, 1: {2}, 2: {0}})
    False
    >>> is_euler_directed({0: set(), 1: set()})
    True
    """
    for cur_vert in graph:
        in_vert = 0
        for verts in graph:
            if cur_vert in graph[verts]:
                in_vert += 1
        if in_vert != len(graph[cur_vert]):
            return False
    return True


def is_euler(graph: dict, directed=False) -> bool:
    """
    Перевіряє, чи задовольняє граф умови щодо степенів вершин,
    необхідні для існування ейлерового циклу, а також зв'язність графа.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        directed (bool): Тип графа. True, якщо граф орієнтований,
        False, якщо неорієнтований. За замовчуванням граф
        вважається неорієнтованим.

    Returns:
        bool: True, якщо всі вершини задовольняють відповідні умови
        щодо степенів, інакше False.

    >>> is_euler({0: {1, 2}, 1: {0, 2}, 2: {0, 1}})
    True
    >>> is_euler({0: {1}, 1: {2}, 2: {0}}, True)
    True
    >>> is_euler({0: {1}, 1: {0, 2}, 2: {1}})
    False
    """
    if directed:
        if not is_euler_directed(graph):
            return False
    else:
        if not is_euler_undirected(graph):
            return False
    linkes_graph = {vert: verties for vert, verties in graph.items() if len(graph[vert]) > 0}
    if not linkes_graph:
        return False
    if directed:
        return is_weakly_connected(linkes_graph)
    return is_connected(linkes_graph)


def remove_edge(graph: dict, from_vert: int, to_vert: int, directed: bool = False):
    """
    Видаляє ребро з графа.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        from_vert (int): Початкова вершина ребра.
        to_vert (int): Кінцева вершина ребра.
        directed (bool): Тип графа. True, якщо граф орієнтований,
        False, якщо неорієнтований. За замовчуванням граф
        вважається неорієнтованим.

    Returns:
        None: Функція змінює граф безпосередньо.

    >>> graph = {0: {1}, 1: {0}}
    >>> remove_edge(graph, 0, 1)
    >>> graph
    {0: set(), 1: set()}
    >>> graph = {0: {1}, 1: set()}
    >>> remove_edge(graph, 0, 1, True)
    >>> graph
    {0: set(), 1: set()}
    """
    if to_vert in graph[from_vert]:
        graph[from_vert].remove(to_vert)
    if not directed and from_vert in graph[to_vert]:
        graph[to_vert].remove(from_vert)


def add_edge(graph: dict, from_vert: int, to_vert: int, directed: bool = False):
    """
    Додає ребро до графа.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        from_vert (int): Початкова вершина ребра.
        to_vert (int): Кінцева вершина ребра.
        directed (bool): Тип графа. True, якщо граф орієнтований,
        False, якщо неорієнтований. За замовчуванням граф
        вважається неорієнтованим.

    Returns:
        None: Функція змінює граф безпосередньо.

    >>> graph = {0: set(), 1: set()}
    >>> add_edge(graph, 0, 1)
    >>> graph
    {0: {1}, 1: {0}}
    >>> graph = {0: set(), 1: set()}
    >>> add_edge(graph, 0, 1, True)
    >>> graph
    {0: {1}, 1: set()}
    """
    if to_vert not in graph[from_vert]:
        graph[from_vert].add(to_vert)
    if not directed and from_vert not in graph[to_vert]:
        graph[to_vert].add(from_vert)


def dfs(graph: dict, from_vert: int, visited: set):
    """
    Виконує рекурсивний обхід графа в глибину.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        from_vert (int): Вершина, з якої починається обхід.
        visited (set): Множина вже відвіданих вершин.

    Returns:
        None: Функція додає відвідані вершини до множини visited.

    >>> graph = {0: {1}, 1: {0, 2}, 2: {1}}
    >>> visited = set()
    >>> dfs(graph, 0, visited)
    >>> visited == {0, 1, 2}
    True
    """
    visited.add(from_vert)
    for to_vert in graph[from_vert]:
        if to_vert not in visited:
            dfs(graph, to_vert, visited)


def make_undirected(graph: dict) -> dict:
    """
    Створює неорієнтовану копію орієнтованого графа,
    ігноруючи напрямки його ребер.

    Args:
        graph (dict): Орієнтований граф у вигляді словника суміжності.

    Returns:
        dict: Новий неорієнтований граф у вигляді словника суміжності.

    >>> graph = {0: {1}, 1: {2}, 2: {0}}
    >>> make_undirected(graph) == {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    True
    >>> graph == {0: {1}, 1: {2}, 2: {0}}
    True
    """
    new_graph = {}
    for vert in graph:
        new_graph.setdefault(vert, set())
    for from_vert in graph:
        for to_vert in graph[from_vert]:
            new_graph[from_vert].add(to_vert)
            new_graph[to_vert].add(from_vert)
    return new_graph


def is_bridge_undirected(graph: dict, from_vert: int, to_vert: int) -> bool:
    """
    Перевіряє, чи є ребро мостом у неорієнтованому графі.
    Для цього тимчасово видаляє ребро та перевіряє,
    чи залишаються всі активні вершини зв'язаними.

    Args:
        graph (dict): Неорієнтований граф у вигляді словника суміжності.
        from_vert (int): Початкова вершина ребра.
        to_vert (int): Кінцева вершина ребра.

    Returns:
        bool: True, якщо ребро є мостом, інакше False.

    >>> graph = {0: {1}, 1: {0, 2}, 2: {1}}
    >>> is_bridge_undirected(graph, 0, 1)
    True
    >>> graph = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    >>> is_bridge_undirected(graph, 0, 1)
    False
    """
    remove_edge(graph, from_vert, to_vert)
    visited = set()
    dfs(graph, from_vert, visited)
    add_edge(graph, from_vert, to_vert)
    for vert in graph:
        if len(graph[vert]) > 0 and vert not in visited:
            return True
    return False


def is_bridge(graph: dict, from_vert: int, to_vert: int, directed=False) -> bool:
    """
    Перевіряє, чи є ребро мостом у графі з урахуванням його типу.
    Для неорієнтованого графу тимчасово видаляє ребро та перевіряє,
    чи залишаються всі активні вершини зв'язаними.
    Для орієнтованого графа перевіряє слабку зв'язність:
    тимчасово видаляє напрямлене ребро, перетворює граф
    на неорієнтований та перевіряє зв'язність активних вершин.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        from_vert (int): Початкова вершина ребра.
        to_vert (int): Кінцева вершина ребра.
        directed (bool): Тип графа. True, якщо граф орієнтований,
        False, якщо неорієнтований. За замовчуванням граф
        вважається неорієнтованим.

    Returns:
        bool: True, якщо ребро є мостом, інакше False.

    >>> graph = {0: {1}, 1: {0, 2}, 2: {1}}
    >>> is_bridge(graph, 0, 1)
    True
    >>> graph = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    >>> is_bridge(graph, 0, 1)
    False
    >>> graph = {0: {1}, 1: {0}}
    >>> is_bridge(graph, 0, 1, True)
    False
    """
    if not directed:
        return is_bridge_undirected(graph, from_vert, to_vert)
    remove_edge(graph, from_vert, to_vert, True)
    new_graph = make_undirected(graph)
    visited = set()
    dfs(new_graph, from_vert, visited)
    add_edge(graph, from_vert, to_vert, True)
    for vert, verties in new_graph.items():
        if (len(verties) > 0 or vert == to_vert) and vert not in visited:
            return True
    return False


def euler_cycle(graph: dict, directed=False) -> list | str:
    """
    Знаходить ейлерів цикл у графі за алгоритмом Флері.

    Args:
        graph (dict): Граф у вигляді словника суміжності.
        directed (bool): Тип графа. True, якщо граф орієнтований,
        False, якщо неорієнтований. За замовчуванням граф
        вважається неорієнтованим.

    Returns:
        list | str: Список вершин циклу, або
            повідомлення про його відсутність.

    >>> graph = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    >>> res = euler_cycle(graph)
    >>> res[0] == res[-1]
    True
    >>> len(res)
    4
    >>> graph = {0: {1}, 1: {2}, 2: {0}}
    >>> res = euler_cycle(graph, True)
    >>> res[0] == res[-1]
    True
    >>> graph = {0: {1}, 1: {0, 2}, 2: {1}}
    >>> euler_cycle(graph)
    'Ейлерів цикл відсутній'
    """
    cur_graph = {vert: set(graph[vert]) for vert in graph}
    if not is_euler(cur_graph, directed):
        return "Ейлерів цикл відсутній"
    cur_vert = None
    for vert in cur_graph:
        if len(cur_graph[vert]) > 0:
            cur_vert = vert
            break
    if cur_vert is None:
        return "Ейлерів цикл відсутній"
    cur_path = []
    cur_path.append(cur_vert)
    while len(cur_graph[cur_vert]) > 0:
        new_vert = None
        if len(cur_graph[cur_vert]) == 1:
            new_vert = list(cur_graph[cur_vert])[0]
        else:
            for vert in list(cur_graph[cur_vert]):
                if not is_bridge(cur_graph, cur_vert, vert, directed):
                    new_vert = vert
                    break
        if new_vert is None:
            return "Ейлерів цикл відсутній"
        cur_path.append(new_vert)
        remove_edge(cur_graph, cur_vert, new_vert, directed)
        cur_vert = new_vert
    for vert in cur_graph:
        if len(cur_graph[vert]) > 0:
            return "Ейлерів цикл відсутній"
    if cur_path[0] != cur_path[-1]:
        return "Ейлерів цикл відсутній"
    return cur_path


if __name__ == "__main__":
    import doctest
    print(doctest.testmod())
