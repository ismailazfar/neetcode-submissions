class Solution:
    def isAnagram(self, s: str, t: str):
        tests = []
        testt = []
        for char in s:
            tests.append(char)
        for char in t:
            testt.append(char)
        tests.sort()
        testt.sort()      
        if tests == testt:
            return True
        return False



                