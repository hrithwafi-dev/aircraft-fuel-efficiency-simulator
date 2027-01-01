# Aircraft Fuel Efficiency Simulator

A Python-based aerospace engineering project investigating how wing geometry and additional structural mass affect aerodynamic drag and estimated fuel consumption.

## Project Overview

This project compares three hypothetical wing configurations with different wingspans. It investigates whether the reduction in induced drag from a higher aspect ratio can offset the additional mass assigned to a longer wing.

The simulator calculates:
- Wing aspect ratio
- Lift coefficient required for steady, level flight
- Induced drag coefficient
- Total aerodynamic drag
- Fuel consumption with the modelled aircraft mass updated as fuel is burned
- Fuel-consumption differences between configurations
- A structural-mass break-even estimate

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

**Fuel flow rate**

`Fuel flow = TSFC × Thrust`

The model assumes required thrust is equal to aerodynamic drag in steady, level flight. Fuel is burned in 10-second time steps, and the modelled aircraft mass is reduced by the fuel burned during each step.

## Wing Configurations

| Design | Wingspan | Additional structural mass |
|---|---:|---:|
| Wing A | 12 m | 0 kg |
| Wing B | 15 m | 300 kg |
| Wing C | 20 m | 1,000 kg |

All configurations use a wing area of 30 m². The additional structural masses are hypothetical inputs, not measured structural estimates.

## Results

Estimated fuel consumption over the modelled 10-hour flight:

| Design | Starting mass (kg) | Fuel consumption (kg) |
|---|---:|---:|
| Wing A | 4,000 | 2,314.11 |
| Wing B | 4,300 | 2,272.36 |
| Wing C | 5,000 | 2,246.90 |

Within the assumptions of this model, Wing C has the lowest estimated fuel consumption. It uses approximately 67.21 kg less fuel than Wing A over the modelled flight.

The break-even analysis estimates that Wing C can carry approximately 1,383.9 kg of additional structural mass before its modelled fuel consumption reaches that of Wing B.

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
- The stated starting mass is the initial gross mass available to the simulation.

The model does not define a separate dry aircraft mass, minimum landing mass, or usable fuel capacity. Consequently, although fuel burn reduces the simulated mass, the results do not verify that a real aircraft could carry or burn the calculated fuel quantity. It also omits structural bending loads, detailed engine maps, compressibility, viscous flow effects, aeroelasticity, and changes in aerodynamic efficiency with operating conditions. Results should be interpreted only as a controlled comparison within this simplified model.

## Technologies

- Python
- Matplotlib

## How to Run

1. Install Python 3.
2. Install the dependency:

   `python -m pip install -r requirements.txt`

3. Run the simulator from the project directory:

   `python fuel_efficiency_simulator.py`
