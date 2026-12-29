class Solution:
    def encode(self, strs: List[str]) -> str:
        code = []
        for s in strs:
            code.append(str(len(s)))
            code.append('$')
            code.append(s)
        return "".join(code)

    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '$':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            decode.append(s[i:j])
            i = j
        
        return decode