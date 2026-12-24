class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        f={}
        
        for c in magazine:
            f[c]=f.get(c,0)+1
        for ch in ransomNote:
            if f.get(ch,0)==0:
                return False
            f[ch]=f[ch]-1
        return True