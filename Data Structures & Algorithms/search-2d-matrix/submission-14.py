class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        col = len(matrix[0])
        l, r = 0, len(matrix) * col  - 1
        while l <= r:
            m = r - l // 2 + l
            val = matrix[m // col][m % col]
            if val < target:
                l = m + 1
            elif val > target:
                r = m - 1
            else:
                return True
        return False