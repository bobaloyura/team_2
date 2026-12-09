'''
Читання графа з csv файлу та запис графа у csv файл
'''


def read_graph(path: str, directed=False):
    """
    Читає граф з csv файлу

    >>> write_graph({1: {2}, 2: {1}}, 'test.csv')
    >>> read_graph('test.csv')
    {1: {2}, 2: {1}}
    >>> import os
    >>> os.remove('test.csv')
    """
    graph = {}
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or len(line.split(",")) != 2:
                continue
            from_vert, to_vert = line.split(",")
            from_vert, to_vert = int(from_vert), int(to_vert)
            graph.setdefault(from_vert, set())
            graph[from_vert].add(to_vert)
            if not directed:
                graph.setdefault(to_vert, set())
                graph[to_vert].add(from_vert)
    return graph


def write_graph(graph, path, directed=False):
    """
    Записує граф у csv файл

    >>> write_graph({1: {2}, 2: {1}}, 'test.csv')
    >>> open('test.csv').read().split()
    ['1,2']
    >>> import os
    >>> os.remove('test.csv')
    """
    with open(path, "w", encoding="utf-8") as file:
        written = set()
        for k, v in graph.items():
            for edge in sorted(v):
                if not directed and (edge, k) in written:
                    continue
                written.add((k, edge))
                file.write(f'{k},{edge}\n')


if __name__ == '__main__':
    import doctest
    print(doctest.testmod())
