class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        N = len(matrix)

        # Find transpose
        for i in range(N):
            for j in range(i, N):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Flip horizontally - For clockwise rotation
        for i in range(N):
            matrix[i].reverse()