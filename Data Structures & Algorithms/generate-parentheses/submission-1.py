class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        path = []
        def dfs(openCount,closeCount):
            if len(path) == 2*n:
                res.append("".join(path))
                return 
            for i in ['(',')']:
                if i =='(' and openCount==n:
                    continue
                if i == ')' and closeCount==openCount:
                    continue
                path.append(i)
                if i=='(':
                    dfs(openCount+1,closeCount)
                else:
                    dfs(openCount,closeCount+1)
                path.pop()
        dfs(0,0)
        return res


                



        