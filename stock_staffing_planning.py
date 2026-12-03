"""Apply stock and staffing constraints to one demand forecast."""
from __future__ import annotations
import math

def plan(forecast_units: float, stock: float, staff: int, units_per_person: float) -> dict:
    if forecast_units < 0 or stock < 0 or staff < 0:
        raise ValueError("counts cannot be negative")
    if units_per_person <= 0:
        raise ValueError("units_per_person must be positive")
    people_needed = math.ceil(forecast_units / units_per_person) if forecast_units else 0
    return {
        "order_units": max(0, forecast_units - stock),
        "people_needed": people_needed,
        "extra_staff": max(0, people_needed - staff),
    }

def main() -> None:
    print(plan(20, 12, 2, 8))

if __name__ == "__main__":
    main()
