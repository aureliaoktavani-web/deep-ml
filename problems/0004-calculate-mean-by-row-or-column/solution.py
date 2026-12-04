def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    baris = len(matrix)
    kolom = len(matrix[0])
    
    if mode == 'row':
        means = [sum(row) / kolom for row in matrix]
    elif mode == 'column':
        means = [
            sum(matrix[i][j] for i in range(baris)) / baris for j in range(kolom)
        ]
    return means