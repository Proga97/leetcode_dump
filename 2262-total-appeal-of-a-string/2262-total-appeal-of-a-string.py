from collections import defaultdict

class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        res = 0
        n = len(s)

        for i, c in enumerate(s):
            c = ord(c) - ord("a")
            res += (i - last[c]) * (n - i)
            last[c] = i
        
        return res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna