from flask import Flask, request, jsonify
from inference import get_actions
from planner import find_path, load_building

app = Flask(__name__)


@app.route('/')
def home():
    return "Hostel Disaster Preparedness System Running"


@app.route('/simulate', methods=['POST'])
def simulate():
    data = request.get_json()

    # ✅ Validate input
    if not data:
        return jsonify({"error": "Invalid JSON input"}), 400

    disaster = data.get("disaster")
    location = data.get("location")
    phase = data.get("phase")

    if not all([disaster, location, phase]):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        # 🧠 Load building graph
        G = load_building()

        path = find_path(location, disaster)

        # ✅ Convert to readable path
        pretty_path = [
            G.nodes[n].get("display", n)
            for n in path
        ]

        actions = get_actions(disaster, location, phase, G)

        return jsonify({
            "disaster": disaster,
            "location": location,
            "phase": phase,
            "actions": actions,
            "path": pretty_path
        })

    except ValueError as ve:
        return jsonify({
            "error": str(ve),
            "path": [],
            "actions": []
        }), 400

    except Exception as e:
        return jsonify({
            "error": f"Internal server error: {str(e)}",
            "path": [],
            "actions": []
        }), 500


if __name__ == "__main__":
    app.run(debug=True)