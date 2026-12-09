class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS , COLS = len(board), len(board[0])
        visited = [[False]*COLS for _ in range (ROWS)]
        def dfs(r,c,i):
            if i ==len(word):
                return True 
            if(r>=ROWS or r<0 or c>=COLS or c <0 or word[i]!=board[r][c] or visited[r][c]):
                return False 
            visited[r][c]=True
            for dr , dc in[(0,1),(0,-1),(1,0),(-1,0)]:
                if dfs(r+dr,c+dc,i+1):
                    return True
            visited[r][c]=False
            return False 
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        return False 
                    
                
         