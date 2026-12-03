"""
Функцiя приймає граф та перевiряє чи є вiн дводольним.
Повертає булеве значення
Автор - Бобало Юрій"""


def is_bipartite(graph: dict) -> bool:
    """Функцiя приймає граф та перевiряє чи є вiн дводольним.
    Повертає булеве значення
    """
    red = set()
    blue = set()

    for start in graph:
        if start in red or start in blue:
            continue

        red.add(start)

        queue = [start]

        while len(queue) > 0:
            current = queue.pop()
            is_red = current in red
            neigbors = graph[current]
            for neigbor in neigbors:
                if is_red and neigbor in red:
                    return False
                if not is_red and neigbor in blue:
                    return False

                if is_red and neigbor not in red and neigbor not in blue:
                    blue.add(neigbor)
                    queue.append(neigbor)

                elif neigbor not in red and neigbor not in blue:
                    red.add(neigbor)
                    queue.append(neigbor)

    return True
