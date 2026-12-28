class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen=dict()
        for i in range(len(nums)):
            num=nums[i]
            val=target-num
            if val in seen:
                return [seen.get(val),i]
            seen[num]=i
        return []