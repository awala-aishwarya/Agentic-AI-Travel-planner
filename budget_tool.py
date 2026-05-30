def estimate_budget(
    flight_cost,
    hotel_cost_per_night,
    nights,
    food_cost_per_day=1000,
    local_travel_per_day=500
):

    hotel_total = hotel_cost_per_night * nights

    food_total = food_cost_per_day * nights

    local_travel_total = local_travel_per_day * nights

    total_budget = (
        flight_cost
        + hotel_total
        + food_total
        + local_travel_total
    )

    return {
        "flight_cost": flight_cost,
        "hotel_cost": hotel_total,
        "food_cost": food_total,
        "local_travel_cost": local_travel_total,
        "total_budget": total_budget
    }


if __name__ == "__main__":

    budget = estimate_budget(
        flight_cost=7299,
        hotel_cost_per_night=1232,
        nights=3
    )

    print("\nBudget Breakdown\n")

    for key, value in budget.items():
        print(f"{key}: ₹{value}")