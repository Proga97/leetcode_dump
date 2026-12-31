class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        nodes = defaultdict(int)
        for u, v in edges:
            nodes[u] += 1
            nodes[v] += 1
        
        res = 0
        curr_max = 0
        for n, val in nodes.items():
            # if val > curr_max:
            #     res = n
            #     curr_max = val
            if val == len(edges):
                return n
        
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna