# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        output = []
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            current = stack.pop()
            output.append(current.val)
            if current.right != None:
                root = current.right
            if len(output) == k:
                break
        
        kth_smallest = output.pop()
        return kth_smallest
