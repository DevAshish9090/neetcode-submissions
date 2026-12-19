class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)

        current_count = 1
        max_count = 0

        for i in num_set:

            if i - 1 not in num_set:

                current = i
                current_count = 1

                while current + 1 in num_set:
                    current += 1
                    current_count += 1

                max_count = max(max_count, current_count)

        return max_count