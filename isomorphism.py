def are_isomorphic(g1, g2):
    degrees1 = sorted(len(nb) for nb in g1.values())
    degrees2 = sorted(len(nb) for nb in g2.values())
    if degrees1 != degrees2:
        return False

    order = sorted(g1, key=lambda v: len(g1[v]), reverse=True)
    mapping = {}
    used = set()

    def backtrack(i):
