import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import drone_model
import math

class DroneApp:
    def __init__ (self, root, run_simulation, get_all_drones, get_drone, add_drone, delete_drone, update_drone, get_all_wind, update_wind, get_all_missions, delete_mission, add_mission):
        self.root = root

        self.run_simulation = run_simulation

        self.get_all_drones = get_all_drones
        self.get_drone = get_drone
        self.add_drone = add_drone
        self.delete_drone = delete_drone
        self.update_drone = update_drone
        self.get_all_wind = get_all_wind
        self.update_wind = update_wind
        self.get_all_missions = get_all_missions
        self.delete_mission = delete_mission
        self.add_mission = add_mission

        self.root.title("3D Drone Simulator")
        self.root.geometry("1600x900")
        self.frame = tk.Frame(self.root)

        self.home_page()

    def switch_page(self):
        self.frame.destroy()
        self.frame = tk.Frame(self.root)
        self.frame.pack(fill="both", expand=True)

    def home_page(self):
        self.switch_page()

        title = ttk.Label(self.frame, text="Energy-optimal 3D Drone Flight Path Simulator", font=("Arial", 20, "bold"))
        subtitle = ttk.Label(self.frame, text="Run a simulation, edit drones, edit wind data or view past missions", font=("Arial", 16))
        sim_button = ttk.Button(self.frame, text="Run Simulation", command=self.sim_page)
        drone_button = ttk.Button(self.frame, text="Edit Drones", command=self.drone_page)
        wind_button = ttk.Button(self.frame, text="Edit Wind Data", command=self.wind_page)
        logs_button = ttk.Button(self.frame, text="View Past Missions", command=self.logs_page)

        title.pack(pady=30)
        subtitle.pack(pady=30)
        sim_button.pack(pady=15)
        drone_button.pack(pady=15)
        wind_button.pack(pady=15)
        logs_button.pack(pady=15)

    def sim_page(self):
        self.switch_page()

        raw_drones = self.get_all_drones()
        formatted_drones = [f"{drone[0]} - {drone[1]} {drone[2]}" for drone in raw_drones]
        drones_dropdown = ttk.Combobox(self.frame, values=formatted_drones, state="readonly")
        drones_dropdown.set("Select a drone: ")

        x_label = ttk.Label(self.frame, text="X range (lower/upper) (m): ")
        min_x_entry = ttk.Entry(self.frame)
        max_x_entry = ttk.Entry(self.frame)
        y_label = ttk.Label(self.frame, text="Y range (lower/upper) (m): ")
        min_y_entry = ttk.Entry(self.frame)
        max_y_entry = ttk.Entry(self.frame)
        z_label = ttk.Label(self.frame, text="Z range (lower/upper) (m): ")
        min_z_entry = ttk.Entry(self.frame)
        max_z_entry = ttk.Entry(self.frame)
        resolution_label = ttk.Label(self.frame, text="Resolution (m/node): ")
        resolution_entry = ttk.Entry(self.frame)
        load_label = ttk.Label(self.frame, text="Load mass (kg): ")
        load_entry = ttk.Entry(self.frame)
        start_label = ttk.Label(self.frame, text="Start Coordinates (X/Y/Z) (m)")
        start_x_entry = ttk.Entry(self.frame)
        start_y_entry = ttk.Entry(self.frame)
        start_z_entry = ttk.Entry(self.frame)
        end_label = ttk.Label(self.frame, text="End Coordinates (X/Y/Z) (m)")
        end_x_entry = ttk.Entry(self.frame)
        end_y_entry = ttk.Entry(self.frame)
        end_z_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.home_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.sim_auth(drones_dropdown, min_x_entry, max_x_entry, min_y_entry, max_y_entry, min_z_entry, max_z_entry, resolution_entry, load_entry, start_x_entry, start_y_entry, start_z_entry, end_x_entry, end_y_entry, end_z_entry))

        drones_dropdown.grid(row=0, column=0, columnspan=3, pady=10, padx=5)
        x_label.grid(row=1, column=0, sticky="e", padx=5, pady=2)
        min_x_entry.grid(row=1, column=1, padx=2, pady=2)
        max_x_entry.grid(row=1, column=2, padx=2, pady=2)
        y_label.grid(row=2, column=0, sticky="e", padx=5, pady=2)
        min_y_entry.grid(row=2, column=1, padx=2, pady=2)
        max_y_entry.grid(row=2, column=2, padx=2, pady=2)
        z_label.grid(row=3, column=0, sticky="e", padx=5, pady=2)
        min_z_entry.grid(row=3, column=1, padx=2, pady=2)
        max_z_entry.grid(row=3, column=2, padx=2, pady=2)
        resolution_label.grid(row=4, column=0, sticky="e", padx=5, pady=2)
        resolution_entry.grid(row=4, column=1, padx=2, pady=2)
        load_label.grid(row=5, column=0, sticky="e", padx=5, pady=2)
        load_entry.grid(row=5, column=1, padx=2, pady=2)
        start_label.grid(row=6, column=0, columnspan=3, sticky="w", padx=5, pady=(5, 2))
        start_x_entry.grid(row=7, column=0, padx=2, pady=2)
        start_y_entry.grid(row=7, column=1, padx=2, pady=2)
        start_z_entry.grid(row=7, column=2, padx=2, pady=2)
        end_label.grid(row=8, column=0, columnspan=3, sticky="w", padx=5, pady=(5, 2))
        end_x_entry.grid(row=9, column=0, padx=2, pady=2)
        end_y_entry.grid(row=9, column=1, padx=2, pady=2)
        end_z_entry.grid(row=9, column=2, padx=2, pady=2)
        back_button.grid(row=10, column=0, sticky="w", padx=20, pady=15)
        confirm_button.grid(row=10, column=2, sticky="e", padx=20, pady=15)

    def sim_auth(self, drones_dropdown, min_x_entry, max_x_entry, min_y_entry, max_y_entry, min_z_entry, max_z_entry, resolution_entry, load_entry, start_x_entry, start_y_entry, start_z_entry, end_x_entry, end_y_entry, end_z_entry):
        try:
            selected_string = drones_dropdown.get()
            drone_id = int(selected_string.split(" - ")[0])
            active_drone = drone_model.Drone(self.get_drone(drone_id))
            x_range = (int(min_x_entry.get()), int(max_x_entry.get()))
            y_range = (int(min_y_entry.get()), int(max_y_entry.get()))
            z_range = (int(min_z_entry.get()), int(max_z_entry.get()))
            resolution = int(resolution_entry.get())
            load = float(load_entry.get())
            start_coords = (int(start_x_entry.get()), int(start_y_entry.get()), int(start_z_entry.get()))
            end_coords = (int(end_x_entry.get()), int(end_y_entry.get()), int(end_z_entry.get()))

            if resolution <= 0 or load < 0:
                messagebox.showerror("Input Error", "Enter resolution and load as a positive integer and real number respectively.")
                return
            if x_range[0] > x_range[1] or y_range[0] > y_range[1] or z_range[0] > z_range[1]:
                messagebox.showerror("Input Error", "The lower bound of a range must be smaller than the upper bound.")
                return
            if start_coords[0] > x_range[1] or start_coords[0] < x_range[0] or start_coords[1] > y_range[1] or start_coords[1] < y_range[0] or start_coords[2] > z_range[1] or start_coords[2] < z_range[0] or end_coords[0] > x_range[1] or end_coords[0] < x_range[0] or end_coords[1] > y_range[1] or end_coords[1] < y_range[0] or end_coords[2] > z_range[1] or end_coords[2] < z_range[0]:
                messagebox.showerror("Input Error", "Start and end coordinates must be within selected bounds")
                return

            results = self.run_simulation(x_range, y_range, z_range, resolution, start_coords, end_coords, active_drone, load)
            min_energy, path, time = results

            if not path or not math.isfinite(min_energy):
                messagebox.showerror("Simulation Failed", "No valid flight path could be found.")
                return

            # Adds kinetic energy of getting the drone from rest to a velocity of 10 m/s
            min_energy += 50 * (active_drone.mass_kg + load)

            if active_drone.battery_j * 0.85 < min_energy:
                messagebox.showerror("Mission Aborted", "Drone battery capcity too low for mission")
                return

            self.sim_display(start_coords, end_coords, drone_id, load, min_energy, path, time)

        except:
            messagebox.showerror("Input Error", "Enter all values as integers, except for load, which can be any real number.")

    def sim_display(self, start_coords, end_coords, drone_id, load, min_energy, path, time):
        self.switch_page()
    
        self.add_mission(drone_id, load, start_coords[0], start_coords[1], start_coords[2], end_coords[0], end_coords[1], end_coords[2], time, min_energy)

        title = ttk.Label(self.frame, text="Simulation Complete", font=("Arial", 20, "bold"))

        summary_frame = ttk.Labelframe(self.frame, text="Mission Summary")
        id_label = ttk.Label(summary_frame, text=f"Drone ID: {drone_id}", font=("Arial", 14))
        energy_label = ttk.Label(summary_frame, text=f"Total Energy Consumed: {min_energy:.2f} Joules", font=("Arial", 14))
        time_label = ttk.Label(summary_frame, text=f"Estimated Flight Time: {time:.2f} Seconds", font=("Arial", 14))

        path_frame = ttk.Labelframe(self.frame, text="Optimal Flight Path Coordinates")
        columns = ("step", "x", "y", "z")
        path_table = ttk.Treeview(path_frame, columns=columns, show="headings", height=15)
        scrollbar = ttk.Scrollbar(path_frame, orient="vertical", command=path_table.yview)

        for i, coord in enumerate(path):
            path_table.insert("", "end", values=(i+1, coord[0], coord[1], coord[2]))

        path_table.heading("step", text="Step")
        path_table.heading("x", text="X (m)")
        path_table.heading("y", text="Y (m)")
        path_table.heading("z", text="Z (m)")
        path_table.column("step", width=50, anchor="center")
        path_table.column("x", width=100, anchor="center")
        path_table.column("y", width=100, anchor="center")
        path_table.column("z", width=100, anchor="center")

        path_table.configure(yscrollcommand=scrollbar.set)

        back_button = ttk.Button(self.frame, text="Back to Home", command=self.home_page)

        title.pack(pady=20)
        
        summary_frame.pack(padx=20, pady=10, fill="x")
        id_label.pack(pady=5)
        energy_label.pack(pady=5)
        time_label.pack(pady=5)
        
        path_frame.pack(padx=20, pady=10, fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        path_table.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        back_button.pack(pady=20)

    def drone_page(self):
        self.switch_page()

        back_button = ttk.Button(self.frame, text="Back", command=self.home_page)
        drone_add_button = ttk.Button(self.frame, text="Add Drone", command=self.drone_add)
        drone_delete_button = ttk.Button(self.frame, text="Delete Drone", command=self.drone_delete)
        drone_update_button = ttk.Button(self.frame, text="Update Drone", command=self.drone_update)
        
        column_names = ("id", "make", "model", "mass (kg)", "battery (j)", "drag coefficient", "area (m^2)")
        drone_table = ttk.Treeview(self.frame, columns=column_names, show="headings")

        for col in column_names:
            drone_table.heading(col, text=col.capitalize())
            drone_table.column(col, width=100, anchor="center")

        drone_table.pack(padx=10, pady=10, fill="both", expand=True)
        back_button.pack(side="left", padx=5, pady=10)
        drone_add_button.pack(side="left", padx=5, pady=10)
        drone_delete_button.pack(side="left", padx=5, pady=10)
        drone_update_button.pack(side="left", padx=5, pady=10)

        for row in self.get_all_drones():
            drone_table.insert("", "end", values=row)

    def drone_add(self):
        self.switch_page()

        make_label = ttk.Label(self.frame, text="Make: ")
        make_entry = ttk.Entry(self.frame)
        model_label = ttk.Label(self.frame, text="Model: ")
        model_entry = ttk.Entry(self.frame)
        mass_label = ttk.Label(self.frame, text="Mass (kg): ")
        mass_entry = ttk.Entry(self.frame)
        battery_label = ttk.Label(self.frame, text="Battery Capacity (J): ")
        battery_entry = ttk.Entry(self.frame)
        drag_label = ttk.Label(self.frame, text="Drag Coefficient: ")
        drag_entry = ttk.Entry(self.frame)
        area_label = ttk.Label(self.frame, text="Cross-sectional area (m^2): ")
        area_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.drone_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.drone_add_auth(make_entry, model_entry, mass_entry, battery_entry, drag_entry, area_entry))

        make_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
        make_entry.grid(row=0, column=1, padx=5, pady=5)
        model_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
        model_entry.grid(row=1, column=1, padx=5, pady=5)
        mass_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
        mass_entry.grid(row=2, column=1, padx=5, pady=5)
        battery_label.grid(row=3, column=0, padx=5, pady=5, sticky="e")
        battery_entry.grid(row=3, column=1, padx=5, pady=5)
        drag_label.grid(row=4, column=0, padx=5, pady=5, sticky="e")
        drag_entry.grid(row=4, column=1, padx=5, pady=5)
        area_label.grid(row=5, column=0, padx=5, pady=5, sticky="e")
        area_entry.grid(row=5, column=1, padx=5, pady=5)
        back_button.grid(row=6, column=0, padx=5, pady=15)
        confirm_button.grid(row=6, column=1, padx=5, pady=15)

    def drone_add_auth(self, make_entry, model_entry, mass_entry, battery_entry, drag_entry, area_entry):
        try:
            make = make_entry.get()
            model = model_entry.get()
            mass = float(mass_entry.get())
            battery = float(battery_entry.get())
            drag = float(drag_entry.get())
            area = float(area_entry.get())

            if not make or not model or mass <= 0 or battery <= 0 or drag <= 0 or area <= 0:
                messagebox.showerror("Input Error", "Enter all values. Enter mass, battery capacity, drag and area as positive real numbers.")
                return

            self.add_drone(make, model, mass, battery, drag, area)
            messagebox.showinfo("Success!", "The new drone has been added to the database.")
            self.drone_page()

        except:
            messagebox.showerror("Input Error", "Enter mass, battery capacity, drag and area as positive real numbers.")

    def drone_delete(self):
        self.switch_page()

        id_label = ttk.Label(self.frame, text="ID of drone to delete: ")
        id_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.drone_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.drone_delete_auth(id_entry))

        id_label.pack(pady=(20, 5))
        id_entry.pack(pady=5)
        back_button.pack(pady=10)
        confirm_button.pack(pady=5)

    def drone_delete_auth(self, id_entry):
        try:
            drone_id = int(id_entry.get())
            self.delete_drone(drone_id)
            messagebox.showinfo("Success!", "The specified drone has been deleted.")
            self.drone_page()

        except:
            messagebox.showerror("Input Error", "Enter integer value of existing drone ID.")

    def drone_update(self):
        self.switch_page()

        id_label = ttk.Label(self.frame, text="ID of drone to update: ")
        id_entry = ttk.Entry(self.frame)
        make_label = ttk.Label(self.frame, text="Make: ")
        make_entry = ttk.Entry(self.frame)
        model_label = ttk.Label(self.frame, text="Model: ")
        model_entry = ttk.Entry(self.frame)
        mass_label = ttk.Label(self.frame, text="Mass (kg): ")
        mass_entry = ttk.Entry(self.frame)
        battery_label = ttk.Label(self.frame, text="Battery Capacity (J): ")
        battery_entry = ttk.Entry(self.frame)
        drag_label = ttk.Label(self.frame, text="Drag Coefficient: ")
        drag_entry = ttk.Entry(self.frame)
        area_label = ttk.Label(self.frame, text="Cross-sectional area (m^2): ")
        area_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.drone_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.drone_update_auth(id_entry, make_entry, model_entry, mass_entry, battery_entry, drag_entry, area_entry))     

        id_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
        id_entry.grid(row=0, column=1, padx=5, pady=5)
        make_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
        make_entry.grid(row=1, column=1, padx=5, pady=5)
        model_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
        model_entry.grid(row=2, column=1, padx=5, pady=5)
        mass_label.grid(row=3, column=0, padx=5, pady=5, sticky="e")
        mass_entry.grid(row=3, column=1, padx=5, pady=5)
        battery_label.grid(row=4, column=0, padx=5, pady=5, sticky="e")
        battery_entry.grid(row=4, column=1, padx=5, pady=5)
        drag_label.grid(row=5, column=0, padx=5, pady=5, sticky="e")
        drag_entry.grid(row=5, column=1, padx=5, pady=5)
        area_label.grid(row=6, column=0, padx=5, pady=5, sticky="e")
        area_entry.grid(row=6, column=1, padx=5, pady=5)
        back_button.grid(row=7, column=0, padx=5, pady=15)
        confirm_button.grid(row=7, column=1, padx=5, pady=15)

    def drone_update_auth(self, id_entry, make_entry, model_entry, mass_entry, battery_entry, drag_entry, area_entry):
        try:
            drone_id = int(id_entry.get())
            make = make_entry.get()
            model = model_entry.get()
            mass = float(mass_entry.get())
            battery = float(battery_entry.get())
            drag = float(drag_entry.get())
            area = float(area_entry.get())

            if not make or not model or mass <= 0 or battery <= 0 or drag <= 0 or area <= 0:
                messagebox.showerror("Input Error", "Enter all values. Enter mass, battery capacity, drag and area as positive real numbers.")
                return

            self.update_drone(drone_id, make, model, mass, battery, drag, area)
            messagebox.showinfo("Success!", "Specified drone has been updated.")
            self.drone_page()

        except:
            messagebox.showerror("Input Error", "Enter integer value of existing drone ID. Enter mass, battery capacity, drag and area as positive real numbers.")

    def wind_page(self):
        self.switch_page()

        back_button = ttk.Button(self.frame, text="Back", command=self.home_page)
        wind_update_button = ttk.Button(self.frame, text="Update Wind", command=self.wind_update)
                
        column_names = ("altitude", "x-velocity vector", "y-velocity vector")
        wind_table = ttk.Treeview(self.frame, columns=column_names, show="headings")
        
        for col in column_names:
            wind_table.heading(col, text=col.capitalize())
            wind_table.column(col, width=100, anchor="center")
        
        wind_table.pack(padx=10, pady=10, fill="both", expand=True)
        back_button.pack(side="left", padx=5, pady=10)
        wind_update_button.pack(side="left", padx=5, pady=10)
        
        for altitude, vectors in self.get_all_wind().items():
            wind_table.insert("", "end", values=(altitude, vectors[0], vectors[1]))

    def wind_update(self):
        self.switch_page()

        altitude_label = ttk.Label(self.frame, text="Altitude (m): ")
        altitude_entry = ttk.Entry(self.frame)
        x_label = ttk.Label(self.frame, text="Wind x-velocity vector (m/s): ")
        x_entry = ttk.Entry(self.frame)
        y_label = ttk.Label(self.frame, text="Wind y-velocity vector (m/s): ")
        y_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.wind_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.wind_update_auth(altitude_entry, x_entry, y_entry))

        altitude_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
        altitude_entry.grid(row=0, column=1, padx=5, pady=5)
        x_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
        x_entry.grid(row=1, column=1, padx=5, pady=5)
        y_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
        y_entry.grid(row=2, column=1, padx=5, pady=5)
        back_button.grid(row=3, column=0, padx=5, pady=15)
        confirm_button.grid(row=3, column=1, padx=5, pady=15)

    def wind_update_auth(self, altitude_entry, x_entry, y_entry):
        try:
            altitude = float(altitude_entry.get())
            x = float(x_entry.get())
            y = float(y_entry.get())

            if altitude < 0:
                messagebox.showerror("Input Error", "Enter positive real altitude value.")
                return

            self.update_wind(altitude, x, y)
            messagebox.showinfo("Success!", "Wind updated at the specified altitude.")
            self.wind_page()

        except:
            messagebox.showerror("Input Error", "All values should be real numbers.")

    def logs_page(self):
        self.switch_page()

        back_button = ttk.Button(self.frame, text="Back", command=self.home_page)
        logs_delete_button = ttk.Button(self.frame, text="Delete mission log", command=self.logs_delete)
                
        column_names = ("mission id", "drone id", "load mass (kg)", "start x", "start y", "start z", "end x", "end y", "end z", "time taken (s)", "energy consumed (j)", "percent energy consumed")
        logs_table = ttk.Treeview(self.frame, columns=column_names, show="headings")
        
        for col in column_names:
            logs_table.heading(col, text=col.capitalize())
            logs_table.column(col, width=100, anchor="center")
        
        logs_table.pack(padx=10, pady=10, fill="both", expand=True)
        back_button.pack(side="left", padx=5, pady=10)
        logs_delete_button.pack(side="left", padx=5, pady=10)
        
        for row in self.get_all_missions():
            logs_table.insert("", "end", values=row)

    def logs_delete(self):
        self.switch_page()

        id_label = ttk.Label(self.frame, text="ID of mission to delete: ")
        id_entry = ttk.Entry(self.frame)
        back_button = ttk.Button(self.frame, text="Back", command=self.logs_page)
        confirm_button = ttk.Button(self.frame, text="Confirm", command=lambda: self.logs_delete_auth(id_entry))

        id_label.pack(pady=(20, 5))
        id_entry.pack(pady=5)
        back_button.pack(pady=10)
        confirm_button.pack(pady=5)

    def logs_delete_auth(self, id_entry):
        try:
            mission_id = int(id_entry.get())
            self.delete_mission(mission_id)
            messagebox.showinfo("Success!", "Specified mission deleted.")
            self.logs_page()

        except:
            messagebox.showerror("Input Error", "Enter existing integer mission ID.")
