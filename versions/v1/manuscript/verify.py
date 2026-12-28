"""Finite checks for the three-vertex path and the cyclic Heawood graph."""
from itertools import combinations, product

def graph(vertices, adjacent):
    return {x: {y for y in vertices if adjacent(x,y)} for x in vertices}

def gamma(g):
    for k in range(1,len(g)+1):
        for s in combinations(g,k):
            if set(s).union(*(g[x] for x in s)) == set(g):
                return k

def check(g, color):
    reached = {next(iter(g))}
    for _ in g:
        reached.update(set().union(*(g[x] for x in reached)))
    assert reached == set(g)
    pairs = 0
    for a,b in combinations(g,2):
        if color(a) == color(b):
            pairs += 1
            assert b in g[a] or any(color(x) != color(a) for x in g[a] & g[b])
    return pairs

def clique_number(g, candidates):
    # Each nonempty clique has a first vertex in the current removal order.
    best = 0
    while candidates:
        x = candidates.pop()
        best = max(best, 1 + clique_number(g, candidates & g[x]))
    return best

P = graph(range(3), lambda x,y: abs(x-y)==1)
H = graph(range(14), lambda x,y: min(x,y)<7<=max(x,y) and
          (min(x,y)-max(x,y))%7 in {0,1,3})
X = graph(list(product(P,H)), lambda x,y:
          x[0]==y[0] and y[1] in H[x[1]] or x[1]==y[1] and y[0] in P[x[0]])
assert (gamma(P),gamma(H)) == (1,4)
assert (check(P,lambda i:i%2),check(H,lambda j:j//7),
        check(X,lambda x:(x[0],x[1]//7))) == (1,42,126)
assert 2 not in P[0] and 1 not in H[0]
square = graph(X,lambda x,y:x!=y and (y in X[x] or X[x]&X[y]))
assert clique_number(square,set(X)) == 7
print("Domination numbers 1 and 4. Same-color pairs 1, 42 and 126.")
print("Product square clique number 7. Product requires 6 colors. Proposed bound 8.")

# Figure 1 of arXiv:2510.10284v1, page 6.
# Outer and inner hexagons clockwise from upper left, then
# upper, right, lower and central vertices of the inner star.
edges = {(i+j, i+(j+1)%6) for i in (0,6) for j in range(6)}
edges.update([(15,12),(15,13),(15,14),(5,11),(5,13),(1,7),(1,14),
              (3,9),(3,12),(6,12),(10,14),(8,13)])
fig = graph(range(16),lambda x,y: (x,y) in edges or (y,x) in edges)
labels = [3,1,3,1,3,1, 1,2,1,2,1,2, 2,2,2,1]
assert max(map(len,fig.values())) == 4 and gamma(fig)==4
print("Figure 1. Same-color pairs", check(fig,labels.__getitem__), "and domination number 4.")

for k in (2,3,4):
    n = k*k
    cells = range(2*n)
    masks = [(1<<x) | sum(1<<y for y in cells if x//n!=y//n and
             (x%k==y%k or x%n//k==y%n//k)) for x in cells]
    def dominates(s):
        covered = 0
        for x in s:
            covered |= masks[x]
        return covered == (1<<(2*n))-1
    # A smaller dominating set could be extended to size 2k-3.
    assert not any(map(dominates, combinations(cells,2*k-3)))
    assert dominates([i*(k+1) for i in range(k-1)]+[n+i*(k+1) for i in range(1,k)])
    print("Array side length", k, "and domination number", 2*k-2)
