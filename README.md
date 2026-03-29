# 🏢 Hostel Disaster Preparedness System (Symbolic AI)

## 📌 Overview
This project is a **Symbolic AI-based evacuation system** for a hostel building.  
It uses **Prolog for reasoning** and **graph-based path planning** for evacuation.

---

## 🧠 Features

- 🔥 Multi-disaster handling:
  - Fire
  - Flood
  - Earthquake
  - Gas Leak

- 🧩 Symbolic reasoning using Prolog
- 🏢 Location-aware decisions (room, corridor, staircase, etc.)
- 🛣️ Shortest path evacuation using NetworkX
- 🖥️ Interactive UI using Streamlit

---

## 🏗️ Building Model

Simplified **2-floor hostel structure**:
- Ground Floor
- First Floor

Includes:
- Rooms
- Corridors
- Staircases
- Lift
- Exits
- Assembly Point

---

## ⚙️ How It Works

1. User selects:
   - Disaster
   - Phase
   - Starting Location

2. System:
   - Determines actions using **Prolog rules**
   - Computes evacuation path using **graph traversal**

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt