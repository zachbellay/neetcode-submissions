class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = ""
        for word in strs:
            enc += f"{word}|"
        return enc

    def decode(self, s: str) -> List[str]:
        dec = []

        word = ''
        for char in s:
            if char != '|':
                word += char
            else:
                dec.append(word)
                word=''
        
        return dec