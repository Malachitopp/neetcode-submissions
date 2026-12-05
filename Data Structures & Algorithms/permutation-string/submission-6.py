class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        need = {}
        window = {}

        for i in range(len(s1)):
            need[s1[i]] = need.get(s1[i], 0) + 1
            window[s2[i]] = window.get(s2[i], 0) + 1

        if window == need:
            return True

        for r in range(len(s1), len(s2)):
            entering = s2[r]
            leaving = s2[r - len(s1)]

            window[entering] = window.get(entering, 0) + 1

            window[leaving] -= 1
            if window[leaving] == 0:
                del window[leaving]

            if window == need:
                return True

        return False
