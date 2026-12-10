"""Function calculating the points scored in a single toss of a Darts game."""

def score(x_coordinate: float, y_coordinate: float) -> float | None:
    """Calculate the points scored in a single toss of a Darts game.
    :param x_coordinate: float - x coordinate of the dart landing point.
    :param y_coordinate: float - y coordinate of the dart landing point.
    :return: float - earned score"""

    radius = (x_coordinate**2 + y_coordinate**2)**0.5

    if radius > 10:
        return 0

    if 5 < radius <= 10:
        return 1

    if 1 < radius <= 5:
        return 5

    if 0 <= radius <= 1:
        return 10
    
    return None