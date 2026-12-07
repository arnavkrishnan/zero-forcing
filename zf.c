#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int n, k, N;
uint64_t adj[64];
uint64_t full_mask;

int popcount64(uint64_t x){ return __builtin_popcountll(x); }

int closes(uint64_t S){
    uint64_t black = S;
    int changed = 1;
    while(changed){
        changed = 0;
        uint64_t bb = black;
        while(bb){
            int v = __builtin_ctzll(bb);
            bb &= bb-1;
            uint64_t wn = adj[v] & ~black;
            if(wn && (wn & (wn-1)) == 0){
                black |= wn;
                changed = 1;
            }
        }
        if(black == full_mask) return 1;
    }
    return black == full_mask;
}

int main(int argc, char** argv){
    if(argc < 4){ fprintf(stderr, "usage: %s n k s [max_report]\n", argv[0]); return 1; }
    n = atoi(argv[1]);
    k = atoi(argv[2]);
    int s = atoi(argv[3]);
    long max_report = argc > 4 ? atol(argv[4]) : 1;
    N = 2*n;
    if(N > 62){ fprintf(stderr, "too big\n"); return 1; }
    full_mask = (N==64)? ~0ULL : ((1ULL<<N)-1);
    memset(adj, 0, sizeof(adj));
    for(int i=0;i<n;i++){
        int xi = i;
        int xi1 = (i+1)%n;
        adj[xi] |= (1ULL<<xi1); adj[xi1] |= (1ULL<<xi);
        int yi = n+i;
        adj[xi] |= (1ULL<<yi); adj[yi] |= (1ULL<<xi);
        int yj = n + ((i+k)%n);
        adj[yi] |= (1ULL<<yj); adj[yj] |= (1ULL<<yi);
    }
    if(s == 0 || s > N){ printf("s out of range\n"); return 1; }
    uint64_t comb = (1ULL<<s) - 1;
    uint64_t limit = 1ULL<<N;
    long checked = 0;
    long found = 0;
    while(comb < limit){
        checked++;
        if(closes(comb)){
            found++;
            if(found <= max_report){
                printf("FOUND size=%d mask=%llu : ", s, (unsigned long long)comb);
                for(int i=0;i<N;i++) if(comb & (1ULL<<i)) printf("%d ", i);
                printf("\n");
            }
            if(found >= max_report) break;
        }
        uint64_t c = comb;
        uint64_t cl = c & (-c);
        uint64_t r = c + cl;
        comb = (((r ^ c) >> 2) / cl) | r;
    }
    printf("n=%d k=%d s=%d checked=%ld found=%ld\n", n, k, s, checked, found);
    return 0;
}
