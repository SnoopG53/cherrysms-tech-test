import sys

def rush(x, y):
    """
    Display a square pattern based on x (width) and y (height)

    Args:
        x (int): Width of the square
        y (int): Height of the square
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        print("B" * x)
        return

    if x == 1:
        for _ in range(y):
            print("B")
        return

    # Top row: A + B's + C
    top_bottom = "A" + "B" * (x - 2) + "C"
    print(top_bottom)
    # Middle rows: B + spaces + B
    for _ in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    # Bottom row: same as top
    print(top_bottom)