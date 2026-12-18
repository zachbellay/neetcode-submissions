from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        def _counter(s: str)->Dict[str, int]:
            lut = defaultdict(int)

            for c in s:
                lut[c] += 1
            return lut

        s_count = _counter(s)
        t_count = _counter(t)

        return s_count == t_count