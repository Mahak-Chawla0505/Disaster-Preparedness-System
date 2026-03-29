from pyswip import Prolog

prolog = Prolog()
prolog.consult("knowledge_base.pl")


def get_actions(disaster, location, phase, G):
    node_type = G.nodes[location].get("type", "general")

    # try specific type
    query = f"action({disaster}, {phase}, {node_type}, X)"
    results = list(prolog.query(query))

    # fallback to general if empty
    if not results:
        query = f"action({disaster}, {phase}, general, X)"
        results = list(prolog.query(query))

    return [r["X"] for r in results]

    # 🔄 Remove duplicates (important for flood rules etc.)
    return list(set(actions))

    # except Exception as e:
        # print(f"[Prolog Error] {e}")
        # return []