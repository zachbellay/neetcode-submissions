class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:

            lc = s[l].lower()
            rc = s[r].lower()

            if not lc.isalnum():
                l += 1
                continue
            
            if not rc.isalnum():
                r -= 1
                continue

            if lc != rc:
                return False
            
            l += 1
            r -= 1

        return True