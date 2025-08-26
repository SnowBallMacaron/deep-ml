import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
	#Write your code here and return a python list after reshaping by using numpy's tolist() method
	n, m = len(a), len(a[0])
	one_d_mat = []

	if n*m != new_shape[0] * new_shape[1]:
		return []

	for mat in a:
		one_d_mat += mat

	reshaped_matrix = [one_d_mat[i*new_shape[1]:(i+1)*new_shape[1]] for i in range(new_shape[0])]
	return reshaped_matrix