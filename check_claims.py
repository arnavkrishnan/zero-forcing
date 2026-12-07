from itertools import combinations


def petersen(n, k):
    adj = {x: set() for x in range(2 * n)}
    for i in range(n):
        adj[i].add((i + 1) % n)
        adj[(i + 1) % n].add(i)
        adj[i].add(n + i)
        adj[n + i].add(i)
        adj[n + i].add(n + (i + k) % n)
        adj[n + (i + k) % n].add(n + i)
    return adj


def closure(adj, S, rounds=False):
    black = set(S)
    hist = [set(black)]
    while True:
        forced = set()
        for b in black:
            wh = [x for x in adj[b] if x not in black]
            if len(wh) == 1:
                forced.add(wh[0])
        forced -= black
        if not forced:
            break
        black |= forced
        hist.append(set(black))
    return (black, hist) if rounds else black


def pretty(n, black):
    us = sorted(x for x in black if x < n)
    vs = sorted(x - n for x in black if x >= n)
    return f"u{us} v{vs}"


n = 12
adj = petersen(n, 3)
S = set(range(7))
black, hist = closure(adj, S, rounds=True)
print("== P(12,3), S={u0..u6} cascade ==")
for r, h in enumerate(hist):
    print(f" round {r}: {pretty(n, h)}")
assert black == set(range(24)), "S does not force P(12,3)!"
expected = [
    (set(range(7)), set()),
    (set(range(7)), {1, 2, 3, 4, 5}),
    (set(range(7)), {1, 2, 3, 4, 5, 7, 8, 10, 11}),
    ({0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11}, {1, 2, 3, 4, 5, 7, 8, 10, 11}),
    (set(range(12)), {0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11}),
    (set(range(12)), set(range(12))),
]
assert len(hist) == 6, f"expected 5 rounds, got {len(hist) - 1}"
for r, (eu, ev) in enumerate(expected):
    got_u = {x for x in hist[r] if x < n}
    got_v = {x - n for x in hist[r] if x >= n}
    assert got_u == eu and got_v == ev, f"round {r} mismatch: {pretty(n, hist[r])}"
print("PASS: cascade matches proof text and all six figure panels exactly (5 rounds).")

cnt = 0
V = set(range(24))
for comb in combinations(range(24), 6):
    cnt += 1
    if closure(adj, comb) == V:
        raise SystemExit(f"FOUND 6-set that forces: {comb}")
assert cnt == 134596
print(f"PASS: none of the {cnt} 6-subsets forces P(12,3).  => Z(P(12,3))=7")

bad = [m for m in range(9, 301) if closure(petersen(m, 3), set(range(8))) != set(range(2 * m))]
assert not bad, f"Prop 4 fails at {bad}"
print("PASS: {u0..u7} forces P(n,3) for every n in [9,300].")

forces = [m for m in range(7, 301) if closure(petersen(m, 3), set(range(7))) == set(range(2 * m))]
print(f"{{u0..u6}} forces P(n,3) for n in [7,300] exactly at: {forces}")

m = 13
bl = closure(petersen(m, 3), set(range(7)))
us = sorted(x for x in bl if x < m)
vs = sorted(x - m for x in bl if x >= m)
print(f"P(13,3) closure of u0..u6: |cl|={len(bl)} of {2 * m};  u={us}  v={vs}")
assert us == [0, 1, 2, 3, 4, 5, 6, 8, 11] and vs == [1, 2, 3, 4, 5, 7, 8, 11, 12] and len(bl) == 18
print("PASS: P(13,3) stall = 18 vertices, matches Figure 3's black set exactly.")
print("ALL PYTHON CHECKS PASSED")
