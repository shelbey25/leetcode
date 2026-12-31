class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_dic = {}
        for i in range(len(nums)):
            if nums[i] in num_dic:
                num_dic[nums[i]].append(i)
            else: 
                num_dic[nums[i]] = [i]
        nums.sort()
        p2 = len(nums)-1
        for p1 in range(len(nums)):
            while p2 > p1:
                if nums[p2] + nums[p1] > target:
                    p2 -= 1
                elif nums[p2] + nums[p1] == target:
                    if nums[p2] == nums[p1]:
                        return [num_dic[nums[p1]][0],num_dic[nums[p2]][1]]
                    return [num_dic[nums[p1]][0],num_dic[nums[p2]][0]]
                else:
                    break