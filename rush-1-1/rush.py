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
        # Single row: just corners connected horizontally
        print("o" + "-" * (x - 2) + "o" if x > 1 else "o")
        return
 
    if x == 1:
        # Single column: just corners connected vertically
        for i in range(y):
            print("o" if i == 0 or i == y - 1 else "|")
        return
 
    # Top row
    print("o" + "-" * (x - 2) + "o")
    # Middle rows
    for _ in range(y - 2):
        print("|" + " " * (x - 2) + "|")
    # Bottom row
    print("o" + "-" * (x - 2) + "o")