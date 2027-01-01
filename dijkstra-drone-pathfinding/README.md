# Energy-Efficient 3D Drone Pathfinding

This project involves developing a software application to calculate energy-efficient drone routes through three-dimensional environments.

The application uses Dijkstra's algorithm, adapted to minimise energy expenditure rather than geometric distance. Its energy model accounts for factors such as aerodynamic drag, vertical displacement and changes in kinetic energy, alongside altitude-dependent wind.

## Prerequisites

* Python 3
* Python packages: tkinter, math, heapq, sqlite3, os.

## Method

The application represents the environment as a network of 3D waypoints and calculates the energy cost of travelling between them. It uses interpolated wind data and a priority queue to identify feasible, energy-efficient routes subject to the drone's battery constraints.

## Context

This project was developed as part of my IB Computer Science Internal Assessment.
