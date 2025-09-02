import numpy as np

def rref(matrix):
    m, n = matrix.shape
    matrix = matrix.astype(np.float32)
    for r in range(min(m, n)):
        for c in range(r, n):
            if not matrix[r, c]:
                non_zero_row = matrix[r:, c].nonzero()[0]
                if non_zero_row.size==0:
                    continue
                else:
                    matrix[[r, r+non_zero_row[0]]] = matrix[[r+non_zero_row[0], r]]
                    break
            else:
                break
        if not matrix[r][c]:
            break
        matrix[r] /= matrix[r, c]
        sub_mat = matrix[:, c:c+1] * matrix[r:r+1, :]
        sub_mat[r] = 0
        matrix -= sub_mat
    return matrix