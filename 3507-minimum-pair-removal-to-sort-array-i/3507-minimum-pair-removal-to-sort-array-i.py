class Solution:
    def minimumPairRemoval(self, nums):
        operations = 0

        while any(nums[i] > nums[i+1] for i in range(len(nums)-1)):
            min_sum = float('inf')
            index = 0

            for i in range(len(nums)-1):
                if nums[i] + nums[i+1] < min_sum:
                    min_sum = nums[i] + nums[i+1]
                    index = i

            nums[index] += nums[index+1]
            nums.pop(index+1)
            operations += 1

        return operations