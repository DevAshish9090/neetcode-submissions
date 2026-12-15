class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        

        for i in range(0,len(nums)):
            remaining = target - nums[i]
            if remaining in hashmap:
                return [hashmap[remaining],i]
            else:
                hashmap[nums[i]] = i    

        