class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #Easy way is to enumerate the list and return the index when the number is found

    # [5,6,0,1,2,3,4]
    # Thought process is that one side will confirm be sorted (find the sorted side)
        left = 0
        right = len(nums)-1
        while (left<=right):
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid

            # Left side is sorted
            # Eg. [1,2,3,4]
            if nums[left] <= nums[mid]:
                # If target<1 or >4, means its def not in this half
                if target > nums[mid] or target < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                #If right side is sorted
                if target > nums[right] or target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
        return -1