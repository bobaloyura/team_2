def is_euler(graph:dict, directed=False)->bool:
    for vert in graph:
        if len(vert)%2!=0:
            return False
    return True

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


def is_bridge(graph:dict, from_vert:int, to_vert:int, directed=False)->bool:
    remove_edge(graph, from_vert, to_vert, directed)
    visited = set()
    dfs(graph,from_vert,visited)
    add_edge(graph, from_vert, to_vert, directed)
    if len(visited)==len(graph):
        return False
    return True

def euler_cycle(graph:dict, cur_path:list, directed=False)->list|None:
    if not is_euler(graph):
        return None
