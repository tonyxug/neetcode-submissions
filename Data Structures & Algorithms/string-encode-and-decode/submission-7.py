class Solution:

    def encode(self, strs: List[str]) -> str:
        prefix = [self.toHex(len(strs))]
        for s in strs:
            prefix.append(self.toHex(len(s)))
        print(f"tonyxug encode: {prefix}")
        return f"{''.join(prefix)}{''.join(strs)}"

    def decode(self, s: str) -> List[str]:
        n = self.fromHex(s[:2])
        lens = [self.fromHex(s[2 * i + 2: 2 * i + 4]) for i in range(n)]
        res = []
        idx = 2 * n + 2
        for len in lens:
            res.append(s[idx: idx + len])
            idx += len
        return res

    
    def toHex(self, n: int) -> str:
        def convert(n: int) -> str:
            return str(n) if n < 10 else chr(ord("a") + (n - 10))
        return f"{convert(n // 16)}{convert(n % 16)}"

    def fromHex(self, s: str) -> int:
        def convert(s: str) -> int:
            if s.isdigit():
                return int(s)
            else:
                return 10 + (ord(s) - ord("a"))

        res = 0
        for i, ch in enumerate(s):
            res = res * 16 + convert(ch)
        return res

