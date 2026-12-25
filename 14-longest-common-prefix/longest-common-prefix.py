class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        new_string = ""
        for j in range(len(strs[0])):
            for i in range(len(strs)):
                if j >= len(strs[i]) or strs[0][j] != strs[i][j]:
                    return strs[0][0:j] if j-1 >= 0 else ""

        return strs[0]
