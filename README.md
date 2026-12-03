# Stock and Staffing Planning

A planner that combines one demand number with the stock and the staff you already have.

Turn a demand forecast into units to order and people to add, using the capacity you set.

## Features

- Units to order are the forecast minus stock, or zero.
- People needed is the forecast divided by units per person, rounded up.
- Extra staff is people needed minus current staff.
- A zero capacity is rejected.

## Quick start

```bash
python stock_staffing_planning.py
python test_stock_staffing_planning.py
```

## Example

```python
from stock_staffing_planning import plan
print(plan(20, stock=12, staff=2, units_per_person=8))
```

## How it fits together

The forecast is an input from the forecasting tool or from your own number. This step only applies the constraints. It does not create a purchase order.

## Limits

One number cannot see seasonality or skills. Use it to flag a shortage, then confirm with the person who schedules the team.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
