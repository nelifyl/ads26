import sys
it = map(int, sys.stdin.read().split())
n, m = next(it), next(it)
g = [[] for _ in range(n + 1)]
for _ in range(m):
  u, v = next(it), next(it)
  g[u].append(v)
  g[v].append(u)
vis = [0] * (n + 1)
ans = 0
for s in range(1, n + 1):
  if vis[s]:
    continue
  ans += 1
  vis[s] = 1
  st = [(s, 0)]
  while st:
    u, p = st.pop()
    ch = [v for v in g[u] if v != p]
    if p and len(ch) > len(g[p]) - 1:
      ans += 1
    for v in ch:
      if not vis[v]:
        vis[v] = 1
        st.append((v, u))
print(ans)