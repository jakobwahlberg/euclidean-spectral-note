"""Numerical checks behind the note "Explicit spectral points for three sites
in Euclidean spectral spaces". Run: python3 checks.py  (needs numpy, scipy)

Prices are in the normalisation of the Euclidean-geometry paper: a wire of
length L carrying one bit costs L, a shared bit on sites S costs W(S), the
mean width scaled so a segment's width is its length (half the perimeter for
a planar convex set).
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(0)


def h(x):
    """Binary entropy in bits."""
    if x <= 1e-12 or x >= 1 - 1e-12:
        return 0.0
    return -(x * np.log2(x) + (1 - x) * np.log2(1 - x))


def log2F_W(theta):
    """log2 of the quantum (= support) functional of the W-tensor
    e100+e010+e001 with weights theta: max over p in the simplex of
    sum_i theta_i h(p_i)."""
    best = 0.0
    starts = ([1/3]*3, [.5, .5, 0], [.5, 0, .5], [0, .5, .5], [.6, .2, .2], [.2, .6, .2], [.2, .2, .6])
    for x0 in starts:
        r = minimize(lambda p: -sum(t * h(q) for t, q in zip(theta, p)), x0,
                     bounds=[(0, 1)] * 3,
                     constraints=[{"type": "eq", "fun": lambda p: sum(p) - 1}])
        best = max(best, -r.fun)
    return best


def crofton_weights(ab, bc, ca):
    """theta_a, theta_b, theta_c: share of lines meeting the triangle that isolate each vertex."""
    P = ab + bc + ca
    return [(ab + ca - bc) / P, (ab + bc - ca) / P, (bc + ca - ab) / P], P


def claim2():
    print("Claim 2: W-tensor price, quantum functional with Crofton weights")
    for name, (ab, bc, ca) in {"unit equilateral": (1, 1, 1), "3-4-5": (3, 4, 5), "1, 1, 1.9": (1, 1.9, 1)}.items():
        th, P = crofton_weights(ab, bc, ca)
        price = P / 2 * log2F_W(th)
        print(f"  {name:17s} price {price:.4f}   floor (P/2)h(1/3) {P/2*h(1/3):.4f}   bounds [{max(ab,bc,ca)}, {P/2}]")
    ok = 0
    for _ in range(300):
        X = rng.standard_normal((3, 2))
        ab, bc, ca = (np.linalg.norm(X[i] - X[j]) for i, j in [(0, 1), (1, 2), (2, 0)])
        th, P = crofton_weights(ab, bc, ca)
        price = P / 2 * log2F_W(th)
        ok += max(ab, bc, ca) - 1e-6 <= price <= P / 2 + 1e-6
    print(f"  random triangles inside [longest side, P/2]: {ok}/300")


def competing_candidate():
    print("Competing candidate: per-direction functional, then average over directions")
    tri = np.array([[0, 0], [1, 0], [.5, np.sqrt(3) / 2]])
    phis = (np.arange(360) + .5) * np.pi / 360
    vals = []
    for f in phis:
        g = np.array([np.cos(f), np.sin(f)])
        x = tri @ g
        o = np.argsort(x)
        w = x[o[2]] - x[o[0]]
        th = np.zeros(3)
        th[o[0]] = (x[o[1]] - x[o[0]]) / w
        th[o[2]] = (x[o[2]] - x[o[1]]) / w
        vals.append(w * log2F_W(th))
    print(f"  unit equilateral W-tensor price {np.pi/2*np.mean(vals):.4f} (shared bit 1.5)")


def square_example():
    print("Square example (paper Sec. 1.1): U horizontal wire, V vertical wire, W(S)=2")
    phi = np.linspace(0, np.pi, 200001)[:-1]
    c, s = np.abs(np.cos(phi)), np.abs(np.sin(phi))
    w = c + s
    k = 1 / np.mean(c)
    per_orientation = k * np.mean(w * np.log2(2 ** (c / w) + 2 ** (s / w)))
    two_cuts = 2 * np.log2(3)
    shared = 2 * np.log2(2 ** 0.5 + 2 ** 0.5)
    print(f"  two fixed cuts {two_cuts:.4f} | per orientation then average {per_orientation:.4f} | one shared resolution {shared:.4f}")


def tree_check():
    print("Tree-metric test of Euclidean wire prices")
    print("  unit square four-point sums: 2, 2, 2.828 (two largest unequal: not a tree metric)")
    W_tet = 3 * (np.pi - np.arccos(1 / 3)) / np.pi
    print(f"  regular tetrahedron: W = {W_tet:.4f}; star weights would total {4/(2*W_tet):.4f} (must be 1)")


if __name__ == "__main__":
    claim2()
    competing_candidate()
    square_example()
    tree_check()
