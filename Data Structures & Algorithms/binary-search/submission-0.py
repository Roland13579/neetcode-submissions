class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0
        right = len(nums) - 1

        while left<=right: #the condition ends when you cant calculate mid no more
            mid = left + ((right - left) // 2)

            if nums[mid] > target:
                right = mid - 1 #boundary shift to left half
            elif nums[mid] < target:
                left = mid + 1
            else:
                return mid
        return -1
        