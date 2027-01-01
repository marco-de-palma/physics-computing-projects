import physics

# Class for all nodes. Each object stores its own coordinates and a dictionary of its neighbours with energy costs for each
class Node:
    def __init__ (self, x, y, z):
        self.coords = (x, y, z)
        self.neighbours = {}

    def add_neighbour (self, neighbour_coords, weight):
        self.neighbours[neighbour_coords] = weight

    # For debugging: shows which node is being used
    def __repr__ (self):
        return f'Node{self.coords}'

# The class for the grid in which the drone moves. Holds a dictionary of all its nodes and their coordinates
class Grid:
    def __init__ (self, x_range, y_range, z_range, resolution):
        self.resolution = resolution
        self.nodes = {}
        self.generate_grid(x_range, y_range, z_range)

    # Generates all of the points in the grid within ranges on all three axes and a step size (resolution)
    def generate_grid(self, x_range, y_range, z_range):
        for x in range(x_range[0], x_range[1] + 1, self.resolution):
            for y in range(y_range[0], y_range[1] + 1, self.resolution):
                for z in range(z_range[0], z_range[1] + 1, self.resolution):
                    coords = (x, y, z)
                    self.nodes[coords] = Node(x, y, z)

    # Generates the energy weightings of moving between each node and all of its neighbours
    def generate_edges(self, active_drone, load_mass, wind_cache):

        # Each node has 26 neighbours: up, down, left, right, in front, behind and all of the diagonals
        directions = [(self.resolution, 0, 0), (-self.resolution, 0, 0), 
                      (0, self.resolution, 0), (0, -self.resolution, 0), 
                      (0, 0, self.resolution), (0, 0, -self.resolution),
                      (self.resolution, self.resolution, 0), (self.resolution, -self.resolution, 0), (-self.resolution, self.resolution, 0), (-self.resolution, -self.resolution, 0),
                      (0, self.resolution, self.resolution), (0, -self.resolution, self.resolution), (0, self.resolution, -self.resolution), (0, -self.resolution, -self.resolution),
                      (self.resolution, 0, self.resolution), (self.resolution, 0, -self.resolution), (-self.resolution, 0, self.resolution), (-self.resolution, 0, -self.resolution),
                      (self.resolution, self.resolution, self.resolution), (-self.resolution, self.resolution, self.resolution), (self.resolution, -self.resolution, self.resolution), (self.resolution, self.resolution, -self.resolution), (-self.resolution, -self.resolution, self.resolution), (-self.resolution, self.resolution, -self.resolution), (self.resolution, -self.resolution, -self.resolution), (-self.resolution, -self.resolution, -self.resolution)]

        # Each neighbour is found by adding the resolution step size to the coordinate values of the original node for each direction
        for coords, node in self.nodes.items():
            for dx, dy, dz in directions:
                neighbour_coords = (coords[0] + dx, coords[1] + dy, coords[2] + dz)

                # Verifies whether the neighbour is within the boundaries of the grid and the calculates the energy cost
                if neighbour_coords in self.nodes:
                    energy_cost = physics.energy_cost(coords, neighbour_coords, active_drone, load_mass, wind_cache)
                    node.add_neighbour(neighbour_coords, energy_cost)

    def get_node(self, node_coords):
        return self.nodes[node_coords]

    def get_all_nodes(self):
        return self.nodes
            