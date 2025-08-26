def matrix_image(A):
	# Write your code here
    def reorder_matrix(A):
        new_row_order = []
        for c in range(A.shape[1]):
            non_zero_row = np.nonzero(A[:, c])[0]
            for row in non_zero_row:
                if not row in new_row_order:
                    new_row_order.append(row)
        new_row_order += list(set(range(A.shape[0])) - set(new_row_order))
        return A[new_row_order, :]

    A_copy = np.copy(A)
    n_r, n_c = A.shape
    for r in range(max(n_r, n_c)):
        A = reorder_matrix(A)
        if A[:, r].all() == 0:
            continue
        col = A[:, r:r+1].copy()
        col[r, :] = 0
        mat = col * (A[r, :]/A[r, np.nonzero(A[r, :])[0][0]])
        A = A - mat
    non_zero_row, non_zero_column = np.nonzero(A)
    _, indices = np.unique(non_zero_row, return_index=True)
    non_zero_column = non_zero_column[indices]
    return A_copy[:, non_zero_column]
