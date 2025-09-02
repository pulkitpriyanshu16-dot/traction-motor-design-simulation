import os, pandas as pd, numpy as np, matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(__file__))
df = pd.read_csv(os.path.join(root, "data/processed/efficiency_map.csv"))
pv = df.pivot_table(index="torque_Nm", columns="rpm", values="efficiency")
X = pv.columns.values
Y = pv.index.values
Z = pv.values
os.makedirs(os.path.join(root, "results/figures"), exist_ok=True)
plt.figure()
cs = plt.contourf(X, Y, Z, levels=15)
cbar = plt.colorbar(cs)
cbar.set_label("Efficiency (%)")
plt.title("Efficiency Map")
plt.xlabel("Speed (RPM)")
plt.ylabel("Torque (Nm)")
plt.tight_layout()
plt.savefig(os.path.join(root, "results/figures/efficiency_map.png"), dpi=180)
print("Saved efficiency_map.png")
