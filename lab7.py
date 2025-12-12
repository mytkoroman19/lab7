import math

def bubble_sort_columns(matrix):
    lines = len(matrix)
    columns = len(matrix[0])

    for j in range(columns):
        for _ in range(lines-1):
            for i in range(lines-1):
                if matrix[i][j]> matrix[i+1][j]:
                    matrix[i][j], matrix[i+1][j] = matrix[i+1][j], matrix[i][j]

def geometric_mean(row):
    product = 1
    for x in row:
        product *= abs(x)

    return product ** (1 / len(row))

def arithmetic_mean(values):
    return sum(values) / len(values)



if __name__ == "__main__":

    Matrix = [
        [66, 21, -3, -1, 90],
        [1, 74, -2, 80, -1],
        [10, 30, 20, -50, 91],
        [2, 4, 5, 81, 0],
        [33, 69, -5, 51, 24]
    ]

    bubble_sort_columns(Matrix)

    fi_values = [geometric_mean(row) 
                for row in Matrix]

    F_value = arithmetic_mean(fi_values)

    print("Sorted matrix:")
    for row in Matrix:
        print(row)

    print("\nfi(aij) для кожного рядка:")
    for i, val in enumerate(fi_values):
        print(f"fi[{i+1}] = {val:.4f}")

    print(f"\nF(fi(aij)) = {F_value:.4f}")



