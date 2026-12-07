# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
        queue = [root]
        output = []
        while queue:
            level = []
            next_queue = []
            for node in queue:
                level.append(node.val)
            output.append(level)
            for current in queue:
                if current.left:
                    next_queue.append(current.left)
                if current.right:
                    next_queue.append(current.right)
                else:
                    continue
            queue = next_queue
        return output