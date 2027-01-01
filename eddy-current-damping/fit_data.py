import os
import glob
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# 1. Define the damped sine wave physics model
def damped_sine(t, A0, gamma, omega, phi, offset):
    return A0 * np.exp(-gamma * t) * np.sin(omega * t + phi) + offset

# 2. Find all CSV files in the current folder
folder_path = '.'
csv_files = glob.glob(os.path.join(folder_path, '*.csv'))
csv_files = [f for f in csv_files if 'results_summary.csv' not in f]

results = []

for file in csv_files:
    print(f"Processing {os.path.basename(file)}...")
    
    try:
        # Read the CSV. Assuming column 1 is time (t) and column 2 is position (x)
        df = pd.read_csv(file, header=None, skiprows=1) # Skips the Tracker header row
        
        # Extract columns and remove any empty rows
        t = pd.to_numeric(df.iloc[:, 0], errors='coerce').values
        x = pd.to_numeric(df.iloc[:, 1], errors='coerce').values
        
        valid_data = ~np.isnan(t) & ~np.isnan(x)
        t = t[valid_data]
        x = x[valid_data]
        
        # 3. Provide intelligent initial guesses to prevent the solver from freezing
        A0_guess = (np.max(x) - np.min(x)) / 2
        offset_guess = np.mean(x)
        gamma_guess = 0.2
        omega_guess = 2 * np.pi  # Assumes roughly 1 second per swing. Adjust if needed.
        phi_guess = 0
        
        p0 = [A0_guess, gamma_guess, omega_guess, phi_guess, offset_guess]
        
        # 4. Perform the curve fit
        popt, pcov = curve_fit(damped_sine, t, x, p0=p0, maxfev=10000)
        
        A0, gamma, omega, phi, offset = popt
        
        # 5. Calculate absolute uncertainty from the covariance matrix
        perr = np.sqrt(np.diag(pcov))
        gamma_err = perr[1] 
        
        # Append to results
        results.append({
            'Filename': os.path.basename(file),
            'Gamma (s^-1)': gamma,
            'Gamma Uncertainty': gamma_err,
            'Amplitude A0': A0,
            'Omega (rad/s)': omega,
            'Offset': offset
        })
        
        # 6. Generate and save a verification plot for your IA Appendix
        plt.figure(figsize=(8, 5))
        # Plot the fitted curve underneath (zorder=1) with a thinner line
        t_smooth = np.linspace(min(t), max(t), 1000)
        plt.plot(t_smooth, damped_sine(t_smooth, *popt), label='SciPy Fit', color='blue', linewidth=0.8, zorder=1)

        # Plot raw data points on top (zorder=2) and slightly larger (s=3)
        plt.scatter(t, x, label='Tracker Data', s=3, color='red', alpha=0.7, zorder=2)
        
        plt.title(f"Fit for {os.path.basename(file)}")
        plt.xlabel('Time (s)')
        plt.ylabel('Horizontal Displacement (cm)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.savefig(file.replace('.csv', '_fit.png'), dpi=300)
        plt.close()
        
    except Exception as e:
        print(f"Error processing {file}: {e}. Check your CSV formatting.")

# 7. Export the final results to a summary file
if results:
    results_df = pd.DataFrame(results)
    results_df.to_csv('results_summary.csv', index=False)
    print("\nSuccess! Open 'results_summary.csv' to see your decay coefficients.")
else:
    print("\nNo files processed. Ensure your CSVs are in the same folder as this script.")
