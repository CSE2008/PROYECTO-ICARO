
# ============================================================
# SECTION 6: IMPACT PREDICTION
# Numerical root finding using the bisection method
# ============================================================

from formulas import (
    my_altura,
    my_bisection,
    my_add,
    my_subtract,
    my_multiply,
    my_divide,
    my_abs
)


# ------------------------------------------------------------
# 1. IMPACT TIME CALCULATION
# ------------------------------------------------------------

def calculate_impact(
    a=15.0,
    b=16.0,
    tolerance=1e-8,
    max_iter=100
):

    # Calculate the height at both interval endpoints
    height_a = my_altura(a)
    height_b = my_altura(b)

    # Find the impact time using the bisection method
    impact_time, iterations, residual = my_bisection(
        a,
        b,
        tolerance,
        max_iter
    )

    # Calculate the final height
    final_height = my_altura(impact_time)

    # Store all numerical results
    results = {
        "initial_interval": (a, b),
        "initial_height_a": height_a,
        "initial_height_b": height_b,
        "impact_time": impact_time,
        "iterations": iterations,
        "residual": residual,
        "final_height": final_height,
        "tolerance": tolerance
    }

    return results


# ------------------------------------------------------------
# 2. TRAJECTORY DATA GENERATION
# Generate points for the impact prediction graph
# ------------------------------------------------------------

def generate_trajectory_data(
    start=5.0,
    end=20.0,
    points=200
):

    if points < 2:
        raise ValueError("At least two points are required")

    if end <= start:
        raise ValueError("The final time must exceed the initial time")

    # Calculate the time interval between consecutive points
    step = my_divide(
        my_subtract(end, start),
        points - 1
    )

    times = []
    heights = []

    # Generate time and height values
    for i in range(points):

        current_time = my_add(
            start,
            my_multiply(i, step)
        )

        current_height = my_altura(current_time)

        times.append(current_time)
        heights.append(current_height)

    return times, heights


# ------------------------------------------------------------
# 3. NUMERICAL RESULTS DISPLAY
# ------------------------------------------------------------

def display_impact_results(results):

    print("\n========================================")
    print("       SECTION 6: IMPACT PREDICTION")
    print("========================================")

    print(
        "\nInitial interval:",
        results["initial_interval"],
        "seconds"
    )

    print(
        "Height at the first endpoint:",
        results["initial_height_a"],
        "m"
    )

    print(
        "Height at the second endpoint:",
        results["initial_height_b"],
        "m"
    )

    print(
        "\nPredicted impact time:",
        results["impact_time"],
        "seconds"
    )

    print(
        "Number of iterations:",
        results["iterations"]
    )

    print(
        "Final calculated height:",
        results["final_height"],
        "m"
    )

    print(
        "Residual error:",
        my_abs(results["residual"]),
        "m"
    )

    print("\nPHYSICAL INTERPRETATION:")
    print(
        "The probe is predicted to reach the ground "
        "approximately after",
        round(results["impact_time"], 6),
        "seconds from launch."
    )

    print(
        "The final calculated height is approximately zero, "
        "confirming the predicted impact."
    )

    print("========================================\n")


# ------------------------------------------------------------
# 4. COMPLETE SECTION 6 EXECUTION
# ------------------------------------------------------------

def run_section_6():

    # Calculate the impact prediction
    results = calculate_impact()

    # Display numerical results
    display_impact_results(results)

    # Generate trajectory data for the dashboard
    times, heights = generate_trajectory_data()

    return results, times, heights


# ------------------------------------------------------------
# 5. DIRECT EXECUTION
# ------------------------------------------------------------

if __name__ == "__main__":

    results, times, heights = run_section_6()

