"""

This Python3 program contains the functions for the numerical methods (Forward Euler, RK2, RK4) and the analytical solution.
It plots the functions for the probabilities and errors. It then shows how error varies with step size. 

"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

plt.style.use('seaborn-v0_8-whitegrid') # Matplotlib styling

h = 1.054571817e-34  # hbar to 1.054571817e-34 for realism
omega = h * 1e9  # Coefficient for Hamiltonian (h * 1e9 is realistic)
dt_values = [1e-9, 5e-10, 2.5e-10, 1.25e-10, 6.25e-11, 3.125e-11, 1.5625e-11, 7.8125e-12, 3.90625e-12, 1.953125e-12, 9.765625e-13] # List of time steps for testing convergence
realistic_dt = 1e-11 # Length of time step (1e-11 is realistic)
T = 20e-9  # Runtime in seconds (20 ns for 3 oscillations)
H = 0.5 * omega * np.array([[0, 1], [1, 0]]) # Example Hamiltonian
psi0 = np.array([1+0j,0+0j], dtype=complex)  # Initial state vector

def calculate_steps(dt):
    return int(round(T / dt))

# Definition of the differential equation
def f(psi, H):
    return -1j / h * H @ psi

# Analytical solution using matrix exponentiation
def analytical_solution(steps, dt):
    trajectory_exact = np.zeros((steps+1,2), dtype=complex)
    for i in range(steps+1):
        t = i * dt
        trajectory_exact[i] = expm(-1j * H * t / h) @ psi0
    return trajectory_exact

# Forward Euler update rule
def forward_euler(steps, dt):
   trajectory_euler = np.zeros((steps+1,2), dtype=complex)
   trajectory_euler[0] = psi0
   for i in range(steps):
       trajectory_euler[i+1] = trajectory_euler[i] + dt * f(trajectory_euler[i], H)
   return trajectory_euler

# Second-order Runge-Kutta (RK2) update rule
def rk2(steps, dt):
    trajectory_rk2 = np.zeros((steps+1,2), dtype=complex)
    trajectory_rk2[0] = psi0
    for i in range(steps):
        k1 = f(trajectory_rk2[i], H)
        k2 = f(trajectory_rk2[i] + 0.5 * dt * k1, H)
        trajectory_rk2[i+1] = trajectory_rk2[i] + dt * k2
    return trajectory_rk2

# Fourth-order Runge-Kutta (RK4) update rule
def rk4(steps, dt):
    trajectory_rk4 = np.zeros((steps+1,2), dtype=complex)
    trajectory_rk4[0] = psi0
    for i in range(steps):
        k1 = f(trajectory_rk4[i], H)
        k2 = f(trajectory_rk4[i] + 0.5 * dt * k1, H)
        k3 = f(trajectory_rk4[i] + 0.5 * dt * k2, H)
        k4 = f(trajectory_rk4[i] + dt * k3, H)
        trajectory_rk4[i+1] = trajectory_rk4[i] + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)
    return trajectory_rk4

# Modularisation of the trajectories
def run_sim(steps, dt):
    fe = forward_euler(steps, dt)
    r2 = rk2(steps, dt)
    r4 = rk4(steps, dt)
    analytical = analytical_solution(steps, dt)

    return fe, r2, r4, analytical

# Function to compute probabilities from the state vector
def probabilities(trajectory):
    probs = np.abs(trajectory)**2
    return probs

# Computes the probability error of each trajectory
def probability_error(trajectory, analytical):
    prob_trajectory = probabilities(trajectory)
    prob_analytical = probabilities(analytical)
    return np.abs(prob_trajectory[:, 1] - prob_analytical[:, 1])

# Computes the norm error of each trajectory
def norm_error(trajectory, steps):
    return [abs(np.linalg.norm(trajectory[i]) - 1) for i in range(steps + 1)]

# Computes the state error of each trajectory
def state_error(trajectory, analytical, steps):
    return [np.linalg.norm(trajectory[i] - analytical[i]) for i in range(steps + 1)]

# It returns a list of the maximum error generated of each type, for each numerical integrator, for each step size
def convergence_data():
    probability_errors = {
        'Euler': [],
        'RK2': [],
        'RK4': []
    }

    norm_errors = {
        'Euler': [],
        'RK2': [],
        'RK4': []
    }

    state_errors = {
        'Euler': [],
        'RK2': [],
        'RK4': []
    }

    for dt in dt_values:
        steps = calculate_steps(dt)
        fe, r2, r4, analytical = run_sim(steps, dt)

        probability_errors['Euler'].append(max(probability_error(fe, analytical)))
        probability_errors['RK2'].append(max(probability_error(r2, analytical)))
        probability_errors['RK4'].append(max(probability_error(r4, analytical)))

        norm_errors['Euler'].append(max(norm_error(fe, steps)))
        norm_errors['RK2'].append(max(norm_error(r2, steps)))
        norm_errors['RK4'].append(max(norm_error(r4, steps)))

        state_errors['Euler'].append(max(state_error(fe, analytical, steps)))
        state_errors['RK2'].append(max(state_error(r2, analytical, steps)))
        state_errors['RK4'].append(max(state_error(r4, analytical, steps)))

    return probability_errors, norm_errors, state_errors

# It returns the experimental orders of each numerical integrator
def convergence_orders(errors):
        orders = []
        for i in range(len(dt_values) - 1):
            order = np.log(errors[i + 1] / errors[i]) / np.log(dt_values[i + 1] / dt_values[i])
            orders.append(order)

        return orders

# Function to plot the probabilities over time
def plot_probabilities():
    steps = calculate_steps(realistic_dt)

    fe, r2, r4, analytical = run_sim(steps, realistic_dt)

    prob_fe = probabilities(fe)
    prob_r2 = probabilities(r2)
    prob_r4 = probabilities(r4)
    prob_analytical = probabilities(analytical)

    xpoints = [i*realistic_dt for i in range(steps+1)]
    ypoints_1 = prob_fe[:,1]
    ypoints_2 = prob_r2[:,1]
    ypoints_3 = prob_r4[:,1]
    ypoints_4 = prob_analytical[:,1]

    plt.plot(xpoints, ypoints_1, label='Euler Method')
    plt.plot(xpoints, ypoints_2, label='RK2 Method')
    plt.plot(xpoints, ypoints_3, label='RK4 Method')
    plt.plot(xpoints, ypoints_4, label='Analytical Solution')

    plt.xlabel('Time (s)')
    plt.ylabel('Probability')
    plt.title('Quantum State Probabilities Over Time')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the error between numerical methods and analytical solution
def plot_probability_error():
    steps = calculate_steps(realistic_dt)

    fe, r2, r4, analytical = run_sim(steps, realistic_dt)

    xpoints = [i*realistic_dt for i in range(steps+1)]
    ypoints_1 = probability_error(fe, analytical)
    ypoints_2 = probability_error(r2, analytical)
    ypoints_3 = probability_error(r4, analytical)

    plt.plot(xpoints, ypoints_1, label='Euler Method')
    plt.plot(xpoints, ypoints_2, label='RK2 Method')
    plt.plot(xpoints, ypoints_3, label='RK4 Method')

    plt.xlabel('Time (s)')
    plt.ylabel('Error')
    plt.yscale('log') #for log scale
    plt.title('Probability Error Over Time')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the error in norm conservation for each method
def plot_norm_error():
    steps = calculate_steps(realistic_dt)
    
    fe, r2, r4, analytical = run_sim(steps, realistic_dt)

    xpoints = [i*realistic_dt for i in range(steps+1)]
    ypoints_1 = norm_error(fe, steps)
    ypoints_2 = norm_error(r2, steps)
    ypoints_3 = norm_error(r4, steps)

    plt.plot(xpoints, ypoints_1, label='Euler Method')
    plt.plot(xpoints, ypoints_2, label='RK2 Method')
    plt.plot(xpoints, ypoints_3, label='RK4 Method')

    plt.xlabel('Time (s)')
    plt.ylabel('Error')
    plt.yscale('log') #for log scale
    plt.title('Norm Conservation Error Over Time')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the error in the state vector compared to the analytical solution
def plot_state_error():
    steps = calculate_steps(realistic_dt)
    
    fe, r2, r4, analytical = run_sim(steps, realistic_dt)

    xpoints = [i*realistic_dt for i in range(steps+1)]
    ypoints_1 = state_error(fe, analytical, steps)
    ypoints_2 = state_error(r2, analytical, steps)
    ypoints_3 = state_error(r4, analytical, steps)

    plt.plot(xpoints, ypoints_1, label='Euler Method')
    plt.plot(xpoints, ypoints_2, label='RK2 Method')
    plt.plot(xpoints, ypoints_3, label='RK4 Method')

    plt.xlabel('Time (s)')
    plt.ylabel('State Vector Error')
    plt.yscale('log') # for log scale
    plt.title('State Vector Error Over Time')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the maximum probability error of each numerical integrator as it varies with step time
def plot_probability_convergence():
    probability_errors, norm_errors, state_errors = convergence_data()

    print(f"Forward Euler Probability Order: {convergence_orders(probability_errors['Euler'])}")
    print(f"RK2 Probability Order: {convergence_orders(probability_errors['RK2'])}")
    print(f"RK4 Probability Order: {convergence_orders(probability_errors['RK4'])}")

    plt.loglog(dt_values, probability_errors['Euler'], 'o-', label='Euler Method')
    plt.loglog(dt_values, probability_errors['RK2'], 'o-', label='RK2 Method')
    plt.loglog(dt_values, probability_errors['RK4'], 'o-', label='RK4 Method')

    plt.xlabel('Timestep (s)')
    plt.ylabel('Maximum Probability Error')
    plt.title('Probability Error vs Timestep')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the maximum norm error of each numerical integrator as it varies with step time
def plot_norm_convergence():
    probability_errors, norm_errors, state_errors = convergence_data()

    print(f"Forward Euler Norm Order: {convergence_orders(norm_errors['Euler'])}")
    print(f"RK2 Norm Order: {convergence_orders(norm_errors['RK2'])}")
    print(f"RK4 Norm Order: {convergence_orders(norm_errors['RK4'])}")

    plt.loglog(dt_values, norm_errors['Euler'], 'o-', label='Euler Method')
    plt.loglog(dt_values, norm_errors['RK2'], 'o-', label='RK2 Method')
    plt.loglog(dt_values, norm_errors['RK4'], 'o-', label='RK4 Method')

    plt.xlabel('Timestep (s)')
    plt.ylabel('Maximum Norm Conservation Error')
    plt.title('Norm Conservation Error vs Timestep')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

# Function to plot the maximum state error of each numerical integrator as it varies with step time
def plot_state_convergence():
    probability_errors, norm_errors, state_errors = convergence_data()

    print(f"Forward Euler State Orders: {convergence_orders(state_errors['Euler'])}")
    print(f"RK2 State Orders: {convergence_orders(state_errors['RK2'])}")
    print(f"RK4 State Orders: {convergence_orders(state_errors['RK4'])}")

    plt.loglog(dt_values, state_errors['Euler'], 'o-', label='Euler Method')
    plt.loglog(dt_values, state_errors['RK2'], 'o-', label='RK2 Method')
    plt.loglog(dt_values, state_errors['RK4'], 'o-', label='RK4 Method')

    plt.xlabel('Timestep (s)')
    plt.ylabel('Maximum State Vector Error')
    plt.title('State Vector Error vs Timestep')
    plt.legend()
    plt.minorticks_on()
    plt.grid(True, which='major', axis='both', color='#cccccc', linestyle='-', linewidth=1.2, alpha=0.7)
    plt.grid(True, which='minor', axis='both', color='#e0e0e0', linestyle='-', linewidth=0.8, alpha=0.4)
    plt.show()

