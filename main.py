import argparse

from graph_io import read_graph, write_graph
from coloring import three_coloring
from euler import euler_cycle
from hamilton import hamiltonian_cycle
from bipartite import is_bipartite
from isomorphism import are_isomorphic
from connectivity import is_connected, is_weakly_connected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--directed", action="store_true")
    parser.add_argument("--coloring", action="store_true")
    parser.add_argument("--euler", action="store_true")
    parser.add_argument("--hamilton", action="store_true")
    parser.add_argument("--bipartite", action="store_true")
    parser.add_argument("--isomorphic")
    parser.add_argument("--connected", action="store_true")
    parser.add_argument("--weakly", action="store_true")
    parser.add_argument("-o", "--output")
    args = parser.parse_args()

    graph = read_graph(args.file, args.directed)
    undirected_graph = read_graph(args.file)

    if args.coloring:
        print(three_coloring(undirected_graph))
    if args.euler:
        print(euler_cycle(graph, args.directed))
    if args.hamilton:
        print(hamiltonian_cycle(graph, args.directed))
    if args.bipartite:
        print(is_bipartite(undirected_graph))
    if args.isomorphic:
        graph2 = read_graph(args.isomorphic, args.directed)
        print(are_isomorphic(graph, graph2, args.directed))
    if args.connected:
        print(is_connected(graph, args.directed))
    if args.weakly:
        print(is_weakly_connected(graph))
    if args.output:
        write_graph(graph, args.output, args.directed)


if __name__ == "__main__":
    main()
