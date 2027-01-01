class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        prev = None

        for i in range(len(nums)-2):
            if nums[i] == prev:
                continue
            l = i+1
            r = len(nums)-1
            prev_r = None
            prev_l = None
            while r > l:
                if nums[i]+nums[l]+nums[r] == 0:
                    if prev_r != nums[r] or prev_l != nums[l]:
                        result.append([nums[i],nums[l],nums[r]])
                    prev_r = nums[r]
                    prev_l = nums[l]
                    l+=1
                elif nums[i]+nums[l]+nums[r] > 0:
                    r-=1
                else:
                    l+=1
            prev = nums[i]
        return result