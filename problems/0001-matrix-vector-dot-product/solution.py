def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if not a or not a[0] or len(a[0]) != len(b):
        return -1

    result = []
    for row in a:
        if len(row) != len(b):
            return -1

        dot_product = sum(x *y for x, y in zip(row, b))
        result.append(dot_product)

    return result
    pass