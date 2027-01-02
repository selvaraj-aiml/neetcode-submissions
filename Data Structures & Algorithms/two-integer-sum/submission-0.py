class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i in range(len(nums)):
            needs=target-nums[i]
            if needs in seen:
                return [seen[needs],i]
            seen[nums[i]]=i

            
        