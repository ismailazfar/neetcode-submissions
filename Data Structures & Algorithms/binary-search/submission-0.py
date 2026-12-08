class Solution:
    def search(self, nums: List[int], target: int) -> int:
        x=0
        for i in nums:
            x = x+1
            if i == target:
                return x-1
        return -1

        