"""Small adversarial tests of two individual steps. No external dependencies."""
from itertools import product, combinations
from fractions import Fraction as F

def rank(rows):
    a = [list(map(F, row)) for row in rows]
    n = len(a)
    k = 0
    for j in range(n):
        pivot = next((i for i in range(k, n) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        for i in range(k+1,n):
            if a[i][j]:
                t = a[i][j]/a[k][j]
                for l in range(j,n):
                    a[i][l] -= t*a[k][l]
        k += 1
    return k

def test_rank():
    # Projective shift stabilizers over these real vectors have multiplier +1 or -1.
    checked = excluded = equality = 0
    for h in range(1,9):
        for v in product((-1,0,1), repeat=h):
            if not any(v):
                continue
            rows = [v[j:]+v[:j] for j in range(h)]
            neg = tuple(-x for x in v)
            if any(row in (v,neg) for row in rows[1:]):
                excluded += 1
                continue
            m = sum(x!=0 for x in v)
            k = rank(rows)
            checked += 1
            assert k*(m+1) >= 2*h
            equality += int(k*(m+1)==2*h)
            if 2*m*k < 3*h:
                assert m < 3
                if m == 2 and h%2==0 and v[0] and v[h//2]:
                    raise AssertionError('opposite two-site support')
    print('Cyclic rank: checked',checked,'excluded by symmetry',excluded,'equality cases',equality)
    # Negative control: symmetry is essential for the rank estimate.
    assert rank([(1,)*4]*4)*(4+1) < 2*4

def test_cuts():
    # Generate nonnegative bilateral periodic sequences. Their recurrence
    # annihilator is 1-z^d. Verify the normalized tail identity at each
    # single cut, including cuts next to either endpoint.
    cuts = 0
    for d in range(1,8):
        for v in product(range(3),repeat=d):
            if not any(v):
                continue
            for s in range(d):
                active = [j for j in range(s-d+1,s+1) if v[j%d]]
                if len(active)!=1:
                    continue
                y=active[0]
                for k in range(3*d+1):
                    coeff=v[(y+k)%d]-(v[(y+k-d)%d] if k>=d else 0)
                    assert coeff == (v[y%d] if k==0 else 0)
                cuts+=1
    print('Single cuts for periodic sequences:',cuts)

def test_edges():
    # Adversarial case for Section 3: two products cancel to the last
    # known coefficient. The next one may be arbitrary in either direction.
    cases=0
    for w in range(3,19):
        for i,j in combinations(range(1,w),2):
            for direction in (1,-1):
                edge = direction*w
                g = i if direction==1 else j
                start = edge - g + direction
                # C has exactly one term. A cancels the later product.
                other = i+j-g
                for gap in (i,j):
                    out = {}
                    for pos,coef in ((start+gap,1),(start+other,-1)):
                        out[pos]=out.get(pos,0)+coef
                    assert all(not c or direction*(p-edge)>0 for p,c in out.items())
                assert direction*(start-(edge-g))==1
                cases+=1
    print('One-sided boundary tests:',cases)


def test_shift_direction():
    # Compute twice the real part of a mode, dividing by lambda at each step.
    checked = 0
    for a,b in ((1,1),(2,1),(-1,3),(0,2),(F(1,3),F(1,2))):
        norm = a*a+b*b
        for x,y in ((1,0),(0,1),(3,-5)):
            x,y = F(x),F(y)
            u = []
            for _ in range(14):
                u.append(2*x)
                x,y = (a*x+b*y)/norm, (a*y-b*x)/norm
            for prev,cur,nxt in zip(u,u[1:],u[2:]):
                assert prev-2*a*cur+norm*nxt == 0
                checked += 1
            if (a,b)==(1,1) and u[0]==2:
                assert u[:3]==[2,1,0]
                assert u[2]-2*a*u[1]+norm*u[0]==2  # reversed weights fail
    print('Exact shift recurrence checks:',checked,'reversed control rejected')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    test_shift_direction()
    test_edges()
    test_cuts()
    test_rank()
