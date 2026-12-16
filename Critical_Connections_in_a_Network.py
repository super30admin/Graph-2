# Time Complexity : O(V+E)
# Space Complexity : O(V+E)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this :

# Your code here along with comments explaining your approach
# Build an adjacency list using a HashMap to represent the undirected graph. Use Tarjan's algorithm with DFS to find critical connections. Maintain two arrays, disc and low,
# to store the discovery time and the earliest reachable discovery time for each node.
# During DFS, skip the parent to avoid treating the same edge as an alternative path. If a neighbor is unvisited, recursively visit it and update the current node's low value using the neighbor's low value. If the neighbor
# is already visited, update the current node's low value using the neighbor's discovery time.
# If the neighbor's low value is greater than the current node's discovery time, there is no alternative path back to the current node or its ancestors. Therefore, the edge is a critical connection. Add it to the result and return all critical connections after DFS completes.


class Solution:
    def criticalConnections(self, n: int, connections: list[list[int]]) -> list[list[int]]:
        self.disc = [-1] * n
        self.low = [-1] * n
        self.timer = 0
        self.res = []
        self.graphdict = defaultdict(list)
        for connection in connections:
            self.graphdict[connection[0]].append(connection[1])
            self.graphdict[connection[1]].append(connection[0])
        self.dfs(0, None)
        return self.res

    def dfs(self, node, parent):
        self.disc[node] = self.timer
        self.low[node] = self.timer
        self.timer += 1
        for neighbor in self.graphdict[node]:
            if neighbor == parent:
                continue
            if self.disc[neighbor] == -1:
                self.dfs(neighbor, node)
                self.low[node] = min(self.low[node], self.low[neighbor])
                 # Check if the edge is a critical connection
                if self.low[neighbor] > self.disc[node]:
                    self.res.append([node, neighbor])

            else:
                self.low[node] = min(self.low[node], self.disc[neighbor])

