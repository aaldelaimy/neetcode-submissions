# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        res = 0

        def dfs(root, maximum):
            nonlocal res

            if not root:
                return None
            
            if root.val >= maximum:
                res += 1
                maximum = root.val
            
            dfs(root.left, maximum)
            dfs(root.right, maximum)

        dfs(root, float('-inf'))
        return res
