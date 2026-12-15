def get(m : list[list[float]], pos : int) -> list[float]:
    res : list[float] = []
    for i in range(len(m)):
        res.append(m[i][pos])
    return res

def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    res : list[list[float]] = []
    for i in range(len(a[0])):
        res.append(get(a,i))
    return res