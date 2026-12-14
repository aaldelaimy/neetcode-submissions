# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        index = []

        def dfs(root):
            nonlocal index

            if not root:
                return
            
            dfs(root.left)
            index.append(root.val)
            dfs(root.right)
        
        dfs(root)
        return index[k-1]