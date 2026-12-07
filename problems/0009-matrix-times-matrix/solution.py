def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    ROWA, COLA, ROWB, COLB = len(a), len(a[0]), len(b), len(b[0])
    if COLA != ROWB:
        return -1
    res = [[0 for _ in range(COLB)] for _ in range(ROWA)]
    for i in range(ROWA):
        for j in range(COLB):
            for k in range(ROWB):
                res[i][j] += a[i][k] * b[k][j]
    
    return res