class Solution:
    def bulbSwitch(self, n: int) -> int:
    # 0    1 2 3 4 5 6 7 8 9 0
    # 1    1 1 1 1 1 1 1 1 1 1
    # 2    1 0 1 0 1 0 1 0 1 0
    # 3    1 0 0 0 1 1 1 0 0 0
    # 4    1 0 0 1 1 1 1 1 0 0
    # 5    1 0 0 1 0 1 1 1 0 1
    # 6    1 0 0 1 0 0 1 1 0 1

        return floor(sqrt(n))


        
            

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna