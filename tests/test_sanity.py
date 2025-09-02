import os, pandas as pd

root = os.path.dirname(os.path.dirname(__file__))

def assert_exists(path):
    if not os.path.exists(path):
        raise AssertionError(f"Missing expected file: {path}")

# Check processed data
for f in ["torque_speed_curve.csv","efficiency_map.csv","thermal_profile.csv","rotor_stress.csv"]:
    assert_exists(os.path.join(root, "data/processed", f))

# Sanity checks
ts = pd.read_csv(os.path.join(root, "data/processed/torque_speed_curve.csv"))
assert ts["torque_Nm"].max() > 200, "Torque curve peak too low"

eff = pd.read_csv(os.path.join(root, "data/processed/efficiency_map.csv"))
assert eff["efficiency"].between(50, 100).all(), "Efficiency out of [50,100] range"

th = pd.read_csv(os.path.join(root, "data/processed/thermal_profile.csv"))
assert th["winding_temp_C"].max() < 120, "Thermal profile too hot for demo"

rs = pd.read_csv(os.path.join(root, "data/processed/rotor_stress.csv"))
assert rs["von_mises_stress_MPa"].max() < 900, "Stress exceeds yield proxy"

print("All sanity tests passed.")
