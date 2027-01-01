class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        zero_list_saved = [0 for i in range(26)]
        seen = {}
        results = []
        for string in strs:
            zero_list = zero_list_saved.copy()
            for letter in string:
                zero_list[ord(letter) - ord('a')] += 1
            
            if str(zero_list) in seen:
                seen[str(zero_list)].append(string)
            else:
                seen[str(zero_list)] = [string]
        for key in seen:
            results.append(seen[key])
        return results
        

        