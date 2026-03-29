import json
import os
import networkx as nx

FLOORS = ["ground", "first"]


def load_building():
    G = nx.Graph()
    layouts_dir = "building_layouts"

    for fname in os.listdir(layouts_dir):
        if fname.endswith(".json"):
            with open(os.path.join(layouts_dir, fname), "r") as f:
                data = json.load(f)

            floor = data["floor"]

            # ✅ Add nodes with metadata
            for n in data["nodes"]:
                node_name = f"{n}_{floor}"
                G.add_node(node_name)

                meta = data["metadata"].get(n, {})
                G.nodes[node_name].update(meta)

                # ✅ Add floor info
                G.nodes[node_name]["floor"] = floor

                # ✅ ADD THIS (VERY IMPORTANT)
                label = meta.get("label", n)
                G.nodes[node_name]["display"] = f"{label} - {floor.capitalize()}"

            # ✅ Add edges
            for u, v in data["edges"]:
                G.add_edge(f"{u}_{floor}", f"{v}_{floor}", weight=1)

    # ✅ Add vertical connections (ONLY if nodes exist)
    for i in range(len(FLOORS) - 1):
        f1 = FLOORS[i]
        f2 = FLOORS[i + 1]

        for v in ["staircase1", "staircase2", "lift"]:
            n1 = f"{v}_{f1}"
            n2 = f"{v}_{f2}"

            if n1 in G.nodes and n2 in G.nodes:
                G.add_edge(n1, n2, weight=1)

    # ✅ Ensure all edges have weight
    for u, v in G.edges:
        if "weight" not in G[u][v]:
            G[u][v]["weight"] = 1

    return G


def apply_hazards(G, disaster):
    G = G.copy()

    if disaster == "fire":
        # 🔥 discourage corridors
        for node in G.nodes:
            if G.nodes[node].get("type") == "corridor":
                for neighbor in G.neighbors(node):
                    G[node][neighbor]["weight"] = 5

    elif disaster == "flood":
        # 🌊 block unsafe ground nodes (but keep exits & safe zones)
        for node in list(G.nodes):
            if (
                G.nodes[node].get("floor") == "ground"
                and G.nodes[node].get("type") not in ["safe_zone", "exit"]
            ):
                G.remove_node(node)

        # discourage exiting building
        for node in G.nodes:
            if G.nodes[node].get("type") == "exit":
                for neighbor in G.neighbors(node):
                    G[node][neighbor]["weight"] = 5

    return G


def find_safe_goal(G, disaster):
    if disaster == "flood":
        # 🌊 go to highest room available
        candidates = [n for n in G.nodes if G.nodes[n].get("type") == "room"]

        if not candidates:
            return None

        return sorted(
            candidates,
            key=lambda x: FLOORS.index(G.nodes[x]["floor"]),
            reverse=True
        )[0]

    # 🔥 or default: safe zone (assembly point)
    safe_nodes = [n for n in G.nodes if G.nodes[n].get("type") == "safe_zone"]

    return safe_nodes[0] if safe_nodes else None


def find_path(start, disaster):
    G = load_building()
    G = apply_hazards(G, disaster)

    if start not in G.nodes:
        raise ValueError(f"Invalid start location: {start}")

    goal = find_safe_goal(G, disaster)

    if goal is None:
        raise ValueError("No valid safe destination found")

    try:
        return nx.shortest_path(G, source=start, target=goal, weight="weight")
    except Exception as e:
        raise ValueError(f"No path found: {str(e)}")