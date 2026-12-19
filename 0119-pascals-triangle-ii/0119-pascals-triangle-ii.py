class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
         ans=[]
         for i in range(rowIndex+1):
            x=[]
            for j in range(i+1):
                if j==0 or i==j:
                    x.append(1)
                else:
                    x.append(ans[i-1][j-1]+ans[i-1][j])
            ans.append(x)
         return ans[rowIndex]