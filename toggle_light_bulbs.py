class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for bulb in bulbs:
            if bulb not in freq:
                freq[bulb] = 1
            else:
                freq[bulb] = freq.get(bulb) + 1
        result = sorted([key for key, value in freq.items() if value % 2 != 0])
        print(freq,result)
        return result



bulbs = [10,30,20,10]
solution = Solution()
print(solution.toggleLightBulbs(bulbs))

# Input: bulbs = [10,30,20,10]

# Output: [20,30]

# Explanation:

# The bulbs[0] = 10th light bulb is currently off. We switch it on.
# The bulbs[1] = 30th light bulb is currently off. We switch it on.
# The bulbs[2] = 20th light bulb is currently off. We switch it on.
# The bulbs[3] = 10th light bulb is currently on. We switch it off.
# In the end, the 20th and the 30th light bulbs are on.