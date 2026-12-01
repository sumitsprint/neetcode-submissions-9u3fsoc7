class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        # self.prefix = [[0 * (len(matrix[0]) + 1)] *  (len(matrix) + 1)]
        rows = len(matrix)
        cols = len(matrix[0])
        self.prefix = [[0 for _ in range(cols+1)] for _ in range(rows+1)]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                top = self.prefix[i][j+1]
                left = self.prefix[i+1][j]
                core = self.prefix[i][j]

                full = top + left - core

                self.prefix[i+1][j+1] += (full + matrix[i][j])

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1 = row1 +1
        col1 = col1+1
        row2 = row2 +1 
        col2 = col2 + 1

        total =  self.prefix[row2][col2] 

        top = self.prefix[row1-1][col2]
        left = self.prefix[row2][col1-1]
        c = self.prefix[row1-1][col1-1]

        return total - top - left + c        

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)