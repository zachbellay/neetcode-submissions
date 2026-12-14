class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # def _stringToDict(s: str)->Dict[str, int]:
        #     lut = {}
        #     for c in s:
        #         if c in lut:
        #             lut[c] += 1
        #         else:
        #             lut[c] =1
        #     return lut
        
        # output = {}
        # for s in strs:
        #     d = _stringToDict(s)

        from collections import defaultdict

        def strToKey(str):
            count = [0] * 26

            for c in s:
                index = ord(c) - ord('a')
                count[index] += 1
            
            return tuple(count)

        groups = defaultdict(list)

        for s in strs:
            key = strToKey(s)
            groups[key].append(s)
        
        return [i for i in groups.values()]


