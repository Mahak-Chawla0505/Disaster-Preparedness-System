import streamlit as st
import requests
import json
import os


def load_nodes_with_labels():
    layouts_dir = "building_layouts"
    options = {}

    # ✅ ONLY allow these floors
    ALLOWED_FLOORS = ["ground.json", "first.json"]

    for fname in os.listdir(layouts_dir):

        # ✅ skip unwanted files
        if fname not in ALLOWED_FLOORS:
            continue

        if fname.endswith(".json"):
            with open(os.path.join(layouts_dir, fname), "r") as f:
                data = json.load(f)

            floor = data["floor"].capitalize()

            for node in data["nodes"]:
                meta = data["metadata"].get(node, {})
                label = meta.get("label", node)

                display_name = f"{label} - {floor}"
                internal_name = f"{node}_{data['floor']}"

                options[display_name] = internal_name

    return options


# 🖥️ UI CONFIG
st.set_page_config(page_title="Hostel Evacuation Simulator", layout="centered")

st.title("🏢 Hostel Evacuation Drill Simulator")


# 🎯 Inputs
disaster = st.selectbox("Select Disaster", ["earthquake", "fire", "flood", "gas_leak"])
phase = st.selectbox("Select Phase", ["prepare", "during", "after"])


# ✅ ONLY ONE LOCATION SELECTOR (FIXED)
location_map = load_nodes_with_labels()

display_location = st.selectbox(
    "Starting Location",
    sorted(location_map.keys())
)

location = location_map[display_location]


# 🚀 Run Simulation
if st.button("Run Drill"):

    payload = {
        "disaster": disaster,
        "location": location,
        "phase": phase
    }

    try:
        response = requests.post(
            "http://127.0.0.1:5000/simulate",
            json=payload
        )

        result = response.json()

        if "error" in result:
            st.error(result["error"])

        else:
            # ✅ Actions
            st.subheader("🧠 Recommended Actions")
            for action in result["actions"]:
                st.write(f"- {action}")

            # ✅ Path
            st.subheader("🛣️ Evacuation Path")
            st.write(" → ".join(result["path"]))

            # 🔍 Debug
            with st.expander("🔍 Full Response"):
                st.json(result)

    except Exception as e:
        st.error(f"Connection error: {e}")