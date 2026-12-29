class Solution:
    def __init__(self):
        self.overflow = []

    def read(self, buf: List[str], n: int) -> int:
        buf4 = [''] * 4
        lettersRead = 0

        while self.overflow and lettersRead < n:
            buf[lettersRead] = self.overflow.pop(0)
            lettersRead += 1

        while lettersRead < n:
            spare = read4(buf4)
            if not spare:
                break
            keep = min(spare, n - lettersRead)
            self.overflow.extend(buf4[keep:spare])
            for i in range(keep):
                buf[lettersRead + i] = buf4[i]
            lettersRead += keep

        return lettersRead