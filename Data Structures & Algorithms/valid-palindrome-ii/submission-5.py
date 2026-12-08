class Solution:
    def validPalindrome(self, s: str) -> bool:
        l,r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]: 
                return self.validPalindromeII(s, l, r - 1) | self.validPalindromeII(s, l+1, r)
            l += 1
            r -= 1
        return True
    
    def validPalindromeII(self, s: str, l: int, r: int) -> bool:
        while l < r:
            print(s, l, r)
            if s[l] != s[r]:
                return False

            l += 1
            r -= 1
        return True