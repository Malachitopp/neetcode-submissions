class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0

        targetCounter: dict[str, int] = {}
        for ch in t:
            targetCounter[ch] = targetCounter.get(ch, 0) + 1

        while l < len(s) and s[l] not in targetCounter:
            l += 1

        r = l
        runningCounter: dict[str, int] = {}
        storage: list[tuple[int, int, int]] = []

        have, need = 0, len(targetCounter)

        while r < len(s):
            if s[r] in targetCounter:
                runningCounter[s[r]] = runningCounter.get(s[r], 0) + 1
                if runningCounter[s[r]] == targetCounter[s[r]]:   # NEW
                    have += 1

            while have == need:                                    # CHANGED
                storage.append((r - l + 1, l, r))
                runningCounter[s[l]] -= 1
                if runningCounter[s[l]] < targetCounter[s[l]]:     # NEW
                    have -= 1
                l += 1
                while l < len(s) and s[l] not in targetCounter:
                    l += 1

            r += 1

        # CHANGED: handle "no valid window" before indexing
        if not storage:
            return ""
        minDistance = min(storage)
        return s[minDistance[1]: minDistance[2] + 1]









