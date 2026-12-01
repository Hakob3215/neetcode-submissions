class Solution:

    def encode(self, strs: List[str]) -> str:
        n = len(strs)
        return str(n) + "=len" + ("+@+" * n * 10).join(strs)
    def decode(self, s: str) -> List[str]:
        pos = s.find("=len")
        num = int(s[:pos])
        if num == 0:
            return []
        string = s[pos+4:]
        return string.split("+@+" * num * 10)