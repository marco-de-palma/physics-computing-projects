import csv
import time
from datetime import datetime
from gpiozero import MCP3008 # Imports the MCP3008 class to read analog inputs.

adc = MCP3008(channel=0) # Uses channel 0 of the ADC.
VREF = 3.3 # Reference voltage (V).
CSV_FILE = "intensity_baseline.csv" # Output filename where readings are saved.
print("Starting analog intensity test. Press STOP to end.")
with open(CSV_FILE, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Raw_adc_0_1023", "Voltage_V", "Relative_Intensity"]) # Column headers.
    try:
        while True:
            raw = adc.raw_value # Photodiode reading (0 max intensity, 1023 min).
            voltage = adc.value * VREF # Voltage in photodiode (V).
            intensity = 1023-raw # To make reading more intuitive (1023 max intensity, 0 min).
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            print(f"[{timestamp}] Raw: {raw:4d} | Voltage: {voltage:.3f} V | Light Intensity: {intensity:4d}")
            writer.writerow([timestamp, raw, f"{voltage:.3f}", intensity])
            file.flush() # Writes results to the CSV file.
            time.sleep(0.2) # Time between readings.
    except KeyboardInterrupt:
        print(f"\nStopped. Data saved to {CSV_FILE}.")
