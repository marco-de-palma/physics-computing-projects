import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'data.db')

def initialise_database():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    if os.path.exists(os.path.join(BASE_DIR, 'data.sql')):
        with open(os.path.join(BASE_DIR, 'data.sql'), 'r') as file:
            cur.executescript(file.read())

    con.commit()
    con.close()

def add_drone(make, model, mass, battery, drag, area):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute(f"INSERT INTO drones_info VALUES (NULL, '{make}', '{model}', {mass:.3f}, {battery:.3f}, {drag:.3f}, {area:.3f})")

    con.commit()
    con.close()

def delete_drone(id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute(f'DELETE FROM drones_info WHERE drone_id = {id}')

    con.commit()
    con.close()

def get_all_drones():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute('SELECT * FROM drones_info')
    results = cur.fetchall()

    con.close()
    return results

def get_drone(id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute(f'SELECT * FROM drones_info WHERE drone_id = {id}')
    result = cur.fetchone()

    con.close()
    return result

def update_drone(id, make, model, mass, battery, drag, area):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    
    cur.execute(f"UPDATE drones_info SET make='{make}', model='{model}', mass_kg={mass:.3f}, battery_j={battery:.3f}, drag_coefficient={drag:.3f}, area={area:.3f} WHERE drone_id={id}")
    
    con.commit()
    con.close()

def update_wind(altitude, x, y):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
        
    cur.execute(f'INSERT OR REPLACE INTO wind_sectors VALUES ({altitude:.3f}, {x:.3f}, {y:.3f})')
        
    con.commit()
    con.close()

def get_all_wind():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute('SELECT * FROM wind_sectors')
    results = cur.fetchall()

    con.close()
    return {row[0]: (row[1], row[2]) for row in results}

def log_mission(drone_id, load_mass, start_x, start_y, start_z, end_x, end_y, end_z, time, energy_consumed):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
            
    cur.execute(f'INSERT INTO logs SELECT NULL, {drone_id}, {load_mass:.3f}, {start_x}, {start_y}, {start_z}, {end_x}, {end_y}, {end_z}, {time:.3f}, {energy_consumed:.3f}, ROUND({energy_consumed:.3f} / battery_j * 100, 3) FROM drones_info WHERE drone_id = {drone_id}')
            
    con.commit()
    con.close()

def delete_mission(id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
            
    cur.execute(f'DELETE FROM logs WHERE mission_id = {id}')
        
    con.commit()
    con.close()

def get_all_missions():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
            
    cur.execute('SELECT * FROM logs')
    results = cur.fetchall()
        
    con.close()
    return results

def get_mission(id):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
            
    cur.execute(f'SELECT * FROM logs WHERE mission_id = {id}')
    result = cur.fetchone()
        
    con.close()
    return result

if __name__ == "__main__":
    initialise_database()
