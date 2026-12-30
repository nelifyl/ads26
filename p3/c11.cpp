#include <iostream>
#include <vector>
#include <unordered_map>
#include <sstream>
using namespace std;

int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int q;
    cin >> q;
    vector<long long> queries(q);
    for (int i = 0; i < q; i++) cin >> queries[i];

    int n, m;
    cin >> n >> m;

    unordered_map<long long, pair<int,int>> pos;
    pos.reserve((size_t)n * m * 2);

    for (int r = 0; r < n; r++){
        for (int c = 0; c < m; c++){
            long long v;
            cin >> v;
            pos[v] = {r, c};
        }
    }

    ostringstream out;
    for (int i = 0; i < q; i++){ 
        auto it = pos.find(queries[i]);
        if (it == pos.end()){
            out << -1 << "\n";
        } else {
            out << it->second.first << " " << it->second.second << "\n";
        }
    }

    cout << out.str();
    return 0;
}