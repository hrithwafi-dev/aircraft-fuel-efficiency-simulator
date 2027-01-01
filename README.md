# Aircraft Fuel Efficiency Simulator

A Python-based aerospace engineering project investigating how wing geometry and structural weight affect aircraft drag and fuel consumption.

## Project Overview

This project explores how different aircraft wing designs affect aerodynamic efficiency and fuel consumption.

Three wing configurations with different wingspans are compared using Python.

The simulator calculates:
- Wing aspect ratio
- Required lift coefficient
- Induced drag coefficient
- Total aerodynamic drag
- Estimated fuel consumption
- Fuel savings between wing designs

The main objective is to investigate whether increasing wingspan can reduce fuel consumption enough to compensate for additional structural weight.

## Engineering Principles

The simulator uses fundamental aerospace engineering equations:

**1. Dynamic Pressure**

q = ½ρV²

**2. Wing Aspect Ratio**

AR = b² / S

**3. Lift Coefficient Required for Level Flight**

CL = W / (qS)

**4. Induced Drag Coefficient**

CDi = CL² / (πeAR)

**5. Total Drag Coefficient**

CD = CD0 + CDi

**6. Aerodynamic Drag**

D = qSCD

**7. Fuel Consumption**

Fuel = TSFC × Thrust × Flight Time

## Wing Configurations

The simulator compares three hypothetical wing designs:

| Design | Wingspan | Additional Structural Mass |
|---|---:|---:|
| Wing A | 12 m | 0 kg |
| Wing B | 15 m | 300 kg |
| Wing C | 20 m | 1000 kg |

All three designs use the same wing area of 30 m².

The additional structural masses are hypothetical values used to investigate the trade-off between aerodynamic efficiency and structural weight.

## Results

The simulator produced the following estimated fuel consumption over a 10-hour flight:

| Design | Drag (N) | Fuel Consumption (kg) |
|---|---:|---:|
| Wing A | 4328.76 | 2493.37 |
| Wing B | 4158.52 | 2395.31 |
| Wing C | 4042.74 | 2328.62 |

Wing C produced the lowest estimated fuel consumption despite having the greatest structural mass.

Compared with Wing A, Wing C saved approximately 164.75 kg of fuel over the simulated flight.

## Limitations

This simulator is an educational engineering model, not a certified aircraft performance prediction tool.

The model assumes:
- Constant airspeed throughout the flight.
- Steady, level flight.
- Constant specific fuel consumption.
- Identical wing area and zero-lift drag coefficient for all designs.
- Simplified structural mass estimates.
- No changes in aircraft mass as fuel is consumed.

It does not account for detailed engine performance, structural bending loads, compressibility effects, or real-world aerodynamic interactions.

## Technologies Used

- Python
- NumPy
- Matplotlib

## How to Run

1. Install the required dependencies:

   `pip install -r requirements.txt`

2. Run the simulator:

   `python fuel_efficiency_simulator.py`
   
   pip install -r requirements.txt
python fuel_efficiency_simulator.py