def py_graph_cycle_detector(graph: dict[int, list[int]]) -> bool:
    state = {}
    def dfs(u: int) -> bool:
        if state.get(u) == 1:
            return True
        if state.get(u) == 2:
            return False
        state[u] = 1
        for v in graph.get(u, []):
            if dfs(v):
                return True
        state[u] = 2
        return False
    return any(dfs(node) for node in graph)


# Write a function that determines whether a directed graph contains at least one cycle.

# The function takes a dictionary representing an adjacency list where keys are integer node IDs and values are lists of integer neighbor node IDs.

# The function should:
# - Return True if the directed graph contains a cycle.
# - Return False if the graph is acyclic or if the input graph dictionary is empty.
# - Correctly handle graphs with multiple disconnected components.