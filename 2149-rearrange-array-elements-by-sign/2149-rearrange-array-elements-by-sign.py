class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos = [x for x in nums if x >= 0]
        neg = [x for x in nums if x < 0]
        result = []
        for p,n in zip(pos,neg):
            result.extend([p,n])
        return result
        