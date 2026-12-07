class Solution:
    def canJump(self, nums: List[int]) -> bool:
        target = len(nums)-1
        if target==0:
            return True
        if sum(nums)<target:
            return False
        start = 0
        end = nums[0]
        new_list = nums[start:end+1]
        while True:
            if end>=target: #max distance
                return True
            new_added_distance = [0]
            for idx,num in enumerate(new_list):
                max_dist = len(new_list)-idx-1
                new_added_distance.append(num-max_dist)
            if max(new_added_distance)==0: #newly added distance cannot cover
                return False
            else:
                start, end = end+1, end+max(new_added_distance)
                new_list = nums[start:end+1]