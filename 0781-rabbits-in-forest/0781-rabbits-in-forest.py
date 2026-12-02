
class Solution:
    def numRabbits(self, answers):
        count = {}

        for x in answers:
            count[x] = count.get(x, 0) + 1

        total = 0

        for x, frequency in count.items():
            group_size = x + 1
            groups = (frequency + group_size - 1) // group_size

            total += groups * group_size

        return total
