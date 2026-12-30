class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        dis_arr = set()
        for n, v in counts.items():
            if v == 1:
                dis_arr.add(n)
        
        res = 0
        for n in arr:
            if n in dis_arr:
                res += 1
            if res == k:
                return n

        return ""


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna