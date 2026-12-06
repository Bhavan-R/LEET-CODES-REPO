class Solution {
public:
    int minStepsToTarget(vector<vector<int>>& g, vector<int>& t) {
        int m = g.size();
        int n = g[0].size();
        int x = t[0];
        int y = t[1];

        vector<vector<int>>d(m, vector<int>(n, -1));
        queue<pair<int, int>>q;

        for (int i = 0 ; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                bool e = false;
                if (i == 0 && (g[i][j] &1)) e = true;
                if (j == n - 1 && (g[i][j] & 2)) e = true;
                if (i == m - 1 && (g[i][j] & 4)) e = true;
                if (j == 0 && (g[i][j] & 8)) e = true;

                if (e) {
                    d[i][j] = 1;
                    q.push({i, j});
                }
            }
        }

        int a[4] = {-1, 0, 1, 0};
        int b[4] = {0, 1, 0, -1};
        int k[4] = {1, 2, 4, 8};
        int h[4] = {4, 8, 1, 2};

        while (!q.empty()) {
            auto p = q.front();
            q.pop();
            
            int r = p.first;
            int c = p.second;

            if (r == x && c == y) return d[r][c];

            for (int i = 0; i <4; ++i) {
                if (g[r][c] && k[i]) {
                    int u = r + a[i];
                    int v = c + b[i];

                    if (u >= 0 && u < m && v >= 0 && v < n &&(g[u][v] & h[i])&& d[u][v] == -1) {
                        d[u][v] = d[r][c] + 1;
                        q.push({u, v});
                    }
                }
            }
        }
        return -1;
    }
};
