# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root == None:
            return []
        output = []
        queue = [root]
        while queue:
            next_queue = []
            level = []
            for node in queue:
                level.append(node.val)
            output.append(level[-1])
            for current in queue:
                if current.left:
                    next_queue.append(current.left)
                if current.right:
                    next_queue.append(current.right)
            queue = next_queue
        return output