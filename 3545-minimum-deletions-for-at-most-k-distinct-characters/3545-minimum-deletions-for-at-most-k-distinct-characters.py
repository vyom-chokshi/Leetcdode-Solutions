class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dic={}
        
        for i in range(len(s)):
            if s[i] in dic:
                dic[s[i]]+=1
                continue
            else:
                dic[s[i]]=1
            
        if len(dic)<=k:
            return 0

        freq=sorted(dic.values())
        ans=0
        
        for i in range(len(dic)-k):
            ans+=freq[i]
        return ans

                

