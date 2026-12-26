import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    # iteratively update a return vector x for n rounds
    # start off with x = [0,0,0]
    x = [0 for _ in range(len(b))]
    for _ in range(n):
        x_new = x.copy()
        for i in range(len(x)):
            # compute inner sum (a_ij * x[j] for j != i). len(x) works
            # as an equivalent upper bound
            inner_sum = 0
            for j in range(len(x)):
                if j == i:
                    continue
                # referring to the previous x, which we dont overwrite 
                # until the end, hence the need for x_new
                inner_sum += A[i,j] * x[j]
            x_new[i] = (b[i] - inner_sum) / A[i,i]
        x = x_new
    x = [round(i,4) for i in x]
    return x