from typing import List

class Solution:
    def minMalwareSpread(
        self, graph: List[List[int]], initial: List[int]
    ) -> int:

        n = len(graph)

        # Store initially infected nodes for O(1) lookup
        infected = set(initial)

        # Track visited nodes
        visited = set()

        # Default answer handles ties and cases where
        # removing any infected node saves zero nodes
        answer = min(initial)
        max_saved = 0

        # Explore one connected component
        def dfs(node):

            visited.add(node)

            # Current component size
            size = 1

            # Track infected nodes in this component
            infected_count = 1 if node in infected else 0

            infected_node = node if node in infected else -1

            # Explore all connected neighbors
            for neighbor in range(n):

                if (
                    graph[node][neighbor] == 1
                    and neighbor not in visited
                ):

                    child_size, child_count, child_node = dfs(
                        neighbor
                    )

                    # Combine component information
                    size += child_size
                    infected_count += child_count

                    if child_node != -1:
                        infected_node = child_node

            return size, infected_count, infected_node

        # Explore every connected component
        for node in range(n):

            if node not in visited:

                size, count, candidate = dfs(node)

                # A component can be saved only if it
                # contains exactly one infected node
                if count == 1:

                    # Choose the component that saves
                    # the maximum number of nodes
                    if (
                        size > max_saved or
                        (
                            size == max_saved
                            and candidate < answer
                        )
                    ):

                        max_saved = size
                        answer = candidate

        return answer


# Time Complexity: O(n^2)
# n is the number of nodes in the graph.
# Every node is visited exactly once.
# For each node, we scan an entire adjacency matrix row
# containing n entries.
# Overall: O(n * n) = O(n^2).

# Auxiliary Space Complexity: O(n)
# Visited set: O(n).
# Infected set: O(n).
# DFS recursion stack: O(n).
# No additional adjacency matrix is created.
# Overall: O(n).