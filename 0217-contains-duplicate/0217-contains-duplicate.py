class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        setu=set(nums)
        if len(setu)==len(nums):
            return False
        else:
            return True