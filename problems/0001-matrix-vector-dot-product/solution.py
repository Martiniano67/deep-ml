def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    res : list[int|float] = []
    if len(a[0]) != len(b):
        return -1
    else:
        for i in range(len(a)):
            e : float = 0
            for j in range(len(a[i])):
                e += a[i][j] * b[j]
            res.append(e)
    return res
                