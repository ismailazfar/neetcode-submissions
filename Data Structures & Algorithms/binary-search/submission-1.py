class Solution:
    def search(self, nums: List[int], target: int) -> int:
        x = 0
        y = len(nums) - 1
        while x <= y:
            m = (x + y)//2
            if nums[m]<target:
                x = m +1
            elif nums[m]>target:
                y = m -1
            elif nums[m] == target:
                return m
        return -1


         


        