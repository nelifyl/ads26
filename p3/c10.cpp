#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    cin >> n >> k;

    vector<long long> a(n);

    long long right = 0;

    for (int i = 0; i < n; i++) {
        long long x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;

        a[i] = max(x2, y2);
        right = max(right, a[i]);
    }

    long long left = 0;

    while (left < right) {
        long long mid = (left + right) / 2;

        int count = 0;

        for (long long x : a) {
            if (x <= mid) {
                count++;
            }
        }

        if (count >= k)
            right = mid;
        else
            left = mid + 1;
    }

    cout << left << '\n';

    return 0;
}