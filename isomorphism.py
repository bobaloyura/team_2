"""Перевірка на ізоморфність двох графів (орієнтованих або неорієнтованих)."""

def are_isomorphic(g1, g2, directed=False):
    """Перевіряє, чи ізоморфні два графи з допомогою пошуку з поверненням.

    Args:
        g1: перший граф, dict[vertex, Iterable[vertex]].
        g2: другий граф у тому ж форматі.
        directed: False (за замовчуванням) -- ребра неорієнтовані і
            автоматично симетризуються, тож кожне ребро достатньо вказати
            один раз. True -- кожен запис v: {u} означає дугу v -> u.

    >>> are_isomorphic({1: {2}}, {"a": {"b"}})
    True

    >>> cycle = {1: {2}, 2: {3}, 3: {1}}
    >>> other = {"x": {"y"}, "y": {"z"}, "z": {"x"}}
    >>> are_isomorphic(cycle, other, directed=True)
    True

    >>> out_star = {0: {1, 2}, 1: set(), 2: set()}
    >>> in_star = {1: {0}, 2: {0}, 0: set()}
    >>> are_isomorphic(out_star, in_star, directed=True)
    False
    >>> are_isomorphic(out_star, in_star)
    True
    """

    def normalize(g):
        """Повертає (adj, pred): множини наступників і попередників.

        Додає вершини, що є лише серед сусідів, а для неорієнтованого
        графа симетризує ребра.
        """
        adj = {v: set(nb) for v, nb in g.items()}
        for v, nb in list(adj.items()):
            for u in list(nb):
                adj.setdefault(u, set())
                if not directed:
                    adj[u].add(v)
        pred = {v: set() for v in adj}
        for v, nb in adj.items():
            for u in nb:
                pred[u].add(v)
        return adj, pred

    a1, p1 = normalize(g1)
    a2, p2 = normalize(g2)
    sig1 = {v: (len(a1[v]), len(p1[v])) for v in a1}
    sig2 = {v: (len(a2[v]), len(p2[v])) for v in a2}
    if sorted(sig1.values()) != sorted(sig2.values()):
        return False

    order = sorted(a1, key=sig1.get, reverse=True)
    mapping, used = {}, set()

    def backtrack(i):
        """Підбирає образ для order[i] і рекурсивно для решти вершин.
        Повертає True, якщо вдалося добудувати повну відповідність.
        """
        if i == len(order):
            return True
        v = order[i]
        for w in a2:
            if w in used or sig1[v] != sig2[w]:
                continue
            if (v in a1[v]) != (w in a2[w]):
                continue
            if all(
                (u in a1[v]) == (x in a2[w]) and (v in a1[u]) == (w in a2[x])
                for u, x in mapping.items()
            ):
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
