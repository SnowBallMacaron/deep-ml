def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    m_a, n_a = len(a), len(a[0])
    m_b, n_b = len(b), len(b[0])
    if n_a != n_b:
        return -1
    c = [[sum([a[m][i] * b[i][n] for i in range(n_a)]) for n in range(n_b)] for m in range(m_a)]
	return c