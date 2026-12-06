def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    baris = len(a)
    kolom = len(a[0]) 
    hasil = []
    for j in range(kolom):
        baris_baru = []
        for i in range(baris):
            baris_baru.append(a[i][j])
        hasil.append(baris_baru)
    return hasil
    