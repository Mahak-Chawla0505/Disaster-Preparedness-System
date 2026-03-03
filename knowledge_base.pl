% Disasters
disaster(earthquake).
disaster(fire).
disaster(flood).

% Locations
location(classroom).
location(lab).
location(hostel).

% Phases
phase(prepare).
phase(during).
phase(after).

% ======================
% EARTHQUAKE
% ======================

action(earthquake, during, drop_cover_hold).
action(earthquake, during, stay_indoors).
action(earthquake, during, avoid_doorways).
action(earthquake, during, stay_away_windows).

action(earthquake, after, check_injuries).
action(earthquake, after, exit_building).
action(earthquake, after, avoid_damaged_buildings).

action(earthquake, prepare, secure_furniture).
action(earthquake, prepare, prepare_kit).
action(earthquake, prepare, practice_drill).

% ======================
% FIRE
% ======================

action(fire, during, crawl_low).
action(fire, during, use_exit).
action(fire, during, check_doorknob).
action(fire, during, call_911).

action(fire, after, check_safety).
action(fire, after, contact_authorities).

action(fire, prepare, install_smoke_alarm).
action(fire, prepare, plan_escape).
action(fire, prepare, fire_extinguisher).

% ======================
% FLOOD
% ======================

action(flood, during, move_higher_ground).
action(flood, during, avoid_water).
action(flood, during, evacuate).

action(flood, after, avoid_floodwater).
action(flood, after, check_utilities).

action(flood, prepare, emergency_kit).
action(flood, prepare, evacuation_plan).
action(flood, prepare, flood_insurance).