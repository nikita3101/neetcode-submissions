from collections import deque
from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        
        rows, cols = len(heights), len(heights[0])
        pacific_reachable = set()
        atlantic_reachable = set()
        
        def bfs(starts, visited):
            queue = deque(starts)
            visited.update(starts)
            
            while queue:
                r, c = queue.popleft()
                # Check all 4 directions
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr, nc = r + dr, c + dc
                    # Move uphill to cells not yet visited
                    if (0 <= nr < rows and 0 <= nc < cols and 
                        (nr, nc) not in visited and 
                        heights[nr][nc] >= heights[r][c]):
                        visited.add((nr, nc))
                        queue.append((nr, nc))

        pacific_starts = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        atlantic_starts = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]
        
        bfs(pacific_starts, pacific_reachable)
        bfs(atlantic_starts, atlantic_reachable)
        
        # Return cells reachable from both oceans
        return list(pacific_reachable & atlantic_reachable)
