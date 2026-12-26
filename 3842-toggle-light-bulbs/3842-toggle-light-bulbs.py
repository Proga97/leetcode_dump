class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        b_arr = [-1] * 101

        for b in bulbs:
            b_arr[b] *= -1
        
        res = []

        for i, b in enumerate(b_arr):
            if b == 1:
                res.append(i)
        
        return res
            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna