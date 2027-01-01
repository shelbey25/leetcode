class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}

        start = 0
        end = 0
        length = 0
        for i, l in enumerate(s):
            if l in seen and seen[l] >= start:
                length = max(length, end-start)
                start = seen[l]+1
                seen[l] = i
                end += 1
            else:
                seen[l] = i
                end += 1
        return max(length, end-start)
