class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        result = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
            
            can_connect = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break
            
            if can_connect:
                parent[root_u] = root_v
                result.append(True)
            else:
                result.append(False)

        return result
