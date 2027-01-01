# Aircraft Fuel Efficiency Simulator

A Python-based aerospace engineering project investigating how wing geometry and additional structural mass affect aerodynamic drag and estimated fuel consumption.

## Project Overview

This project compares three hypothetical wing configurations with different wingspans. It investigates whether the reduction in induced drag from a higher aspect ratio can offset the additional mass assigned to a longer wing.

The simulator calculates:
- Wing aspect ratio
- Lift coefficient required for steady, level flight
- Induced drag coefficient
- Total aerodynamic drag
- Estimated fuel consumption
- Fuel-consumption differences between configurations

## Engineering Model

The model uses the following relationships:

**Dynamic pressure**

`q = 0.5 × ρ × V²`

**Wing aspect ratio**

`AR = b² / S`

**Lift coefficient for steady, level flight**

`CL = W / (qS)`

**Induced drag coefficient**

`CDi = CL² / (π × e × AR)`

**Total drag coefficient**

`CD = CD0 + CDi`

**Aerodynamic drag**

`D = q × S × CD`

**Estimated fuel consumed**

`Fuel = TSFC × Thrust × Time`

The implementation assumes required thrust is equal to aerodynamic drag in steady, level flight.

## Wing Configurations

| Design | Wingspan | Additional structural mass |
|---|---:|---:|
| Wing A | 12 m | 0 kg |
| Wing B | 15 m | 300 kg |
| Wing C | 20 m | 1,000 kg |

All configurations use a wing area of 30 m². The additional structural masses are hypothetical inputs, not measured structural estimates.

## Results

Estimated fuel consumption over the modelled 10-hour flight:

| Design | Drag (N) | Fuel consumption (kg) |
|---|---:|---:|
| Wing A | 4,328.76 | 2,493.37 |
| Wing B | 4,158.52 | 2,395.31 |
| Wing C | 4,042.74 | 2,328.62 |

Within the assumptions of this model, Wing C has the lowest estimated fuel consumption. It uses approximately 164.75 kg less fuel than Wing A over the modelled flight.

## Fuel Consumption vs. Additional Structural Mass

![Fuel consumption versus additional structural mass](fuel_consumption_graph.png)

## Limitations

This is an educational, simplified model and is not suitable for aircraft design certification or real-world performance prediction.

The model assumes:
- Constant airspeed and air density.
- Steady, level flight.
- Constant specific fuel consumption.
- Constant wing area and zero-lift drag coefficient across configurations.
- Simplified, hypothetical additional structural masses.
- Required thrust equal to drag.
- No change in aircraft mass as fuel is consumed.

It does not model structural bending loads, detailed engine maps, compressibility, viscous flow effects, aeroelasticity, or changes in aerodynamic efficiency with operating conditions. The results should therefore be interpreted as a controlled comparison within the model, not as a prediction for a real aircraft.

## Technologies

- Python
- Matplotlib

## How to Run

1. Install Python 3.
2. Install the dependency:

   `python -m pip install -r requirements.txt`

3. Run the simulator from the project directory:

   `python fuel_efficiency_simulator.py`
