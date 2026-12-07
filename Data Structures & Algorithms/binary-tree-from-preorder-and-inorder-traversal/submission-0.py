# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#Preorder: [1, 2, 4, 5, 3, 6, 7]
#Inorder: [4, 2, 5, 1, 6, 3, 7]
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        base_root = TreeNode(preorder[0])
        root = base_root
        count = 1
        stack = [base_root]
        while count != len(preorder):
            current = preorder[count]
            if inorder.index(current)< inorder.index(root.val):
                root.left = TreeNode(current)
                root = root.left
                stack.append(root)
            else:
                while stack and inorder.index(current) > inorder.index(stack[-1].val):
                    parent = stack.pop()
                parent.right = TreeNode(current)
                root = parent.right
                stack.append(root)
                    
            count+=1
        return base_root




