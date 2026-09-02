class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s = s.split(" ")
        if len(pattern)!= len(s):
            return False
        hashmap = {}
        for i in range(len(pattern)):
            if pattern[i] not in hashmap:
                if s[i] in hashmap.values():
                    return False         
                hashmap[pattern[i]] = s[i]
            else:
                if hashmap[pattern[i]]!= s[i]:  #Not the same again
                    return False     
        return True
