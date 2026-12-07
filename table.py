import itertools


def build_graph(n, k):
    N = 2 * n
    adj = [set() for _ in range(N)]
    for i in range(n):
        xi, xi1 = i, (i + 1) % n
        adj[xi].add(xi1)
        adj[xi1].add(xi)
        yi = n + i
        adj[xi].add(yi)
        adj[yi].add(xi)
        yj = n + (i + k) % n
        adj[yi].add(yj)
        adj[yj].add(yi)
    return adj, N


def closes(S, adj, N):
    black = set(S)
    changed = True
    while changed:
        changed = False
        for v in list(black):
            white_nb = adj[v] - black
            if len(white_nb) == 1:
                black |= white_nb
                changed = True
        if len(black) == N:
            return True
    return len(black) == N


def min_zf(n, k, smax=9):
    adj, N = build_graph(n, k)
    for s in range(1, smax + 1):
        for combo in itertools.combinations(range(N), s):
            if closes(set(combo), adj, N):
                return s, combo
    return None, None


if __name__ == "__main__":
    for n in range(7, 16):
        s, combo = min_zf(n, 3, smax=9)
        print(f"n={n} k=3 -> Z={s}  witness={combo}")
