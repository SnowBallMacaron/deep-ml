import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
	"""
	Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

	:param dense_matrix: 2D list representing a dense matrix
	:return: A tuple containing (values array, column indices array, row pointer array)
	"""
	np_arr = np.array(dense_matrix)
	row_idx, col_idx = np_arr.nonzero()
	vals = np_arr[row_idx, col_idx]
	row_ptr = [0]
	for r in range(np_arr.shape[0]):
		row_ptr.append((row_idx == r).sum() + row_ptr[r])
	return vals.tolist(), col_idx.tolist(), row_ptr
