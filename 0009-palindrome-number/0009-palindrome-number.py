class Solution:
    def isPalindrome(self, x: int) -> bool:
        z=x
        rem=0
        while x>0:
            digit=x%10
            rem=rem*10+digit
            x=x//10
        return rem==z
        