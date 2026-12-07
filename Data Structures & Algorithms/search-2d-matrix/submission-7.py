class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        length = len(matrix)
        for r in range(length):
            if matrix[r][0] == target:
                return True
            elif r < length - 1 and matrix[r+1][0] > target:
                for e in matrix[r]:
                    if e == target:
                        return True
                return False
            else:
                for e in matrix[r]:
                    if e == target:
                        return True
        return False