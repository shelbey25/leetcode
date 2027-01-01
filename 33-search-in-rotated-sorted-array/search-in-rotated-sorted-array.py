class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def split_search(l,r):
            m1 = l+(r-l)//3
            m2 = l+(((r-l))//3)*2
            print(l,r,m1,m2)
            if r <= l:
                if nums[r] == target:
                    return r
                else:
                    return -1
            elif nums[l] == target:
                return l
            elif nums[r] == target:
                return r
            elif nums[m1] == target:
                return m1
            elif nums[m2] == target:
                return m2
            
            result_a = -1
            if nums[m1] >= nums[l]:
                if target >= nums[l] and target <= nums[m1]:
                    result_a = split_search(l+1,m1)
            else:
                result_a = split_search(l+1,m1)
            
            result_b = -1
            if nums[m2] >= nums[m1]:
                if target >= nums[m1] and target <= nums[m2]:
                    result_b = split_search(m1,m2-1)
            else:
                result_b = split_search(m1,m2-1)
            
            result_c = -1
            if nums[r] >= nums[m2]:
                if target >= nums[m2] and target <= nums[r]:
                    result_c = split_search(m2,r-1)
            else:
                result_c = split_search(m2,r-1)

            return result_a if result_a != -1 else result_b if result_b != -1 else result_c

        l = 0
        r = len(nums)-1

        return split_search(l,r)
