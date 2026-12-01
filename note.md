# Explicit spectral points for three sites in Euclidean spectral spaces

Jakob, 1 December 2026

A short note asking whether the following is known, and whether the prediction in Claim 2 is right.

## Setting

[Euclidean geometry in the asymptotic spectrum of tensors](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) (OpenAI, 24 Nov 2026) prices a tensor whose legs are placed at points of a metric space. On a finite set S of sites, every price has the form H(T) = δ(S)·log₂ F_S(T), where F_S is a spectral point on |S|-party tensors (Sec. 2.2). In a Euclidean spectral space, δ(S) = W(S), the Gaussian mean width normalised so that a segment's width is its length (Thm 1.1, Thm 5.3). So:

- a binary wire between u and v costs ‖u − v‖;
- a shared q-valued label on S costs W(S)·log₂ q, which is half the perimeter for three sites.

The paper proves that such spaces exist non-constructively, by limits of prices on high-dimensional flats and closure of the spectrum (Thm 6.1). As far as we read (Secs. 1–6), it gives no explicit formula for F_S. The only explicit spectral points it names are flattening ranks.

## Claim 1: three sites have an explicit candidate

Let S = {a, b, c} have perimeter P, and set

θ_a = (d(a,b) + d(a,c) − d(b,c)) / P, and cyclically.

The weights are non-negative and sum to 1. By Crofton, θ_a is the share of random lines meeting the triangle that separate a from the other two. Let F^θ be the Christandl–Vrana–Zuiddam quantum functional with these weights ([arXiv 1709.07851](https://arxiv.org/abs/1709.07851)). Then W(S)·log₂ F^θ matches the paper on its two basic families:

- **Wire ab:** F^θ = 2^(θ_a+θ_b) = 2^(2d(a,b)/P), so the price is d(a,b).
- **Shared label:** F^θ(Δ_S(q)) = q, so the price is W(S)·log₂ q.

Among quantum functionals these are the only weights that give every wire its length: three equations in three unknowns. We have not shown that the paper's F_S on three sites is a quantum functional. It need only agree with this one on wires and labels.

## Claim 2: a checkable prediction for the W-tensor

If the paper's F_S on three sites is the functional of Claim 1, then the W-tensor e₁₀₀ + e₀₁₀ + e₀₀₁ placed on the triangle costs

H(W) = (P/2) · max over p₁+p₂+p₃=1 of Σ θ_i h(p_i),

where h is the binary entropy. W is oblique, so its upper and lower functionals agree (1709.07851, Thm 2.19).

- **Unit equilateral triangle:** H(W) = 1.5·h(1/3) ≈ 1.377. This is the floor. Every spectral point is at least the asymptotic subrank (1709.07851, Prop. 1.6), and W's asymptotic subrank is 2^h(1/3) ([arXiv 1905.03148](https://arxiv.org/abs/1905.03148), §1.4.4, citing CVZ18). So the prediction says the paper's point attains W's subrank there.
- **Any other triangle:** strictly above the floor. Examples: sides 3, 4, 5 give 5.593 (floor 5.51); sides 1, 1, 1.9 give 1.912.
- **Automatic consistency:** W restricts to a wire on any two of its sites, and it is a degeneration of a shared bit. So any valid price lies between the longest side and P/2. Our formula did so on 300 random triangles.

**What would refute it:** any computation in the paper's spaces giving the equilateral W-tensor a price above 1.377. A price below is impossible.

**A competing candidate gives the opposite answer.** Instead of averaging the weights, take for each direction g the quantum functional of the nested weights given by parallel slices along g, weighted by the width w_g. Then average its logarithm over g. In every direction the W-tensor's middle site gets weight 0, so H(W) = P/2, the price of a shared bit, on every triangle (1.5 on the unit equilateral triangle). Made additive by summing over indecomposable direct summands, this candidate also matches wires, labels and the paper's Sec. 1.1 square (3.000). Whether it is monotone and multiplicative is open. So the two candidates sit at the two ends of the allowed interval [1.377, 1.5], and the paper's actual value would decide between them.

## Claim 3: four or more sites need new points

A spectral point built from one set of cut weights prices wires by a cut metric with nested support. That covers a singleton quantum functional, or a laminar functional as in [arXiv 2604.18283](https://arxiv.org/abs/2604.18283). A cut metric with nested support is a tree metric, and its weights must sum to 1.

- **Unit square:** the four-point sums are 2, 2 and 2√2, so the Euclidean metric is not a tree metric. No such functional reproduces the paper's wire prices.
- **Regular tetrahedron:** the metric is a star, but the weights would have to total 4 × 0.274 = 1.096.

So for |S| ≥ 4 the paper's F_S lies outside these families. The natural isotropic candidate, a single state maximising the cut entropies averaged over all hyperplanes, is a lower quantum functional with non-laminar weights. By 2604.18283, Thm 3.14, it is not a universal spectral point. In the paper's square example (Sec. 1.1), resolving the two summands separately per direction and then averaging gives a price of 3.042 for U⊕V. One resolution shared across directions gives the additive 3.000.

## Questions for the reader

1. Is Claim 1 known, or stated in the paper's later sections (Sec. 7 onward), which we did not read?
2. On three sites, is F_S forced to be a quantum functional? Equivalently: is the equilateral W-tensor price 1.377, or could it be higher?
3. Is there a known explicit spectral point on four or more parties whose wire prices are Euclidean (non-tree)?
4. Is a functional of the form "share only the choice between direct summands across directions, resolve each direction laminarly" known, or known to fail?

Background: these claims came out of a conceptual process framework, in which structures are formed by oriented breaks whose aligned cuts nest, and joining is one event. They are stated here in standard terms only. Everything labelled as proved above is elementary. Nothing here has been checked by a specialist. The numbers can be reproduced with `code/checks.py`.
