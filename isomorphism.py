def are_isomorphic(g1, g2):
    degrees1 = sorted(len(nb) for nb in g1.values())
    degrees2 = sorted(len(nb) for nb in g2.values())
    if degrees1 != degrees2:
        return False

    order = sorted(g1, key=lambda v: len(g1[v]), reverse=True)
    mapping = {}
    used = set()

    def backtrack(i):
        if i == len(order):
            return True
        v = order[i]
        for w in g2:
            if w in used or len(g1[v]) != len(g2[w]):
                continue
            if all((u in g1[v]) == (x in g2[w]) for u, x in mapping.items()):
                mapping[v] = w
                used.add(w)
                if backtrack(i + 1):
                    return True
                del mapping[v]
                used.remove(w)
        return False
    return backtrack(0)
