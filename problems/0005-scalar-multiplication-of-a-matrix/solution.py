def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    hasil = []
    for baris in matrix:
        baris_baru = []
        for i in baris:
            baris_baru.append(i * scalar)
        hasil.append(baris_baru)
    return hasil
    # Your code here
    pass