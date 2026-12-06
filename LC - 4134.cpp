class Solution {
public:
    vector<int> simulateArray(vector<int>& a, int b) {
        int c = a.size();
        for (int d = 0; d < b; d++) {
            vector<int> e = a;
            for (int f = 0; f < c ; f++) {
                if (f > 0 && a[f] > a[f-1]) {
                    e[f]++;
                }
                if (f < c-1 && a[f] <= a[f + 1]) {
                    e[f]--;
                }
            }
            a =e;
        }
        return a;
    }
};v
