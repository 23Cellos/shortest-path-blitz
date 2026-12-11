from heapq import heappop, heappush
from os import environ, listdir


def main():
    inp_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = listdir(inp_dir)[0]
    with open(inp_dir + "/" + name, "rb") as f:
        a = list(map(int, f.read().split()))

    n, m, q = a[0], a[1], a[2]
    out_name = name[:-3] if name[-3:] == ".in" else name
    if q == 0:
        open(out_dir + "/" + out_name + ".out", "w").close()
        return
    adj = [[] for _ in range(n)]
    p = 3
    e = p + 3 * m
    for u, v, w in zip(a[p:e:3], a[p + 1 : e : 3], a[p + 2 : e : 3]):
        adj[u].append((v, w))

    groups = {}
    for i, (s, t) in enumerate(zip(a[e::2], a[e + 1 :: 2])):
        lst = groups.get(s)
        if lst is None:
            groups[s] = [(t, i)]
        else:
            lst.append((t, i))

    ans = [0] * q
    inf = 1 << 62
    dist = [inf] * n

    for s, lst in groups.items():
        if not adj[s]:
            for t, i in lst:
                ans[i] = 0 if t == s else -1
            continue
        # Localize hot-loop lookups for the Dijkstra loop below.
        push = heappush
        pop = heappop
        adj_local = adj
        need = {t for t, _ in lst}
        remaining = len(need)
        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in need:
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj_local[u]:
                nd = d + w
                dv = dist[v]
                if nd < dv:
                    if dv == inf:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, i in lst:
            dt = dist[t]
            ans[i] = dt if dt < inf else -1
        for x in touched:
            dist[x] = inf

    with open(out_dir + "/" + out_name + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        if q:
            f.write("\n")


main()
