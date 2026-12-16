class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #key:array of freq, val:the strs

        for s in strs:
            count = [0]*26
            
            for c in s:
                count[ord(c)-ord("a")] +=1

            res[tuple(count)].append(s)

        return list(res.values())

