'''
Розфарбування простого графа у три кольори
'''

COLORS = ['red', 'green', 'blue']


def has_loop(graph: dict) -> bool:
    '''
    Перевіряє, чи є в графі петля

    >>> has_loop({1: {1, 2}, 2: {1}})
    True
    '''
    for vert, neighbours in graph.items():
        if vert in neighbours:
            return True
    return False


def sort_verts_by_degree(graph: dict) -> list:
    '''
    Повертає вершини від найбільшого степеня до найменшого

    >>> sort_verts_by_degree({1: {2}, 2: {1, 3}, 3: {2}})
    [2, 3, 1]
    '''
    sorted_verts = sorted(graph, key=lambda vert: len(graph[vert]))
    return sorted_verts[::-1]


def can_color(graph: dict, vert_colors: dict, vert: int, color: str) -> bool:
    '''
    Перевіряє, чи можна пофарбувати вершину vert у колір color

    >>> can_color({1: {2}, 2: {1}}, {2: 'red'}, 1, 'red')
    False
    '''
    for neighbour in graph[vert]:
        if neighbour in vert_colors and vert_colors[neighbour] == color:
            return False
    return True


def backtrack_coloring(graph: dict, sorted_verts: list, vert_colors: dict, vert_index: int) -> bool:
    '''
    Фарбує вершини без рекурсії, починаючи з sorted_verts[vert_index]

    >>> backtrack_coloring({1: {2}, 2: {1}}, [1, 2], {}, 0)
    True
    '''
    start_index = vert_index
    next_color = [0] * len(sorted_verts)

    while start_index <= vert_index < len(sorted_verts):
        vert = sorted_verts[vert_index]
        if vert in vert_colors:
            del vert_colors[vert]

        colored = False
        while next_color[vert_index] < len(COLORS):
            color = COLORS[next_color[vert_index]]
            next_color[vert_index] += 1
            if can_color(graph, vert_colors, vert, color):
                vert_colors[vert] = color
                colored = True
                break

        if colored:
            vert_index += 1
        else:
            next_color[vert_index] = 0
            vert_index -= 1

    if vert_index == len(sorted_verts):
        return True
    return False


def three_coloring(graph: dict) -> list | str:
    '''
    Розфарбовує граф у 3 кольори

    >>> three_coloring({1: {2}, 2: {1}})
    [(1, 'green'), (2, 'red')]
    '''
    if has_loop(graph):
        return 'Граф не є простим'

    sorted_verts = sort_verts_by_degree(graph)
    vert_colors = {}
    if backtrack_coloring(graph, sorted_verts, vert_colors, 0):
        result = []
        for vert in graph:
            result.append((vert, vert_colors[vert]))
        return result
    return 'Неможливо розфарбувати в три кольори'


if __name__ == '__main__':
    import doctest
    print(doctest.testmod())
