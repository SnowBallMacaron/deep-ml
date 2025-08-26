
def orthogonal_projection(v, L):
	"""
	Compute the orthogonal projection of vector v onto line L.

	:param v: The vector to be projected
	:param L: The line vector defining the direction of projection
	:return: List representing the projection of v onto L
	"""
	def dot(u, v):
        return sum([u_i * v_i for u_i, v_i in zip(u, v)])
    return [dot(v, L) / dot (L, L) * L_i for L_i in L]