# Methodology

## Electromagnetics
- Define topology: 48-slot / 8-pole interior PM (example).
- Material: M19 steel, copper windings; fill factor 0.45 (example).
- Parametric sweep: current density, advance angle, slot dimensions.
- Outputs: torque vs. speed, efficiency map, B-field distribution proxies.

## Thermal
- Lumped-parameter approach calibrated to FEM:
  - Losses: copper (I²R), core, mechanical.
  - Cooling: forced convection over housing fins.
- Outputs: winding temperature vs. load, housing temperature gradients.

## Structural
- Stress analysis under max RPM with safety factor > 1.5 for yield.
- Checks: rotor hoop stress, keyway fillet stress concentration.

## Manufacturability (GD&T)
- Datum scheme for rotor-stator concentricity.
- Tolerances for air-gap positioning and stack-up control.
