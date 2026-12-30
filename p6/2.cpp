#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, m;
    if (!(cin >> n >> m)) return 0;

    vector<int> c(n);
    for (int i = 0; i < n; ++i) {
        cin >> c[i];
    }

    vector<int> d(m);
    for (int i = 0; i < m; ++i) {
        cin >> d[i];
    }

    sort(c.begin(), c.end());
    sort(d.begin(), d.end());

    vector<int> result;
    int i = 0, j = 0;


    while (i < n && j < m) {
        if (c[i] == d[j]) {
            result.push_back(c[i]);
            i++;
            j++;
        } else if (c[i] < d[j]) {
            i++;
        } else {
            j++;
        }
    }

    for (size_t k = 0; k < result.size(); ++k) {
        cout << result[k] << (k + 1 == result.size() ? "" : " ");
    }
    cout << "\n";

    return 0;
}