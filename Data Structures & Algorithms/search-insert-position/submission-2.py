class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1

        possible = len(nums)

        while (left <= right):
            mid = (left + right)//2

            if nums[mid] == target:
                # Return the index if target is found
                return mid
            # Else where it can inserted
            elif nums[mid] < target:
                # This is not the place where target can be inserted since if we insert here array will not remain sorted
                left = mid+1
            else:
                possible = mid
                right = mid-1
        return possible