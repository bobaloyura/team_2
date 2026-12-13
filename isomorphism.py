"""Перевірка на ізоморфність двох графів (орієнтованих або неорієнтованих)."""

def are_isomorphic(g1, g2):
    """Перевіряє, чи ізоморфні два графи з допомогою пошуку з поверненням.

    Args:
        g1: перший граф, dict[vertex, Iterable[vertex]].
        g2: другий граф у тому ж форматі.
        directed: False (за замовчуванням) -- ребра неорієнтовані і
            автоматично симетризуються, тож кожне ребро достатньо вказати
            один раз. True -- кожен запис v: {u} означає дугу v -> u.

    >>> triangle = {1: {2, 3}, 2: {1, 3}, 3: {1, 2}}
    >>> relabeled = {4: {5, 6}, 5: {4, 6}, 6: {4, 5}}
    >>> are_isomorphic(triangle, relabeled)
    True


    >>> path = {1: {2}, 2: {1, 3}, 3: {2}}
    >>> are_isomorphic(path, triangle)
    False

    >>> c6 = {i: {(i - 1) % 6, (i + 1) % 6} for i in range(6)}
    >>> two_triangles = {
    ...     0: {1, 2}, 1: {0, 2}, 2: {0, 1},
    ...     3: {4, 5}, 4: {3, 5}, 5: {3, 4},
    ... }
    >>> are_isomorphic(c6, two_triangles)
    False
    """

    def predecessors(g):
        """Повертає {вершина: множина попередників} (дуги навпаки)."""
        pred = {v: set() for v in g}
        for v, nb in g.items():
            for u in nb:
                pred[u].add(v)
        return pred

    p1, p2 = predecessors(g1), predecessors(g2)
    sig1 = {v: (len(g1[v]), len(p1[v])) for v in g1}
    sig2 = {v: (len(g2[v]), len(p2[v])) for v in g2}
    if sorted(sig1.values()) != sorted(sig2.values()):
        return False

    order = sorted(g1, key=sig1.get, reverse=True)
    mapping, used = {}, set()

    def backtrack(i):
        """Підбирає образ для order[i] і рекурсивно для решти вершин.

        Повертає True, якщо вдалося добудувати повну відповідність.
        """
        if i == len(order):
            return True
        v = order[i]
        for w in g2:
            if w in used or sig1[v] != sig2[w]:
                continue
            if (v in g1[v]) != (w in g2[w]):
                continue
            if all((u in g1[v]) == (x in g2[w]) and
                   (v in g1[u]) == (w in g2[x])
                   for u, x in mapping.items()):
                mapping[v] = w
                used.add(w)
                if backtrack(i + 1):
                    return True
                del mapping[v]
                used.remove(w)
        return False

    return backtrack(0)


if __name__ == "__main__":
    import doctest

    print(doctest.testmod())
