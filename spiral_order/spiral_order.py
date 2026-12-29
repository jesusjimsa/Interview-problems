"""
    We are given a matrix M of the order m x n, and we have to print its elements as we traverse it in spiral form.

    >>> matrix = [
    ...     [13, 14, 17, 27],
    ...     [81, 52, 31, 10],
    ...     [12, 55, 23, 78]
    ... ]
    >>> spiral_order(matrix)
    [13, 14, 17, 27, 10, 78, 23, 55, 12, 81, 52, 31]
    >>> matrix[-1]
    [12, 55, 23, 78]
"""

three_by_three = [
   [1, 2, 3],
   [4, 5, 6],
   [7, 8, 9],
]

five_by_two = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
]

one_by_five = [
    [1],
    [2],
    [3],
    [4],
    [5],
]


def spiral_order(matrix):
    """Read a rectangular matrix in a clockwise spiral from the top left without changing it.

    >>> spiral_order([])
    []
    >>> spiral_order([[]])
    []
    >>> spiral_order([[1, 2, 3]])
    [1, 2, 3]
    >>> spiral_order([[1], [2], [3]])
    [1, 2, 3]
    >>> spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
    [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
    >>> spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
    [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
    """
    if not matrix or not matrix[0]:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    # Move each boundary inward after visiting its edge.
    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        # A final single row or column is already complete.
        if top > bottom or left > right:
            break

        for col in range(right, left - 1, -1):
            result.append(matrix[bottom][col])
        bottom -= 1

        for row in range(bottom, top - 1, -1):
            result.append(matrix[row][left])
        left += 1

    return result


if __name__ == "__main__":
    print(spiral_order(three_by_three))
    # [1, 2, 3, 6, 9, 8, 7, 4, 5]

    print(spiral_order(five_by_two))
    # [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]

    print(spiral_order(one_by_five))
    # [1, 2, 3, 4, 5]
