class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        n = len(matrix)
        m = len(matrix[0])
        top , left = 0,0
        bottom , right = n-1,m-1
        result = []
        while top <= bottom and left <= right:
            for i in range(left,right+1):
                result.append(matrix[top][i])
            top += 1

            for i in range(top,bottom+1):
                result.append(matrix[i][right])
            right -= 1
            if top <= bottom:
                for i in range(right,left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            if left <= right:
                for i in range(bottom,top-1,-1):
                    result.append(matrix[i][left])
                left += 1
        return result
        