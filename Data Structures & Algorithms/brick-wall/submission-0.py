class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:

        edge_count = {}

        for row in wall:
            position = 0

            for brick in row[:-1]:
                position += brick
                edge_count[position] = edge_count.get(position, 0) + 1

        max_edges = max(edge_count.values(), default=0)

        return len(wall) - max_edges