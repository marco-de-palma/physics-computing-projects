import tkinter as tk
import db_manager
import dijkstra
import gui
import environment
import drone_model

# Function relayed to the GUI, such that no backend computation is done by it.
# Does all of the physics, environment generation and pathfinding present in the other files.
def execute_mission(x_range, y_range, z_range, resolution, start_coords, end_coords, active_drone, load_mass):

    grid = environment.Grid(x_range, y_range, z_range, resolution)
    grid.generate_edges(active_drone, load_mass, db_manager.get_all_wind())
    results = dijkstra.shortest_path(grid, start_coords, end_coords)

    return results

# Starts GUI and passes all relevant database retrieval functions to the GUI
# IMPORTANT! Make sure data.db database exists before running the program. If it does not, create it by running db_manager.py
def main():
    root = tk.Tk()

    app = gui.DroneApp (
        root=root,
        run_simulation = execute_mission,
        get_all_drones = db_manager.get_all_drones,
        get_drone = db_manager.get_drone,
        add_drone = db_manager.add_drone,
        delete_drone = db_manager.delete_drone,
        update_drone = db_manager.update_drone,
        get_all_wind = db_manager.get_all_wind,
        update_wind = db_manager.update_wind,
        get_all_missions = db_manager.get_all_missions,
        delete_mission = db_manager.delete_mission,
        add_mission = db_manager.log_mission
    )
    
    root.mainloop()

if __name__ == "__main__":
    main()
