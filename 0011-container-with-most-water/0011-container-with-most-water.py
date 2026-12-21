class Solution:
    def maxArea(self, height: list[int]) -> int:
        right=len(height)-1
        left=0
        best=0
        while left<right:
            length=right-left
            
            if height[left]<height[right]:
                best=max(best,height[left]*length)
                left+=1
            else :
                best=max(best,height[right]*length)
                right-=1
        return best
