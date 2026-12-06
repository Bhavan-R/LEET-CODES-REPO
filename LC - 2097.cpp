class Solution {
public:
    vector<vector<int>> validArrangement(vector<vector<int>>& p) {
        unordered_map<int, vector<int>> g;
        unordered_map<int, int> in, out;
        
        for (const auto& e : p) {
            g[e[0]].push_back(e[1]);
            out[e[0]]++;
            in[e[1]]++;
        }
        
        int s = p[0][0];
        for (const auto& [u, d] : out) {
            if (d - in[u] == 1) {
                s = u;
                break;
            }
        }
        
        vector<int> a;
        stack<int> k;
        k.push(s);
        
        while (!k.empty()) {
            int u = k.top();
            if (!g[u].empty()) {
                int v = g[u].back();
                g[u].pop_back();
                k.push(v);
            } else {
                a.push_back(u);
                k.pop();
            }
        }
        
        reverse(a.begin(), a.end());
        vector<vector<int>> r;
        r.reserve(p.size());
        
        for (int i = 0; i < (int)a.size() - 1; ++i) {
            r.push_back({a[i], a[i + 1]});
        }
        
        return r;
    }
};
