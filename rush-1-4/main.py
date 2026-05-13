from rush import rush

test_cases = [
    (5, 3),
    (5, 1),
    (1, 1),
    (1, 5),
    (4, 4),
    (1, 3),
    (3, 1),
    (2, 2),
    (7, 5),
    (10, 1),
    (1, 10),
    (0, 5),
    (5, 0),
    (-1, 3),
]

for x, y in test_cases:
    print(f"rush({x}, {y})")
    rush(x, y)
    print()
