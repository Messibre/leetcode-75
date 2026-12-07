class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        soln=""
        i=0
        while(len(word1) > i and len(word2) > i):
            soln += word1[i]
            soln += word2[i]
            i+=1
        soln += word1[i:]
        soln += word2[i:]
        return soln
    
        
