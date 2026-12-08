import os
from bisect import bisect_right
from itertools import repeat
from operator import add

INF = 1 << 62


def solve_frontier(items, W, n_items, dim):
    # Pareto-frontier DP: keep the nondominated (weight, value) pairs.
    # Each item shifts the frontier (C-speed list comps) and merges the two
    # weight-sorted lists, pruning dominated pairs (Python loop, but the
    # frontier is usually far smaller than W). Aborts (returns None) when the
    # frontier grows so large the plain DP would be cheaper, so it never
    # loses badly: (A) frontier size over half the DP dimension, or (B)
    # cumulative frontier work over a quarter of the DP cell count.
    ws = [0]
    vs = [0]
    work = 0
    for w, v in items:
        nw = [x + w for x in ws]
        nv = [x + v for x in vs]
        mws = []
        mvs = []
        i = j = 0
        n1 = len(ws)
        n2 = len(nw)
        best = -1
        while i < n1 or j < n2:
            if j >= n2 or (i < n1 and ws[i] <= nw[j]):
                cw, cv = ws[i], vs[i]
                i += 1
                if j < n2 and nw[j] == cw:
                    if nv[j] > cv:
                        cv = nv[j]
                    j += 1
            else:
                cw, cv = nw[j], nv[j]
                j += 1
            if cw > W:
                break
            if cv > best:
                mws.append(cw)
                mvs.append(cv)
                best = cv
        ws, vs = mws, mvs
        work += len(ws)
        if len(ws) > dim // 2 or work * 4 > n_items * dim:
            return None
    return vs[-1] if vs else 0


def solve_cap(items, W):
    # dp[c] = best value with capacity exactly c (or at most c, monotone)
    # Single-pass list comprehension over zip(dp[w:], dp+v): ~2x faster than
    # building a shifted list and map(max, ...) — measured on 1.2M-cell cases.
    dp = [0] * (W + 1)
    for w, v in items:
        if w > W:
            continue
        dp[w:] = [
            a if a >= b else b
            for a, b in zip(dp[w:], map(add, dp, repeat(v)))
        ]
    return dp[W]


def solve_val(items, W, total_v):
    # dp[v] = min weight achieving value v (same fast comprehension form)
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        if v == 0:
            continue
        dp[v:] = [
            a if a <= b else b
            for a, b in zip(dp[v:], map(add, dp, repeat(w)))
        ]
    best = 0
    for val, wt in enumerate(dp):
        if wt <= W and val > best:
            best = val
    return best


def _pareto(pairs):
    # pairs: list of (weight, value); return pruned list sorted by weight,
    # strictly increasing value, no dominated pair.
    pairs.sort()
    out = []
    best_v = -1
    for w, v in pairs:
        if v > best_v:
            out.append((w, v))
            best_v = v
    return out


def solve_mitm(items, W):
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def gen(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(sw + w, sv + v) for sw, sv in sums]
        return sums

    L = _pareto(gen(left))
    R = _pareto(gen(right))
    rw = [w for w, _ in R]
    rv = [v for _, v in R]
    best = 0
    for w, v in L:
        if w > W:
            break
        j = bisect_right(rw, W - w) - 1
        if j >= 0:
            tot = v + rv[j]
            if tot > best:
                best = tot
    return best


def solve_case(items, W):
    # items: list of (weight, value) with weight <= W and value > 0
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # cost estimates (element operations) for each method
    cap_cost = n * (W + 1)
    val_cost = n * (total_v + 1)
    if n <= 30:
        mitm_cost = 1 << (n // 2 + 1)
        if mitm_cost < cap_cost and mitm_cost < val_cost:
            return solve_mitm(items, W)
    if cap_cost <= val_cost:
        dim = W
    else:
        dim = total_v
    if min(cap_cost, val_cost) >= 20000:
        # Frontier DP wins when the frontier stays well under the DP size;
        # it aborts early to the DP when the frontier grows too large.
        got = solve_frontier(items, W, n, dim)
        if got is not None:
            return got
    if cap_cost <= val_cost:
        return solve_cap(items, W)
    return solve_val(items, W, total_v)


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n_in = next(it)
        W = next(it)
        if W == 0:
            # consume items, answer 0 (no item fits: weight >= 1)
            for _ in range(n_in):
                next(it)
                next(it)
            out.append("0")
            continue
        items = []
        for _ in range(n_in):
            w = next(it)
            v = next(it)
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


if __name__ == "__main__":
    main()
