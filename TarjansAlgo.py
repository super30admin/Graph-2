from typing import List
from collections import defaultdict
import sys

class Solution:
    def criticalConnections(
        self, n: int, connections: List[List[int]]
    ) -> List[List[int]]:

        # Avoid Python recursion limit for large graphs
        sys.setrecursionlimit(max(1000, 2 * n + 100))

        # Build an undirected adjacency list
        graph = defaultdict(list)

        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)

        # Discovery time of each node
        # -1 indicates an unvisited node
        disc = [-1] * n

        # Earliest discovery time reachable from each node
        low = [-1] * n

        timer = 0
        bridges = []

        def dfs(node, parent):
            nonlocal timer

            # Assign discovery time and low-link value
            disc[node] = low[node] = timer
            timer += 1

            for neighbor in graph[node]:

                # Ignore the edge back to the parent
                if neighbor == parent:
                    continue

                # Visit an unvisited neighbor
                if disc[neighbor] == -1:

                    dfs(neighbor, node)

                    # Update the earliest reachable node
                    low[node] = min(
                        low[node], low[neighbor]
                    )

                    # No alternative path exists from the
                    # neighbor's subtree back to node or
                    # any of its ancestors
                    if low[neighbor] > disc[node]:
                        bridges.append([node, neighbor])

                else:

                    # Back edge to an already visited node
                    low[node] = min(
                        low[node], disc[neighbor]
                    )

        # Visit every connected component
        for node in range(n):
            if disc[node] == -1:
                dfs(node, -1)

        return bridges


# Time Complexity: O(V + E)
# V is the number of vertices (servers).
# E is the number of edges (connections).
# Building the adjacency list takes O(V + E).
# DFS visits every vertex once.
# Each undirected edge is examined twice.
# Overall: O(V + E).

# Auxiliary Space Complexity: O(V + E)
# Adjacency list: O(V + E).
# Discovery time array: O(V).
# Low-link array: O(V).
# DFS recursion stack: O(V).
# Overall: O(V + E).

# Output Space Complexity: O(V)
# An undirected graph can contain at most V - 1 bridges.