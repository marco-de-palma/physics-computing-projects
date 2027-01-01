import csv
import time
from datetime import datetime
from gpiozero import MCP3008 # Imports the MCP3008 class to read analog inputs.
import pygame

adc = MCP3008(channel=0) # Uses channel 0 of the ADC.
VREF = 3.3 # Reference voltage (V)
CSV_FILE = "intensity_grayscale.csv" # Output filename where readings are saved.

pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.mouse.set_visible(False)

print("Starting 0-255 grayscale sweep.")

with open(CSV_FILE, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Grayscale_0_255", "Raw_ADC_0_1023", "Voltage_V", "Relative_Intensity"]) # Column headers.
    try:
        for gray in range(256): # Iterates from 0 to 255
            
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    raise KeyboardInterrupt # User input raises interrupt
            
            screen.fill((gray, gray, gray)) # (R, G, B) to be displayed on screen.
            pygame.display.flip()
            time.sleep(0.2) # Time between transitions to allow the intensity reading.
            
            raw = adc.raw_value # Photodiode reading (0 max intensity, 1023 min).
            voltage = adc.value * VREF # Voltage in photodiode (V)
            intensity = 1023 - raw # To make reading more intuitive (1023 max intensity, 0 min).
            
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            print(f"[{timestamp}] Gray: {gray:3d} | Raw: {raw:4d} | Voltage: {voltage:.3f} V | Light Intensity: {intensity:4d}")
            writer.writerow([timestamp, gray, raw, f"{voltage:.3f}", intensity])
            file.flush() # Writes results to the CSV file.

    except KeyboardInterrupt:
        print(f"\nStopped early by user.")
    
    finally:
        pygame.quit()
        print(f"Finished. Data saved to {CSV_FILE}.")
