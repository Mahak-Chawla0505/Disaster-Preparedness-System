% ======================
% DISASTERS
% ======================

disaster(earthquake).
disaster(fire).
disaster(flood).
disaster(gas_leak).

% ======================
% PHASES
% ======================

phase(prepare).
phase(during).
phase(after).

% ======================
% EARTHQUAKE
% ======================

action(earthquake, during, room, drop_cover_hold).
action(earthquake, during, room, stay_indoors).

action(earthquake, during, corridor, move_to_safe_zone).

action(earthquake, during, staircase, avoid_stairs).

action(earthquake, after, general, check_injuries).
action(earthquake, after, general, evacuate_building).

action(earthquake, prepare, general, secure_furniture).
action(earthquake, prepare, general, prepare_kit).

% ======================
% FIRE
% ======================

action(fire, during, room, crawl_low).
action(fire, during, room, check_doorknob).

action(fire, during, corridor, use_exit).
action(fire, during, corridor, stay_low).

action(fire, during, staircase, move_down).
action(fire, during, staircase, do_not_use_lift).

action(fire, after, general, check_safety).

action(fire, prepare, general, install_smoke_alarm).
action(fire, prepare, general, plan_escape).

% ======================
% FLOOD
% ======================

action(flood, during, room, move_higher_ground).

action(flood, during, corridor, evacuate_upwards).

action(flood, during, staircase, move_up).

action(flood, after, general, avoid_floodwater).

action(flood, prepare, general, emergency_kit).

% ======================
% GAS LEAK / CHEMICAL HAZARD
% ======================

% 🏠 Inside room → contain & avoid ignition
action(gas_leak, during, room, open_windows).
action(gas_leak, during, room, avoid_electrical_switches).
action(gas_leak, during, room, cover_face_with_cloth).

% 🚶 Corridor → controlled evacuation
action(gas_leak, during, corridor, evacuate_calmly).
action(gas_leak, during, corridor, move_away_from_source).

% 🪜 Staircase → go down safely
action(gas_leak, during, staircase, move_down).

% 🛗 Lift → avoid (very important logic)
action(gas_leak, during, lift, avoid_lift).

% 🌿 Open areas (like courtyard)
action(gas_leak, during, open, seek_fresh_air).

% AFTER
action(gas_leak, after, general, avoid_contaminated_area).
action(gas_leak, after, general, seek_medical_help).

% PREPARE
action(gas_leak, prepare, general, know_ventilation_system).
action(gas_leak, prepare, general, emergency_kit).

% fallback for unknown indoor areas
action(gas_leak, during, general, stay_calm).
action(gas_leak, during, general, move_to_fresh_air).