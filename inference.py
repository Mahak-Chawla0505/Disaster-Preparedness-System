from pyswip import Prolog

prolog = Prolog()
prolog.consult("knowledge_base.pl")

def get_actions(disaster, location, phase):
    query = f"action({disaster}, {phase}, X)"
    results = prolog.query(query)
    return [r["X"] for r in results]