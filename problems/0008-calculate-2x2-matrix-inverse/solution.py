def inverse_2x2(matrix: list[list[float]]) -> list[list[float]]:
    [[a, b], [c, d]] = matrix
    det = a*d-b*c
    if not det:
        return None
    inverse = [[d, -b], [-c, a]]
	return [[1/det*i for i in row] for row in inverse]