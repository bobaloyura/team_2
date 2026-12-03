# граф: {вершина: set сусідів}


def read_graph(path:str, directed=False):
    graph = {}
    with open(path,"r",encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or len(line.split(","))!=2:
                continue
            from_vert,to_vert = line.split(",")
            from_vert,to_vert=int(from_vert),int(to_vert)
            graph.setdefault(from_vert,set())
            graph[from_vert].add(to_vert)
            if not directed:
                graph.setdefault(to_vert,set())
                graph[to_vert].add(from_vert)
    return graph


def write_graph(graph, path, directed=False):
    pass
