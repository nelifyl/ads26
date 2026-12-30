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

    long long left = 0;
    long long right = 0;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        left = max(left, a[i]);
        right += a[i];
    }

    while (left < right) {
        long long mid = (left + right) / 2;

        int blocks = 1;
        long long current = 0;

        for (long long x : a) {
            if (current + x <= mid) {
                current += x;
            } else {
                blocks++;
                current = x;
            }
        }

        if (blocks <= k)
            right = mid;
        else
            left = mid + 1;
    }

    cout << left << '\n';

    return 0;
}