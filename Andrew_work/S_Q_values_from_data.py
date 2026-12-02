
import pandas as pd
import numpy as np

# Assumed power factor (lagging)
pf = 0.95

# Load original CSV file
df = pd.read_csv(r"C:\Users\ak2pa\OneDrive\Documents\CSU\Fall 2026\ECE 401\Demand Script\Larimer_demand.csv")

# Get MW demand from the second column
P = df.iloc[:, 1]

# Calculate apparent power (MVA)
S = P / pf

# Calculate reactive power (MVAr)
Q = P * np.tan(np.arccos(pf))

# Add new columns
df["S_MVA"] = S
df["Q_MVAr"] = Q

# Save as a new CSV file
df.to_csv("Larimer_demand_with_S_Q.csv", index=False)

print("New file created successfully!")
print("Assumed power factor:", pf)

