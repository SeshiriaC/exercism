def score(x, y):
    """Calculate the points scored in a single toss of a Darts game.
    :param x: float - x coordinate of the dart landing point.
    :param y: float - y coordinate of the dart landing point.
    :return: float - earned score"""

    radius = (x**2 + y**2)**0.5

    if radius > 10:
        return 0

    elif 5 < radius <= 10:
        return 1

    elif 1 < radius <= 5:
        return 5

    elif 0 <= radius <= 1:
        return 10