# Aircraft Fuel Efficiency Simulator

A Python-based aerospace engineering project investigating how wing geometry and additional structural mass affect aerodynamic drag and estimated fuel consumption.

## Project Overview

This project compares three hypothetical wing configurations with different wingspans. It investigates whether the reduction in induced drag from a higher aspect ratio can offset the additional mass assigned to a longer wing.

The simulator estimates:
- Wing aspect ratio
- Lift coefficient required for steady, level flight
- Induced and total drag
- Fuel consumption over a 10-hour flight
- Remaining fuel after the simulated flight
- Fuel-efficiency differences between configurations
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

The model assumes required thrust is equal to aerodynamic drag in steady, level flight. Fuel is burned in 10-second time steps. At each step, the simulator updates fuel remaining and recalculates aircraft mass as dry mass plus remaining fuel.

## Assumptions and Wing Configurations

The simulation uses a hypothetical initial fuel load of **3,000 kg** for each configuration. The base dry aircraft mass is 4,000 kg, before adding the structural mass assigned to each wing.

| Design | Wingspan | Additional structural mass | Initial gross mass |
|---|---:|---:|---:|
| Wing A | 12 m | 0 kg | 7,000 kg |
| Wing B | 15 m | 300 kg | 7,300 kg |
| Wing C | 20 m | 1,000 kg | 8,000 kg |

All configurations use a wing area of 30 m². The additional structural masses are hypothetical inputs, not measured structural estimates.

## Results

Estimated fuel consumption over the modelled 10-hour flight:

| Design | Fuel consumed | Fuel remaining |
|---|---:|---:|
| Wing A | 2,848.34 kg | 151.66 kg |
| Wing B | 2,655.82 kg | 344.18 kg |
| Wing C | 2,504.34 kg | 495.66 kg |

Within the assumptions of this model, Wing C has the lowest estimated fuel consumption. It uses approximately 344.00 kg less fuel than Wing A over the modelled flight.

The break-even analysis estimates that Wing C can carry approximately **2,296.6 kg** of additional structural mass before its modelled fuel consumption reaches that of Wing B.

These are model outputs, not measured aircraft performance data.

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
- A fixed initial fuel load of 3,000 kg and a base dry aircraft mass of 4,000 kg.

The model does not include a minimum landing-fuel reserve, detailed engine maps, structural bending loads, compressibility, viscous flow effects, aeroelasticity, or changes in aerodynamic efficiency with operating conditions. The fuel load is a modelling assumption selected to allow the simulated 10-hour comparisons to complete; it is not a claim about the fuel capacity of a real aircraft. Results should be interpreted only as a controlled comparison within this simplified model.

## Technologies

- Python
- Matplotlib

## How to Run

1. Install Python 3.
2. Install the dependency:

   `python -m pip install -r requirements.txt`

3. Run the simulator from the project directory:

   `python fuel_efficiency_simulator.py`
