"""Finite exact checks for the loss-layer and threshold arguments."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def check(condition, context):
    if not condition:
        raise AssertionError(context)


def layer(n, t):
    return [frozenset(x) for x in combinations(range(n), t)]


def disjoint_average(n, t, s):
    """Apply the integer numerator of D*D to every coordinate vector."""
    left, right = layer(n, t), layer(n, s)
    rows = [[i for i, x in enumerate(left) if x.isdisjoint(y)] for y in right]
    columns = [[j for j, row in enumerate(rows) if i in row] for i in range(len(left))]
    a, b = comb(n - s, t), comb(n - t, s)
    label = (n, t, s)
    check(all(len(row) == a for row in rows), ("forward degree", label))
    check(all(len(col) == b for col in columns), ("reverse degree", label))
    check(len(right) * a == len(left) * b, ("uniform adjoint", label))

    def gram(v):
        u = [sum(v[i] for i in row) for row in rows]
        return [sum(u[j] for j in col) for col in columns]

    # The product must be a scalar times the constant projection. This
    # tests the entire orthogonal complement, including any null space.
    z = a * b
    roots = [comb(n - s - j, t - j) * comb(n - t - j, s - j)
             for j in range(1, min(t, s) + 1)]
    if t > s:
        roots.append(0)
    size = len(left)
    target = prod(z - x for x in roots)
    for i in range(size):
        v = [0] * size
        v[i] = 1
        for x in roots:
            v = [y - x * w for y, w in zip(gram(v), v)]
        check(all(size * w == target for w in v), ("Gram polynomial", label, i))

    # A star attains both the spectral bound and the disjoint-only slope.
    f = [int(0 in x) for x in left]
    g = [int(0 in y) for y in right]
    slope = Q(t, n - s)
    r2 = Q(t * s, (n - t) * (n - s))
    centered = [size * v - sum(f) for v in f]
    check(any(centered) and Q(max(roots), z) == r2, ("top root", label))
    check(gram(centered) == [z * r2 * v for v in centered], ("star mode", label))
    direct = [Q(sum(f[i] for i in row), a) for row in rows]
    check(direct == [slope * (1 - v) for v in g], ("star average", label))
    check(Q(sum(f), size) == slope * (1 - Q(sum(g), len(g))), ("star mean", label))
    print(f"layers {n},{t},{s}   r^2={r2}   slope={slope}")


def grouping(n, p, h, alpha, width):
    """Integer threshold h. Count microintervals instead of intersecting real intervals."""
    a, b = alpha.numerator, alpha.denominator
    check(p / (1 - p) < alpha < 1 and width <= h and 2 * (h + width) < n,
          ("window", n, p))
    mass = {0: Q(1)}
    odds = p / (1 - p)
    for j in range(1, width + 1):
        mass[j] = mass[j - 1] * odds * Q(n - h - j + 1, h + j)
        mass[-j] = mass[1 - j] / odds * Q(h - j + 1, n - h + j)
    if n <= 100:
        exact = [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]
        check(sum(exact) == 1, "binomial normalization")
        check(all(m == exact[h + j] / exact[h] for j, m in mass.items()), "mass ratios")

    counts = Counter((1 + k // a, k // b) for k in range(a * width))
    rows, columns, loads = Counter(), Counter(), Counter()
    error = Q(0)
    for (j, ell), count in counts.items():
        check(ell < alpha * j, ("support", j, ell))
        weight = Q(count, a)
        rows[j] += weight
        columns[ell] += weight
        loads[ell] += weight * mass[j] / mass[-ell] * Q(h + j, n - h + ell)
        error += weight * (2 * Q(2)**(ell - j) + Q(2)**(-j))
    check(rows == {j: 1 for j in range(1, width + 1)}, "row sums")
    check(max(columns.values()) <= 1 / alpha, "column capacity")
    check(error <= 1 + 2 / (1 - alpha), "geometric sum")
    limit = (1 + p / ((1 - p) * alpha)) / 2
    peak = max(loads.values())
    check(peak < limit < 1, ("column load", p))
    upper = 1 + (10**6 * peak.numerator) // peak.denominator
    print(f"p={p}   width={width}   max load < 0.{upper:06d}   lambda={limit}")


def bell_example():
    """Three logical qubits encoded as |abc> -> |aaabc>."""
    patterns = [x for t in range(6) for x in layer(5, t)]
    blocks = (range(3), (3,), (4,))
    words = list(product((0, 1), repeat=5))

    def decode(x, lost):
        # A surviving copy controls XORs into its surviving duplicates.
        out, env = [], [x[i] for i in sorted(lost)]
        for block in blocks:
            bits = [x[i] for i in block if i not in lost]
            out.append(bits[0] if bits else 0)
            env.extend(bit ^ bits[0] for bit in bits[1:])
        return tuple(out), tuple(env)

    # Each row of sqrt(8) V_T has support on pairs (reference, physical word).
    # Across a pair of patterns, row intersections count Bell overlaps.
    maps = {t: {x: decode(x, t) for x in words} for t in patterns}
    success = {}
    for t, u in maps.items():
        check(len(set(u.values())) == len(words), ("isometry", t))
        branch = Counter()
        for r in product((0, 1), repeat=3):
            out, env = u[(r[0], r[0]) + r]
            if out == r:
                branch[env] += 1
        success[t] = Q(sum(k * k for k in branch.values()), 8**2)
        predicted = prod(Q(1, 4) if t.issuperset(block) else
                         Q(1, 2) if t.intersection(block) else Q(1) for block in blocks)
        check(success[t] == predicted, ("Bell probability", t))
        for s, v in maps.items():
            row_sums = Counter(env for x, (out, env) in u.items() if out == v[x][0])
            check(max(row_sums.values()) <= 2**(5 - len(t | s)), ("row sum", t, s))

    means = [sum(success[t] for t in layer(5, k)) / comb(5, k) for k in range(6)]
    p = Q(1, 4)
    direct = sum(value * p**len(t) * (1 - p)**(5 - len(t)) for t, value in success.items())
    grouped = sum(comb(5, k) * p**k * (1 - p)**(5 - k) * f for k, f in enumerate(means))
    check(direct == grouped, "conditional averaging")
    print("Bell means   " + " ".join(map(str, means)))
    print(f"Bell success at p={p}   {direct}   {len(patterns)**2} ordered pairs")


def main():
    for case in [(7, 2, 0), (8, 3, 2), (9, 2, 4), (9, 4, 2), (9, 4, 4)]:
        disjoint_average(*case)
    grouping(80, Q(1, 4), 20, Q(2, 3), 12)
    for p, alpha in [(Q(6, 25), Q(2, 3)), (Q(2, 5), Q(5, 6)), (Q(49, 100), Q(49, 50))]:
        n = 10**12
        grouping(n, p, int(n * p) - 10**6, alpha, 128)
    bell_example()
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
