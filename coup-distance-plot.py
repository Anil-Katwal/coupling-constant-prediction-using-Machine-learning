import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("Z-0-only-coup.csv")  # Replace with your actual file name

# Plotting
plt.figure(figsize=(6, 4))
plt.plot(df["distance"], df["Z-0"], marker='o', color='blue', label='Coupling (Z-0)')

# Labels and title
plt.xlabel("Distance (Å)")
plt.ylabel("Coupling (eV)")
plt.title("Distance vs. Coupling (Z-0)")
plt.grid(True)
plt.legend()

# Optional: log scale on y-axis
#plt.yscale("log")

# Show or save
plt.tight_layout()
plt.savefig("distance_vs_coupling.png", dpi=300)
plt.show()
