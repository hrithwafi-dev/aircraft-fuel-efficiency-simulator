import math
from pathlib import Path

import matplotlib.pyplot as plt


# ============================================================
# AIRCRAFT FUEL EFFICIENCY SIMULATOR
# ============================================================

# Flight conditions
AIR_DENSITY = 1.225          # kg/m^3
AIRSPEED = 100.0             # m/s
FLIGHT_TIME = 10 * 60 * 60   # seconds
TIME_STEP = 10.0             # seconds

# Aircraft and wing properties
BASE_AIRCRAFT_MASS = 4000.0  # kg, mass at the start of the simulation
WING_AREA = 30.0             # m^2
GRAVITY = 9.81               # m/s^2

# Simplified engine model
TSFC = 0.000016              # kg/(N*s), assumed constant

# Shared aerodynamic assumptions
OSWALD_EFFICIENCY = 0.85
ZERO_LIFT_DRAG_COEFFICIENT = 0.02

# Hypothetical wing configurations
WING_DESIGNS = {
    "Wing A": {
        "wingspan": 12.0,
        "additional_mass": 0.0,
    },
    "Wing B": {
        "wingspan": 15.0,
        "additional_mass": 300.0,
    },
    "Wing C": {
        "wingspan": 20.0,
        "additional_mass": 1000.0,
    },
}


def calculate_aerodynamics(mass, wingspan):
    """Calculate lift and drag for steady, level flight at the set airspeed."""
    dynamic_pressure = 0.5 * AIR_DENSITY * AIRSPEED**2
    aspect_ratio = wingspan**2 / WING_AREA
    weight = mass * GRAVITY

    lift_coefficient = weight / (dynamic_pressure * WING_AREA)
    induced_drag_coefficient = (
        lift_coefficient**2
        / (math.pi * OSWALD_EFFICIENCY * aspect_ratio)
    )
    total_drag_coefficient = (
        ZERO_LIFT_DRAG_COEFFICIENT + induced_drag_coefficient
    )
    drag = dynamic_pressure * WING_AREA * total_drag_coefficient

    return {
        "dynamic_pressure": dynamic_pressure,
        "aspect_ratio": aspect_ratio,
        "lift_coefficient": lift_coefficient,
        "induced_drag_coefficient": induced_drag_coefficient,
        "total_drag_coefficient": total_drag_coefficient,
        "drag": drag,
    }


def simulate_flight(wing_name, design, time_step=TIME_STEP):
    """Estimate fuel burn while updating aircraft mass throughout the flight."""
    if time_step <= 0:
        raise ValueError("Time step must be greater than zero.")

    wingspan = design["wingspan"]
    initial_mass = BASE_AIRCRAFT_MASS + design["additional_mass"]
    current_mass = initial_mass

    elapsed_time = 0.0
    fuel_consumed = 0.0
    initial_drag = None

    while elapsed_time < FLIGHT_TIME:
        step = min(time_step, FLIGHT_TIME - elapsed_time)
        aero = calculate_aerodynamics(current_mass, wingspan)

        if initial_drag is None:
            initial_drag = aero["drag"]

        # In steady, level flight, required thrust is approximated by drag.
        fuel_flow = TSFC * aero["drag"]
        fuel_burn = fuel_flow * step

        fuel_consumed += fuel_burn
        current_mass -= fuel_burn
        elapsed_time += step

        if current_mass <= 0:
            raise RuntimeError(
                f"{wing_name} consumed more fuel than its modelled mass."
            )

    final_aero = calculate_aerodynamics(current_mass, wingspan)
    flight_hours = FLIGHT_TIME / 3600.0

    return {
        "initial_mass": initial_mass,
        "final_mass": current_mass,
        "fuel_consumed": fuel_consumed,
        "average_fuel_per_hour": fuel_consumed / flight_hours,
        "initial_drag": initial_drag,
        "final_drag": final_aero["drag"],
        "aspect_ratio": final_aero["aspect_ratio"],
        "final_lift_coefficient": final_aero["lift_coefficient"],
    }


def find_break_even_mass(target_fuel, wingspan, low=0.0, high=3000.0):
    """Find Wing C's added mass where its fuel use matches a target design."""
    def fuel_for_added_mass(additional_mass):
        design = {
            "wingspan": wingspan,
            "additional_mass": additional_mass,
        }
        return simulate_flight("Wing C trial", design)["fuel_consumed"]

    low_fuel = fuel_for_added_mass(low)
    high_fuel = fuel_for_added_mass(high)

    if (low_fuel - target_fuel) * (high_fuel - target_fuel) > 0:
        raise ValueError(
            "Break-even point is not within the selected mass search range."
        )

    tolerance = 0.1
    iterations = 0

    while high - low > tolerance:
        midpoint = (low + high) / 2
        midpoint_fuel = fuel_for_added_mass(midpoint)

        if midpoint_fuel < target_fuel:
            low = midpoint
        else:
            high = midpoint

        iterations += 1

    return (low + high) / 2, iterations


def print_results(results):
    """Print the engineering comparison and fuel-efficiency ranking."""
    print("\n" + "=" * 58)
    print("             AIRCRAFT ENGINEERING REPORT")
    print("=" * 58)

    print("\n1. WING CONFIGURATION RESULTS")
    for name, result in results.items():
        print(f"\n{name}")
        print(f"  Initial aircraft mass: {result['initial_mass']:.2f} kg")
        print(f"  Final aircraft mass:   {result['final_mass']:.2f} kg")
        print(f"  Aspect ratio:          {result['aspect_ratio']:.2f}")
        print(f"  Initial drag:          {result['initial_drag']:.2f} N")
        print(f"  Final drag:            {result['final_drag']:.2f} N")
        print(f"  Fuel over 10 hours:    {result['fuel_consumed']:.2f} kg")
        print(
            "  Average fuel per hour: "
            f"{result['average_fuel_per_hour']:.2f} kg/h"
        )

    ranking = sorted(
        results.items(),
        key=lambda item: item[1]["fuel_consumed"],
    )

    best_name, best_result = ranking[0]
    baseline_fuel = results["Wing A"]["fuel_consumed"]

    print("\n2. FUEL-EFFICIENCY RANKING")
    for position, (name, result) in enumerate(ranking, start=1):
        fuel_saved = baseline_fuel - result["fuel_consumed"]
        percentage = fuel_saved / baseline_fuel * 100
        print(
            f"  {position}. {name}: "
            f"{result['fuel_consumed']:.2f} kg "
            f"({fuel_saved:+.2f} kg vs Wing A, {percentage:+.2f}%)"
        )

    print("\n3. ENGINEERING CONCLUSION")
    print(
        f"  {best_name} has the lowest estimated fuel consumption "
        f"({best_result['fuel_consumed']:.2f} kg)."
    )
    print(
        "  This conclusion applies only to the assumptions and "
        "simplifications used in this model."
    )
    print("=" * 58)


def create_mass_sensitivity_graph(results):
    """Plot Wing C fuel use against its additional structural mass."""
    wing_b_fuel = results["Wing B"]["fuel_consumed"]
    additional_masses = list(range(0, 3001, 25))
    fuel_values = []

    for additional_mass in additional_masses:
        trial_design = {
            "wingspan": WING_DESIGNS["Wing C"]["wingspan"],
            "additional_mass": float(additional_mass),
        }
        trial_result = simulate_flight("Wing C trial", trial_design)
        fuel_values.append(trial_result["fuel_consumed"])

    break_even_mass, iterations = find_break_even_mass(
        target_fuel=wing_b_fuel,
        wingspan=WING_DESIGNS["Wing C"]["wingspan"],
    )

    plt.figure(figsize=(10, 6))
    plt.plot(
        additional_masses,
        fuel_values,
        label="Wing C",
        linewidth=2,
    )
    plt.axhline(
        y=wing_b_fuel,
        linestyle="--",
        label="Wing B fuel consumption",
    )
    plt.axvline(
        x=break_even_mass,
        linestyle=":",
        label="Break-even additional mass",
    )

    plt.xlabel("Wing C Additional Structural Mass (kg)")
    plt.ylabel("Fuel Consumption over 10 Hours (kg)")
    plt.title("Wing C Fuel Consumption vs. Additional Structural Mass")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    graph_path = Path(__file__).resolve().parent / "fuel_consumption_graph.png"
    plt.savefig(graph_path, dpi=300, bbox_inches="tight")
    print(f"\nGraph saved to: {graph_path}")

    print("\n4. BREAK-EVEN ANALYSIS")
    print(
        "  Wing C break-even additional mass vs Wing B: "
        f"{break_even_mass:.1f} kg"
    )
    print(f"  Binary-search iterations: {iterations}")

    plt.show()


def main():
    """Run all wing simulations, report results, and generate the graph."""
    print("\nRunning aircraft fuel efficiency simulations...")

    results = {}
    for name, design in WING_DESIGNS.items():
        results[name] = simulate_flight(name, design)

    print_results(results)
    create_mass_sensitivity_graph(results)


if __name__ == "__main__":
    main()
