import numpy as np 

def pairwise_dist(A, B):
    A_sq = np.sum(A**2, axis=1, keepdims=True)
    B_sq = np.sum(B**2, axis=1)
    cross = A @ B.T

    dist_sq = A_sq + B_sq - 2 * cross
    return np.sqrt(dist_sq)


A = np.random.rand(3, 4)
B = np.random.rand(5, 4)

D = pairwise_dist(A, B)
print(D.shape)  # should be (3,5)