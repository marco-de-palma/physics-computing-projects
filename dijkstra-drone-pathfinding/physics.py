import math

"""
The physics model is based on summing the three forms of work that the drone must carry out while getting from node A to node B.
The first kind of work is that done against drag, or air resistance, by taking into account the relative speed of the drone with respect to the wind.
The second is the work done against gravity. If node A is lower than node B, then work must be done to gain gravitational potential energy.
The third is the work done to reach the initial velocity of the drone. This is equivalent to the kinetic energy gained by the drone.

Important assumptions are that the drone reaches its velocity instantly after departure, and does work to mainting it constant throughout the journey.
It is assumed that all drones have the same cruising velocity of 10 m/s.
This is done in order to optimise the energy consumption of the journey, without optimising the time taken.

Wind is assumed to be horizontal only, and it has no upwards or downwards effect on the drone.

"""

g = 9.81 # m/s2 - Gravitational field strength
v = 10 # m/s - Constant cruise velocity

# Main energy cost-calculating function
def energy_cost(start_node, end_node, active_drone, load_mass, wind_cache):

    # Extract and store drone data from the active_drone object
    drone_mass = active_drone.mass_kg
    drag_coeff = active_drone.drag_coeff
    area = active_drone.area_m2
    mass = drone_mass + load_mass

    d = distance(start_node, end_node)
    s_rel = velocity(start_node, end_node, wind_cache, d)

    work1 = drag_work(start_node, end_node, d, drag_coeff, area, s_rel)
    work2 = gravity_work(mass, start_node, end_node)
    work3 = lift_work(mass, d, area, start_node, end_node)

    # Returns the total work necessary from node A to node B. It is made up of work against drag (including wind) and work against gravity
    return work1 + work2 + work3

# Function calculating the work required to maintain the drone at a constant altitude for travelling between the two nodes.
# It is assumed that the surface area of the drone is equal to the area of the rotors.
def lift_work(mass, d, area, start, end):
    t = d / v
    h = (start[2] + end[2]) / 2
    Power = ((mass * g)**(3/2))/(2*density(h)*area)**(1/2)
    W = Power * t
    return W

# Calculate straight-line distance from node A to B
def distance(start, end):
    d = ((end[0] - start[0]) ** 2 + (end[1] - start[1]) ** 2 + (end[2] - start[2]) ** 2) ** (1/2)
    return d

# Density as a function of altitude
def density(altitude):
    return 1.225 * math.e ** (-altitude/8500)

# Calculate relative velocity of the drone with respect to the wind, which is then used in the formula for air resistance
def velocity(start, end, wind, distance):
    wind_vector = interpolate_wind(start, end, wind)

    # If a node points to itself, the velocity of the drone is 0, hence the only velocity is that of the wind
    # However, it doesn't make a difference since over 0 distance, 0 work is done
    if distance == 0:
        return (wind_vector[0]**2 + wind_vector[1]**2 + wind_vector[2]**2) ** (1/2)

    # Calculate the time the drone takes to go from node A to node B
    # Then, divide the displacement vector by time to get the drone's velocity vector
    # Subtract the wind and drone vectors to find relative velocity
    # Calculate the relative speed by finding the absolute value
    drone_time = distance/10
    drone_vector = ((end[0] - start[0]) / drone_time, (end[1] - start[1]) / drone_time, (end[2] - start[2]) / drone_time)
    v_rel = (drone_vector[0] - wind_vector[0], drone_vector[1] - wind_vector[1], drone_vector[2] - wind_vector[2])
    s_rel = (v_rel[0] ** 2 + v_rel[1] ** 2 + v_rel[2] ** 2) ** (1/2)
    return s_rel

# The wind vector over a continuous vertical interval between two nodes is found using linear interpolation
# It is done because wind vectors stored in the database are discrete, not continuous. Wind varies solely with altitude
def interpolate_wind(start, end, wind):

    # Find the average altitude to be the target altitude of the wind vector
    # This works because the drone ascends linearly from node A to node B
    target = (end[2] + start[2]) / 2
    altitudes = sorted(wind.keys())

    # If no wind measurements exist, assume calm conditions
    if not altitudes:
        return (0.0, 0.0, 0.0)

    # Find the closest lower and upper altitudes to the target from the database
    if target <= altitudes[0]:
        return (wind[altitudes[0]][0], wind[altitudes[0]][1], 0)
    elif target >= altitudes[-1]:
        return (wind[altitudes[-1]][0], wind[altitudes[-1]][1], 0)
    else:
        lower = altitudes[0]
        upper = altitudes[-1]

        for i in range(len(altitudes) - 1):
            if altitudes[i] <= target <= altitudes[i+1]:
                lower = altitudes[i]
                upper = altitudes[i+1]
                break

        # Make a weighted average of the wind vectors at the lower and upper altitudes by how close they are to the target
        weight = (target - lower) / (upper - lower)

        lower_wind_x, lower_wind_y = wind[lower]
        upper_wind_x, upper_wind_y = wind[upper]

        interp_x = lower_wind_x + (weight * (upper_wind_x - lower_wind_x))
        interp_y = lower_wind_y + (weight * (upper_wind_y - lower_wind_y))

        return (interp_x, interp_y, 0)


# Calculate work done due to air resistance
def drag_work(start, end, distance, drag_coeff, area, v_rel):
    h = (start[2] + end[2]) / 2
    Force = 0.5 * density(h) * v_rel**2 * area * drag_coeff
    W = Force * distance
    return W

# Calculate work done in going upwards. If going down, it doesn't gain energy
def gravity_work(mass, start, end):
    if end[2] - start[2] > 0:
        W = mass * g * (end[2] - start[2])
    else:
        W = 0
    return W
