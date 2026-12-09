def is_euler_undirected(graph:dict)->bool:
    for vert in graph:
        if len(graph[vert])%2!=0:
            return False
    return True

def is_euler_directed(graph:dict)->bool:
    for cur_vert in graph:
        in_vert = 0
        for verts in graph:
            if cur_vert in graph[verts]:
                in_vert+=1
        if in_vert!=len(graph[cur_vert]):
            return False
    return True

def is_euler(graph:dict, directed=False)->bool:
    if directed:
        return is_euler_directed(graph)
    return is_euler_undirected(graph)
def remove_edge(graph: dict, from_vert: int, to_vert: int,
                directed: bool = False) -> None:
    if to_vert in graph[from_vert]:
        graph[from_vert].remove(to_vert)
    if not directed and from_vert in graph[to_vert]:
        graph[to_vert].remove(from_vert)

def add_edge(graph: dict, from_vert: int, to_vert: int,
             directed: bool = False) -> None:
    if to_vert not in graph[from_vert]:
        graph[from_vert].add(to_vert)
    if not directed and from_vert not in graph[to_vert]:
        graph[to_vert].add(from_vert)

def dfs(graph:dict,from_vert:int, visited:set):
    visited.add(from_vert)
    for to_vert in graph[from_vert]:
        if to_vert not in visited:
            dfs(graph,to_vert,visited)

def make_undirected(graph:dict)->dict:
    new_graph = {}
    for vert in graph:
        new_graph.setdefault(vert,set())
    for from_vert in graph:
        for to_vert in graph[from_vert]:
            new_graph[from_vert].add(to_vert)
            new_graph[to_vert].add(from_vert)
    return new_graph

def is_bridge_undirected(graph:dict, from_vert:int, to_vert:int)->bool:
    remove_edge(graph, from_vert, to_vert)
    visited = set()
    dfs(graph,from_vert,visited)
    add_edge(graph, from_vert, to_vert)
    for vert in graph:
        if len(graph[vert])>0 and vert not in visited:
            return True
    return False

def is_bridge(graph:dict, from_vert:int, to_vert:int, directed=False)->bool:
    if not directed:
        return is_bridge_undirected(graph,from_vert,to_vert)
    remove_edge(graph,from_vert,to_vert,True)
    new_graph = make_undirected(graph)
    visited = set()
    dfs(new_graph,from_vert,visited)
    add_edge(graph,from_vert,to_vert,True)
    for vert,verties in new_graph.items():
        if len(verties)>0 and vert not in visited:
            return True
    return False


def euler_cycle(graph:dict, directed=False)->tuple[bool,list]|bool:
    """
    >>> graph = {
    ...     0: {1, 2},
    ...     1: {0, 2},
    ...     2: {0, 1}
    ... }
    >>> res = euler_cycle(graph)
    >>> res[0]
    True
    >>> res[1][0]==res[1][-1]
    True
    """
    cur_graph = {vert: set(graph[vert]) for vert in graph}
    if not is_euler(cur_graph,directed):
        return False
    cur_vert = None
    for vert in cur_graph:
        if len(cur_graph[vert])>0:
            cur_vert = vert
            break
    if cur_vert is None:
        return False
    cur_path = []
    cur_path.append(cur_vert)
    while len(cur_graph[cur_vert])>0:
        new_vert = None
        if len(cur_graph[cur_vert])==1:
            new_vert = list(cur_graph[cur_vert])[0]
        else:
            for vert in cur_graph[cur_vert]:
                if not is_bridge(cur_graph,cur_vert,vert,directed):
                    new_vert=vert
                    break
        if new_vert is None:
            return False
        cur_path.append(new_vert)
        remove_edge(cur_graph,cur_vert,new_vert,directed)
        cur_vert = new_vert
    for vert in cur_graph:
        if len(cur_graph[vert])>0:
            return False
    if cur_path[0]!=cur_path[-1]:
        return False
    return (True,cur_path)

if __name__ == "__main__":
    import doctest
    print(doctest.testmod())
