class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        element = nums[0]
        highest = freq[element]

        for num in freq:
            if freq[num] > highest:
                highest = freq[num]
                element = num

        return element
        