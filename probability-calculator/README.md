# Probability Calculator

This project estimates probabilities by repeatedly drawing balls from a hat
and checking whether each random sample satisfies an expected composition.

## How It Works

`Hat` accepts named ball colors and counts. For example, `Hat(red=4, blue=2)`
contains four red balls and two blue balls. `draw(number)` returns a random
sample without replacement.

`experiment()` repeats the draw many times with a fresh copy of the hat and
returns the proportion of trials that contain at least the requested count of
every expected color.

## Run

Python 3 is the only requirement.

From this folder:

```bash
python3 main.py
```

The default example draws five balls from a hat containing red, green, and
black balls and estimates the probability of drawing at least two red balls
and one green ball.

## Example API

```python
from main import Hat, experiment

hat = Hat(red=5, blue=2)
probability = experiment(
    hat=hat,
    expected_balls={"red": 2, "blue": 1},
    num_balls_drawn=4,
    num_experiments=1000,
)
print(probability)
```
