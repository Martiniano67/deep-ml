import numpy as np

def matrixmul_aux(a : list[list[int|float]],
                  b : list[list[int|float]],
                  pos : int) -> list[int|float]:
                  
    res : list[int|float] = []
    for i in range(len(b)):
        e : float = 0
        for j in range(len(b)):
            e += a[pos][j] * b[i][j]
        res.append(e)
    return res

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    res : list[list[int|float]] = []
    b_transpose = np.array(b).T
    if np.array(a).shape[1] != np.array(b).shape[0]:
        return -1
    else:
        for i in range(len(a)):
            res.append(matrixmul_aux(a,b_transpose,i))
    return res