Think of a matrix as a rule that moves every point of the plane. Its determinant is the number that tells you how much that rule stretches or shrinks areas.

A two-by-two matrix is a table of four numbers, with a and b in the top row and c and d in the bottom. It sends the point (x, y) to (ax + by, cx + dy). It can stretch, squash, slant or flip the plane, but straight lines stay straight.

Take a = 2, d = 3 and b = c = 0. The matrix sends (x, y) to (2x, 3y), which makes the plane twice as wide and three times as tall. The square of side 1 with a corner at (0, 0) becomes a rectangle 2 wide and 3 tall, with area 6. The formula for the determinant is ad − bc, and here it gives 2 × 3 − 0 × 0 = 6.

In general the matrix sends (1, 0) to (a, c) and (0, 1) to (b, d). So the same square becomes a parallelogram with those two points as corners next to (0, 0), and the area of that parallelogram works out to ad − bc. A grid of squares becomes a grid of identical parallelograms, so every shape's area is multiplied by this same factor.

Zero is the case to watch. Take a = 1, b = 2, c = 2 and d = 4: the determinant is 1 × 4 − 2 × 2 = 0. Both sides of the parallelogram lie along one line, so the whole plane is flattened onto that line. Nothing can undo the flattening, because many points have landed on the same spot.

A negative determinant means the plane has been flipped over, as in a mirror. If you ignore the minus sign, the number is still the area factor.

Larger matrices have longer formulas but the same meaning: in three dimensions, the determinant is the factor by which volumes change.