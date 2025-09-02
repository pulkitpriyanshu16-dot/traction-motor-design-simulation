import os, numpy as np, pandas as pd, matplotlib.pyplot as plt

root = os.path.dirname(os.path.dirname(__file__))
np.random.seed(42)

# Torque-speed
rpm = np.linspace(0, 12000, 200)
base_speed = 4500
stall_torque = 280
torque = []
for r in rpm:
    if r <= base_speed:
        t = stall_torque * (1 - 0.05*np.random.rand())
    else:
        drop = (r - base_speed) / (12000 - base_speed)
        t = stall_torque * max(0.2, 1 - 0.8*drop) * (1 - 0.03*np.random.rand())
    torque.append(t)
df_ts = pd.DataFrame({"rpm": rpm.astype(int), "torque_Nm": torque})
df_ts.to_csv(os.path.join(root, "data/processed/torque_speed_curve.csv"), index=False)

# Efficiency map
speeds = np.linspace(500, 12000, 60)
torques = np.linspace(20, 280, 60)
S, T = np.meshgrid(speeds, torques)
eff = 0.92 - 0.000002*(S-4000)**2 - 0.00001*(T-160)**2
eff = np.clip(eff, 0.65, 0.95)
df_eff = pd.DataFrame({"rpm": S.flatten().astype(int), "torque_Nm": T.flatten(), "efficiency": eff.flatten()*100})
df_eff.to_csv(os.path.join(root, "data/processed/efficiency_map.csv"), index=False)

# Thermal profile
cont_torque = np.linspace(40, 220, 40)
temp = 25 + 0.3*cont_torque + 5*np.sin(cont_torque/30)
df_th = pd.DataFrame({"torque_Nm": cont_torque, "winding_temp_C": temp})
df_th.to_csv(os.path.join(root, "data/processed/thermal_profile.csv"), index=False)

# Rotor stress
stress = 0.000004*(rpm**2) + 60
df_rs = pd.DataFrame({"rpm": rpm.astype(int), "von_mises_stress_MPa": stress})
df_rs.to_csv(os.path.join(root, "data/processed/rotor_stress.csv"), index=False)
print("Synthetic datasets regenerated.")
