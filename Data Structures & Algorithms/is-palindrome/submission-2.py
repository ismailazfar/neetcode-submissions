class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = s.replace("?", "")
        s = s.replace(",", "")
        s = s.replace("'", "")
        s = s.replace(".", "")
        s = s.replace("!", "")
        s = s.replace(":", "")
        s = s.replace(";", "")
        s = s.replace("@", "")
        s = s.replace("(", "")
        s = s.replace(")", "")
        s = s.lower()
        s_reverse = s[::-1]
        if s == s_reverse:
            return True
        return False
                
        




            

        