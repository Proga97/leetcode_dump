class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0

        for word in words:
            for st in word:
                if i < len(s) and s[i] == st:
                    i += 1
                else:
                    return False

            if i == len(s):
                return True
        
        return False
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna