from flask import Flask, request, jsonify
from inference import get_actions
from planner import find_path

app = Flask(__name__)

@app.route('/')
def home():
    return "Disaster Preparedness System Running"

@app.route('/simulate', methods=['POST'])
def simulate():
    data = request.json
    disaster = data['disaster']
    location = data['location']
    phase = data['phase']

    actions = get_actions(disaster, location, phase)
    path = find_path(location, "exit1")

    return jsonify({
        "disaster": disaster,
        "location": location,
        "phase": phase,
        "actions": actions,
        "path": path
    })

if __name__ == "__main__":
    app.run(debug=True)