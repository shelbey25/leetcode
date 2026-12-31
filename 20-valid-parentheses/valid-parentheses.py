class Solution:
    def isValid(self, s: str) -> bool:
        list_s = []
        for l in s:
            if l == "(":
                list_s.append(l)
            elif l == ")":
                if list_s and list_s[-1] == "(":
                    list_s = list_s[:-1]
                else:
                    return False
            elif l == "[":
                list_s.append(l)
            elif l == "]":
                if list_s and list_s[-1] == "[":
                    list_s = list_s[:-1]
                else:
                    return False
            elif l == "{":
                list_s.append(l)
            elif l == "}":
                if list_s and list_s[-1] == "{":
                    list_s = list_s[:-1]
                else:
                    return False
        if len(list_s) > 0:
            return False
        return True