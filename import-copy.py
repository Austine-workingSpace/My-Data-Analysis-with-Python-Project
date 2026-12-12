import copy
import random


class Hat:
    def __init__(self, **balls):
        self.contents = []
        for color, count in balls.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        if num_balls >= len(self.contents):
            drawn = self.contents.copy()
            self.contents.clear()
            return drawn

        drawn = random.sample(self.contents, k=num_balls)
        for ball in drawn:
            self.contents.remove(ball)
        return drawn


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    successes = 0

    for _ in range(num_experiments):
        trial_hat = copy.deepcopy(hat)
        drawn_balls = trial_hat.draw(num_balls_drawn)

        # Count occurrences of each color in this draw
        drawn_counts = {}
        for color in drawn_balls:
            drawn_counts[color] = drawn_counts.get(color, 0) + 1

        # Verify at least the expected count of every required color was drawn
        if all(
            drawn_counts.get(color, 0) >= required_count
            for color, required_count in expected_balls.items()
        ):
            successes += 1

    return successes / num_experiments