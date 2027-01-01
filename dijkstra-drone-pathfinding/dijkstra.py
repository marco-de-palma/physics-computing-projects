import heapq

v = 10 # m/s constant drone velocity

# Calculate the drone's flight time with the energy-optimal path by finding the Uclidean distance between each pair of nodes
def flight_time (path):
    distance = 0
    for i in range(len(path) - 1):
        distance += ((path[i+1][0] - path[i][0]) ** 2 + (path[i+1][1] - path[i][1]) ** 2 + (path[i+1][2] - path[i][2]) ** 2) ** (1/2)

    time = distance / v
    return time

# Finds the most efficient path in terms of energy for the drone to follow, via Dijkstra's algorithm
def shortest_path (grid, start_coords, end_coords):

    distances = {start_coords: 0} # Stores the coordinates and the cost of the shortest path to reach every node in the grid from the starting node
    previous_nodes = {} # Stores node coordinates together with the coordinate of the previous node in the Dijkstra chain
    priorityq = [(0, start_coords)] # Priority queue abstract data structure. Stores two-tuples of node coordinates and the total cost to get there

    # Dijkstra's algorithm repeatedly explores unvisited neighbouring nodes. Heapq is a library used to manage priority queues
    # In this case, coordinates with the lowest weight have highest priority
    while priorityq:
        current_cost, current_coords = heapq.heappop(priorityq)

        if current_coords == end_coords:
            break
        if current_cost > distances.get(current_coords, float('inf')):
            continue

        current_node = grid.get_node(current_coords)
        for neighbour_coords, weight in current_node.neighbours.items():
            new_cost = current_cost + weight

            if new_cost < distances.get(neighbour_coords, float('inf')):
                distances[neighbour_coords] = new_cost
                previous_nodes[neighbour_coords] = current_coords
                heapq.heappush(priorityq, (new_cost, neighbour_coords))

    # Verifies if path exists or is impossible
    if end_coords not in distances:
        return float('inf'), [], 0

    # Reconstructs path
    path = []
    current = end_coords

    while current is not None:
        path.append(current)
        current = previous_nodes.get(current)

    path.reverse()

    minimum_energy = distances[end_coords]
    time = flight_time(path)
    return minimum_energy, path, time
