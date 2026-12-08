class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        lSum = 0
        rSum = sum(nums)
        if rSum == 0: return 0
        n = len(nums)
        min_d = float("inf")
        res = 0 
        for i in range(n):
            lSum += nums[i]
            rSum -= nums[i]
            if n - i - 1 != 0:
                diff = abs(floor(lSum/(i + 1)) - floor(rSum/ (n - i - 1)))
            else:
                diff = abs(floor(lSum/(i + 1)))
            if diff < min_d:
                    res = i
                    min_d = diff

        
        return res

            



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna