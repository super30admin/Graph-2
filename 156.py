class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:

        #Method 1 - BFS with visited array but 3D array not 2D 
        #TC - O(m*n*k), SC - O(m*n*k)
        #Here finding shortest path in reg scenarios is bfs or dfs with visited array or set works, but here
        #we have obstacles and k obstacles we are allowed to go through, so going to r,c with k=1 and r,c with k=0 is totally different, 

        #Example: [0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,1,0]], k = 1
        #arriving at 2,1 with k=0 means I cant go thorugh any more obstacles destination has 3 walls aroudn it so you need k to be atleast 1 when you get there, but this route wont be able to reqch there at all, but arriving at 2,1 with k=1 means I can still go through 1 obstacle, and go through the obstacle at the destination. 

        #Also, since doing BFS, if we reach to 2,1 with k=1 we can mark visited[2][1][k=1] as True cause only other way I'll reach here agin with same k will be with same number of stpes or more never less (nature of BFS)
        m=len(grid)
        n=len(grid[0])

        visited=[[[False for _ in range(k+2)] for _ in range(n)] for _ in range(m)] #3D visited array
        q=deque()
        q.append((0,0,k))
        visited[0][0][k]=True
        dirs=[[0,1],[1,0],[0,-1],[-1,0]]
        steps=0

        while q:
            size=len(q)
            for _ in range(size):
                curr_r,curr_c,curr_k=q.popleft()
                if curr_r==m-1 and curr_c==n-1: return steps #if we reach dest -> return steps taken
                for d in dirs:
                    nr=curr_r+d[0]
                    nc=curr_c+d[1]

                    if 0<=nr<m and 0<=nc<n: #bounds check
                        nk=curr_k-grid[nr][nc] #new k will be curr_k-1 if obstancle present else curr_k-0
                        if nk>=0 and not visited[nr][nc][nk]: #make sure nk is inbounds and visited[nr][nc][nk] hasnt been visited already
                            q.append((nr,nc,nk))
                            visited[nr][nc][nk]=True
                
            steps+=1
        return -1
        

