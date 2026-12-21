# shift\_time

Convert times of the week read on a 12\-hour clock to minutes and back, and move a time forward or back\.

```python
def week_minute(day: int, hour: int, minute: int, pm: bool) -> int
def week_time(total: int) -> tuple[int, int, int, bool]
def shift_time(day: int, hour: int, minute: int, pm: bool, delta: int) -> tuple[int, int, int, bool]
```

**Difficulty:** 3/5
**Allowed functions:** none

Solved in practice.

[Read the full exercise on Grademe](https://grademe.io/app/exercise/week-clock)
