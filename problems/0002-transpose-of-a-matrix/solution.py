def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    n_r, n_c = len(a), len(a[0])
    b = [[a[r][c] for r in range(n_r)] for c in range(n_c)]
	return b