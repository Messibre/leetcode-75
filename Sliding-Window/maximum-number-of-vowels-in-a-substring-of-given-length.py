def maxVowels(self, s: str, k: int) -> int:
        vowels={'a', 'e', 'i', 'o','u'}
       
        count=0
        current_sub_string=s[:k]
        for j in current_sub_string:
            if j in vowels:
                count+=1
        maxi=count
        for i in range(k , len(s)):
            if s[i] in vowels:
                count+=1
            if s[i-k] in vowels:
                count -=1
            if count > maxi:
                maxi=count
        return maxi
