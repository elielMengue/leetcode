from typing import List

def twoSum(self, nums: List[int], target): #solution non optimisée O(n^2)
	sum = 0
	for element in range(len(nums)) :
		for forward in range(element + 1, len(nums)):
			sum = nums[element] + nums[forward]
			if sum == target :
				return [element, forward]


def twoSum(nums, target): #solution optimisée O(n)
	prev_map = {}

	for i,n in enumerate(nums):
		diff = target - n
		if diff in prev_map :
			return [prev_map[diff], i]
		prev_map[n] = i