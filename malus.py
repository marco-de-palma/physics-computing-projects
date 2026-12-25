import numpy as np
import pandas as pd

# Load CSV
df = pd.read_csv("intensity_grayscale.csv")

intensity_col = "Relative_Intensity"

i_min = df[intensity_col].min()
i_max = df[intensity_col].max()

if i_max == i_min:
  raise ValueError("Cannot normalize intensity because I_max equals I_min (division by zero).")

# Normalised intensity: (I(g) - I_min) / (I_max - I_min)
df["Normalized_Intensity"] = (df[intensity_col] - i_min) / (i_max - i_min)

# Clip to [0, 1] to avoid floating-point or noise domain errors in sqrt/arccos
clipped_norm = np.clip(df["Normalized_Intensity"], 0.0, 1.0)

# Polarisation rotation angle theta from Malus's law: I_norm = cos^2(theta)
df["Theta_rad"] = np.arccos(np.sqrt(clipped_norm))
df["Theta_deg"] = np.degrees(df["Theta_rad"])

# Save updated CSV
df.to_csv("intensity_grayscale.csv", index=False)
