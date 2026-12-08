class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for idx, val in enumerate(nums):
            complement = target - val
            if complement in seen:
                # found a matching pair with different indices
                return [seen[complement], idx]
            seen[val] = idx
        