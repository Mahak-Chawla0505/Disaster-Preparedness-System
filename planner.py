import networkx as nx

G = nx.Graph()

G.add_edges_from([
    ("classroom", "exit1"),
    ("lab", "exit2"),
    ("hostel", "exit3"),
    ("exit1", "assembly"),
    ("exit2", "assembly"),
    ("exit3", "assembly")
])

def find_path(start, goal="assembly"):
    return nx.shortest_path(G, source=start, target=goal)