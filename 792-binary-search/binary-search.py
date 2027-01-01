class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums)
        while high >= low and (low+high)//2 < len(nums) and (low+high)//2 >= 0:
            if nums[(low+high)//2] == target:
                return (low+high)//2
            elif nums[(low+high)//2] > target:
                high = (low+high)//2-1
            else:
                low = (low+high)//2+1
        return -1