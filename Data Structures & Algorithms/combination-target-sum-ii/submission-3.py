class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path =[]
        candidates.sort()
        def backtrack(start, remaning):
            if remaning == 0:
                res.append(path[:])
                return 
            for i in range(start, len(candidates)):
                if candidates[i]>remaning:
                    break
                if i > start and candidates[i]==candidates[i-1]:
                    continue
                path.append(candidates[i])
                backtrack(i+1,remaning-candidates[i])
                path.pop()
        backtrack(0,target)
        return res
                
        