"""Graph implementation for interview practice."""

from collections import defaultdict, deque


class Graph:
    """Graph representation using adjacency list."""
    
    def __init__(self, directed=False):
        """
        Initialize a graph.
        
        Args:
            directed: Whether the graph is directed
        """
        self.graph = defaultdict(list)
        self.directed = directed
    
    def add_edge(self, u, v):
        """
        Add an edge to the graph.
        
        Args:
            u: Source vertex
            v: Destination vertex
        """
        self.graph[u].append(v)
        if not self.directed:
            self.graph[v].append(u)
    
    def get_neighbors(self, vertex):
        """
        Get neighbors of a vertex.
        
        Args:
            vertex: The vertex to get neighbors for
            
        Returns:
            List of neighboring vertices
        """
        return self.graph[vertex]
    
    def bfs(self, start):
        """
        Breadth-first search from a starting vertex.
        
        Args:
            start: Starting vertex
            
        Returns:
            List of vertices in BFS order
        """
        visited = set()
        queue = deque([start])
        result = []
        
        while queue:
            vertex = queue.popleft()
            
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                
                for neighbor in self.graph[vertex]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        
        return result
    
    def dfs(self, start):
        """
        Depth-first search from a starting vertex.
        
        Args:
            start: Starting vertex
            
        Returns:
            List of vertices in DFS order
        """
        visited = set()
        result = []
        
        def dfs_helper(vertex):
            visited.add(vertex)
            result.append(vertex)
            
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    dfs_helper(neighbor)
        
        dfs_helper(start)
        return result
