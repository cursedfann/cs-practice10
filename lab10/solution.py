
import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix, vector):
    arr = np.array(matrix)
    vec = np.array(vector)
    return (arr @ vec).tolist()


def matrix_multiply(left, right):
    a = np.array(left)
    b = np.array(right)
    return (a @ b).tolist()


def transpose_matrix(matrix):
    arr = np.array(matrix)
    return arr.T.tolist()


def solve_system(matrix, vector):
    arr = np.array(matrix, dtype=float)
    vec = np.array(vector, dtype=float)
    result = np.linalg.solve(arr, vec)
    return np.round(result, 6).tolist()


def tensor_channel_mean(tensor):
    arr = np.array(tensor, dtype=float)
    return np.mean(arr, axis=-1).tolist()


def point_distance(first, second):
    a = np.array(first, dtype=float)
    b = np.array(second, dtype=float)
    return round(float(np.linalg.norm(a - b)), 6)
