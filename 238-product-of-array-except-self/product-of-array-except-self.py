class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        up = [nums[0] for i in range(len(nums))]
        down = [nums[len(nums)-1] for i in range(len(nums))]
        
        for i in range(1,len(nums)-1):
            up[i] = up[i-1]*nums[i]
            down[len(nums)-1-i] = down[len(nums)-i]*nums[len(nums)-1-i]

        products = []
        for i in range(len(nums)):
            below = 1 if i-1 < 0 else up[i-1]
            above = 1 if i+1 == len(nums) else down[i+1]
            products.append(below * above)

        return products