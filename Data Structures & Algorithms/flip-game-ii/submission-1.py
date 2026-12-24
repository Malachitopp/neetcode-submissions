class Solution:
    def canWin(self, currentState: str) -> bool:
        max_run = 0
        run = 0
        for c in currentState:
            if c == "+":
                run += 1
                if run > max_run:
                    max_run = run
            else:
                run = 0

        if max_run < 2:
            return False

        grundy = [0] * (max_run + 1)
        for length in range(2, max_run + 1):
            seen = {grundy[left] ^ grundy[length - 2 - left] for left in range(length // 2)}
            mex = 0
            while mex in seen:
                mex += 1
            grundy[length] = mex

        xor_sum = 0
        run = 0
        for c in currentState:
            if c == "+":
                run += 1
            else:
                xor_sum ^= grundy[run]
                run = 0
        xor_sum ^= grundy[run]

        return xor_sum != 0