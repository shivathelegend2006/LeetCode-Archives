class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        graph = [[] for i in range(n)]

        for a,b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = [False] * n
        res = list(s)

        for i in range(n):
            if visited[i]:
                continue

            indices = []
            chars = []
            stack = [i]
            visited[i] = True

            while stack:
                node = stack.pop()
                indices.append(node)
                chars.append(s[node])

                for ne in graph[node]:
                    if not visited[ne]:
                        visited[ne] = True
                        stack.append(ne)

            indices.sort()
            chars.sort()
            for k in range(len(indices)):
                res[indices[k]] = chars[k]
        return "".join(res)