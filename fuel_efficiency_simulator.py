import matplotlib.pyplot as plt
import math

# ==========================================
# AIRCRAFT FUEL EFFICIENCY SIMULATOR V2
# ==========================================

# FLIGHT CONDITIONS
air_density = 1.225
airspeed = 100
flight_time = 10 * 3600
gravity = 9.81

# BASE AIRCRAFT PROPERTIES
base_mass = 4000
wing_area = 30

# ENGINE PROPERTIES
tsfc = 0.000016

# WING DESIGNS
wing_designs = {
    "Wing A": {
        "wingspan": 12,
        "extra_mass": 0,
        "oswald_factor": 0.85,
        "cd0": 0.02
    },

    "Wing B": {
        "wingspan": 15,
        "extra_mass": 300,
        "oswald_factor": 0.85,
        "cd0": 0.02
    },

    "Wing C": {
        "wingspan": 20,
        "extra_mass": 1000,
        "oswald_factor": 0.85,
        "cd0": 0.02
    }
}

results = {}

print("\n========== AIRCRAFT DESIGN COMPARISON V2 ==========")

for name, design in wing_designs.items():

    # STEP 1: MASS AND WEIGHT
    total_mass = base_mass + design["extra_mass"]
    weight = total_mass * gravity

    # STEP 2: WING GEOMETRY
    aspect_ratio = design["wingspan"]**2 / wing_area

    # STEP 3: REQUIRED LIFT COEFFICIENT
    dynamic_pressure = 0.5 * air_density * airspeed**2

    cl = weight / (dynamic_pressure * wing_area)

    # STEP 4: INDUCED DRAG
    induced_cd = (
        cl**2 /
        (math.pi * design["oswald_factor"] * aspect_ratio)
    )

    # STEP 5: TOTAL DRAG
    total_cd = design["cd0"] + induced_cd

    drag = dynamic_pressure * wing_area * total_cd

    # STEP 6: FUEL CONSUMPTION
    required_thrust = drag
    fuel_flow = tsfc * required_thrust

    hourly_fuel = fuel_flow * 3600
    total_fuel = fuel_flow * flight_time

    # STORE RESULTS
    results[name] = {
        "mass": total_mass,
        "weight": weight,
        "cl": cl,
        "aspect_ratio": aspect_ratio,
        "drag": drag,
        "fuel_per_hour": hourly_fuel,
        "total_fuel": total_fuel
    }

    # DISPLAY RESULTS
    print(f"\n========== {name} ==========")

    print(f"Wingspan: {design['wingspan']} m")
    print(f"Extra structural mass: {design['extra_mass']} kg")
    print(f"Total aircraft mass: {total_mass} kg")
    print(f"Required lift coefficient: {cl:.4f}")
    print(f"Aspect ratio: {aspect_ratio:.2f}")
    print(f"Induced drag coefficient: {induced_cd:.5f}")
    print(f"Total drag: {drag:.2f} N")
    print(f"Fuel per hour: {hourly_fuel:.2f} kg")
    print(f"Fuel for 10 hours: {total_fuel:.2f} kg")


# STEP 7: COMPARE DESIGNS

baseline = results["Wing A"]["total_fuel"]

print("\n========== FINAL COMPARISON ==========")

for name, result in results.items():

    saved = baseline - result["total_fuel"]
    percentage = saved / baseline * 100

    print(f"\n{name}")
    print(f"Total fuel: {result['total_fuel']:.2f} kg")
    print(f"Fuel saved vs Wing A: {saved:.2f} kg")
    print(f"Fuel reduction: {percentage:.2f}%")


# STEP 8: FIND MOST FUEL-EFFICIENT DESIGN

best_design = min(
    results,
    key=lambda name: results[name]["total_fuel"]
)

print("\n========================================")
print(f"Most fuel-efficient design: {best_design}")
print("========================================")
# ==========================================
# BINARY SEARCH BREAK-EVEN ANALYSIS
# ==========================================

def calculate_wing_c_fuel(extra_mass):

    total_mass = base_mass + extra_mass

    wingspan = 20
    aspect_ratio = wingspan**2 / wing_area

    dynamic_pressure = 0.5 * air_density * airspeed**2

    cl = (
        total_mass * gravity
        / (dynamic_pressure * wing_area)
    )

    induced_cd = (
        cl**2 / (math.pi * 0.85 * aspect_ratio)
    )

    total_cd = 0.02 + induced_cd

    drag = dynamic_pressure * wing_area * total_cd

    fuel = tsfc * drag * flight_time

    return fuel


# Wing B is our comparison baseline
wing_b_fuel = results["Wing B"]["total_fuel"]

# Search boundaries
low = 1000
high = 3000

# Desired precision
tolerance = 0.01

iterations = 0

while high - low > tolerance:

    midpoint = (low + high) / 2

    wing_c_fuel = calculate_wing_c_fuel(midpoint)

    if wing_c_fuel < wing_b_fuel:

        low = midpoint

    else:

        high = midpoint

    iterations += 1


# Final result
break_even_mass = (low + high) / 2

print("\n========== BINARY SEARCH RESULTS ==========")

print(f"Break-even structural mass: {break_even_mass:.2f} kg")

print(f"Fuel consumption: {wing_b_fuel:.2f} kg")

print(f"Iterations required: {iterations}")

print("==========================================")
# ==========================================
# STEP 9: STRUCTURAL WEIGHT GRAPH
# ==========================================

wing_c_masses = range(0, 3001, 25)

wing_b_fuel = results["Wing B"]["total_fuel"]

wing_c_fuel_values = []

for extra_mass in wing_c_masses:

    total_mass = base_mass + extra_mass

    wing_c_ar = 20**2 / wing_area

    wing_c_cl = (
        total_mass * gravity
        / (dynamic_pressure * wing_area)
    )

    wing_c_induced_cd = (
        wing_c_cl**2
        / (math.pi * 0.85 * wing_c_ar)
    )

    wing_c_total_cd = 0.02 + wing_c_induced_cd

    wing_c_drag = (
        dynamic_pressure * wing_area * wing_c_total_cd
    )

    fuel = tsfc * wing_c_drag * flight_time

    wing_c_fuel_values.append(fuel)


# ==========================================
# PLOT THE RESULTS
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    list(wing_c_masses),
    wing_c_fuel_values,
    label="Wing C",
    linewidth=2
)

plt.axhline(
    y=wing_b_fuel,
    linestyle="--",
    label="Wing B fuel consumption"
)

plt.axvline(
    x=break_even_mass,
    linestyle=":",
    label="Approximate break-even mass"
)

plt.xlabel("Additional Structural Mass (kg)")
plt.ylabel("Fuel Consumption over 10 Hours (kg)")

plt.title("Wing C Fuel Consumption vs Structural Mass")

plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
# ==========================================
# STEP 10: AUTOMATIC ENGINEERING REPORT
# ==========================================

print("\n")
print("=" * 55)
print("          AIRCRAFT ENGINEERING REPORT")
print("=" * 55)

# Identify the most fuel-efficient design
best_design = min(
    results,
    key=lambda name: results[name]["total_fuel"]
)

best_fuel = results[best_design]["total_fuel"]

print("\n1. FUEL EFFICIENCY RANKING")

ranking = sorted(
    results.items(),
    key=lambda item: item[1]["total_fuel"]
)

for position, (name, data) in enumerate(ranking, start=1):

    print(f"\nRank {position}: {name}")
    print(f"Fuel consumption: {data['total_fuel']:.2f} kg")
    print(f"Aircraft mass: {data['mass']:.2f} kg")
    print(f"Total drag: {data['drag']:.2f} N")


# Compare fuel consumption
print("\n2. ADDITIONAL FUEL CONSUMPTION VS BEST DESIGN")

for name, data in results.items():

    fuel_saved = data["total_fuel"] - best_fuel

    print(
        f"{name}: {fuel_saved:.2f} kg "
        f"difference from the best design"
    )


# Engineering conclusion
print("\n3. ENGINEERING CONCLUSION")

print(f"\nThe most fuel-efficient design is {best_design}.")

print(
    f"It consumes {best_fuel:.2f} kg of fuel "
    "over the simulated 10-hour flight."
)

print(
    "\nThe comparison considers aerodynamic drag "
    "and additional structural mass."
)

print(
    "\nIMPORTANT: Results depend on the assumed "
    "aircraft properties and simplified aerodynamic model."
)

print("\n" + "=" * 55)
print("             END OF REPORT")
print("=" * 55)