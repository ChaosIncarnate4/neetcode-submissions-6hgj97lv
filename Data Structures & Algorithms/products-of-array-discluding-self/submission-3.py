class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        product = 1
        for i in nums:
            output.append(product)
            product *= i

        product = 1
        for j in reversed(range((len(nums)))):
            output[j] *= product
            product *= nums[j]

        return output