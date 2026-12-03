class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        path= []
        used =[False]*len(nums)

        def dfs():
            if len(path)==len(nums):
                res.append(path[:])
                return 
            for num in range(len(nums)):
                if used[num]: 
                    continue
                used[num]=True
                path.append(nums[num])
                dfs()
                path.pop()
                used[num]=False
        dfs()
        return res
                

        