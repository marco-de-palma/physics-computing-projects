CREATE TABLE IF NOT EXISTS drones_info (
    drone_id INTEGER PRIMARY KEY AUTOINCREMENT,
    make TEXT,
    model TEXT,
    mass_kg REAL,
    battery_j REAL,
    drag_coefficient REAL,
    area REAL
);

CREATE TABLE IF NOT EXISTS logs (
    mission_id INTEGER PRIMARY KEY AUTOINCREMENT,
    drone_id INTEGER REFERENCES drones_info (drone_id),
    load_mass_kg REAL,
    start_x REAL,
    start_y REAL,
    start_z REAL,
    end_x REAL,
    end_y REAL,
    end_z REAL,
    time_s REAL,
    energy_consumed_j REAL,
    energy_consumed_percent REAL
);

CREATE TABLE IF NOT EXISTS wind_sectors (
    altitude REAL PRIMARY KEY,
    x_vector REAL,
    y_vector REAL
);
