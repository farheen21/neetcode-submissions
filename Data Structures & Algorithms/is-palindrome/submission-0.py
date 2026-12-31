
# convert string into lower case 
# and char array without space 
# then check from begening and from last


class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_string = ""

        for c in s:
            if c.isalnum():
                new_string += c.lower()

    
        return new_string == new_string[::-1]