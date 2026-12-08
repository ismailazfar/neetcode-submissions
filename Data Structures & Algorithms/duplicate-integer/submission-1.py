class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Test = set()
        seen = set()
        for i in nums:
            Test.add(i)
            if Test == seen:
                return True
            seen.add(i)
        return False
            
        