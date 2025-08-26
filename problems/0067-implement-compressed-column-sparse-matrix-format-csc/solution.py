def compressed_col_sparse_matrix(dense_matrix):
	"""
	Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

	:param dense_matrix: List of lists representing the dense matrix
	:return: Tuple of (values, row indices, column pointer)
	"""
	n, m = len(dense_matrix), len(dense_matrix[0])
    values, row_idx, col_ptr = [], [], [0]
    col_ptr_counter = 0
    for j in range(m):
        for i in range(n):
            if dense_matrix[i][j] != 0:
                values.append(dense_matrix[i][j])
                row_idx.append(i)
                col_ptr_counter += 1
        col_ptr.append(col_ptr_counter)
    return values, row_idx, col_ptr
                