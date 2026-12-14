class Solution:
    def validPalindrome(self, s: str) -> bool:
        left=0
        right=len(s)-1

        while left<right:
            if s[left]!=s[right]:
                left_modified_string= s[left+1:right+1]
                right_modified_string = s[left:right]

                return (
    left_modified_string == left_modified_string[::-1]
    or right_modified_string == right_modified_string[::-1]
)
            left+=1
            right-=1
        
        return True