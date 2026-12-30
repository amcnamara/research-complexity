# Where the factor four goes

The [prefix argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` supplies the proposed face count. This comparison takes that count as input. **The leading coefficient depends on what we keep from the conversion.** With elementary face counting, its published size inequality gives one quarter of the direct lower bound. Keeping just the positive side gives half. Keeping the two defining rows of each maxout unit recovers the entire leading coefficient by an extra counting argument below.

Write $N(P)$ for nonempty faces including the whole nonempty polytope, $D$ for ambient dimension and $L=\log_2 N(P)$. Count $G$ physical binary maxima in one acyclic scalar graph. Allow arbitrary signed real affine gates, sharing, bypasses and depth. The output approximates $h_P$ with bounded absolute error on **all** real prices. For the correlation application put $D=n(n+1)/2$, $t=\lfloor n/2\rfloor$ and $m=n-t$. The input estimate $L\ge t\log_2(m!)$ gives the following lower bounds on $G$, with coefficients measured against $n^2\log_2 n$ up to $o(1)$.

| Information used | Consequence | Coefficient |
|---|---|---|
| Hertrich–Loho, Theorem 4.1 and face counting | $L\le 4(G+1)$ | $1/16$ |
| Their positive network and ordinary inequality count | $L\le 2(G+1)$ | $1/8$ |
| Keep which rows are tight at actual evaluations | $L\le G\log_2 3$ | $1/(4\log_2 3)$ |
| Also use the rank in price space | $N(P)\le\sum_{j=0}^{\min(D,G)}\binom Gj 2^{G-j}$ | $1/4$ |

The [dimension-sensitive comparison](lifts.md) improves both size-only entries using the upper bound theorem. The last two lines are deductions. The last line sharpens the finite right side of (4) in the prefix argument by omitting bits for selected ties. Its leading coefficient agrees with that argument. No priority or independent verdict is claimed.

## The published bounds and their units

Use [Hertrich and Loho, arXiv v4, 28 May 2026, `2–4](https://arxiv.org/pdf/2411.03006v4#page=6) for numbering ([journal record](https://doi.org/10.1137/25M180130X), program V1). Their size counts maxout units including the output, with a directed acyclic graph, arbitrary real weights and no biases. The network complexity $\mathrm{nnc}(P)$ uses rank two and exact support. The virtual complexity $\mathrm{vxc}(P)$ minimizes $\mathrm{xc}(R)+\mathrm{xc}(Q)$ over $P+Q=R$. Wires, weights and their bit lengths are outside these counts.

For each fixed $w$, divide every signal at $\lambda w$ by $\lambda$ and let $\lambda\to+\infty$. Induction removes biases and the absolute error tends to zero after division. This adds the bounded-error case to the exact setting of Remark 2.1. A bounded box gives no such limit. Inline linear expressions between maxima, leaving earlier max values as shared variables. One final max of two identical linear forms accommodates a free linear readout, so $\mathrm{nnc}(P)\le G+1$.

For any $P+Q=R$, a maximizing face of $R$ determines that of $P$ by [Fukuda, Proposition 2.1](https://www.cs.mcgill.ca/~fukuda/download/paper/minksum031007jsc.pdf#page=5). Indeed if two prices expose the same sum face, add any two optimizers at the first price. Their sum maximizes the second, forcing both summands to maximize it. Reverse the prices for equality. Selecting one price per face of $P$ therefore injects its faces into those of $R$.

Pull back **all** maximizers under an affine surjection from a polyhedron to $R$. This gives distinct exposed faces upstairs, since their images recover the chosen faces. In a description with $b$ inequalities plus equations, the inequalities tight at a relative interior point specify its minimal face. To see this, a segment from any point satisfying those equalities to the chosen point extends a little past it while retaining feasibility. This proves $L\le b$ even for unbounded fibers. No vertex of the lift is required. The lift $[0,1]\times\mathbb R$ projecting onto its first coordinate has no vertices at all. Compare the facet preimage in [Grande, Padrol and Sanyal, v2, Lemma 2.1 and Corollary 2.2](https://arxiv.org/pdf/1601.02416v2#page=4), which bound extension costs along a face inclusion.

Thus $L\le\mathrm{vxc}(P)$ and [Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) gives the first line. But Proposition 4.2 makes **two** monotone networks of the original size. Each computes a support function by linear combination with nonnegative coefficients and maximization. Write the positive one as $h_R$, the other as $h_Q$. Then $R=P+Q$ by support equality. [Propositions 3.3 and 3.5](https://arxiv.org/pdf/2411.03006v4#page=9) give two inequalities per unit for the positive epigraph and equality of epigraph and polytope extension complexities for $\dim R\ge1$. A point $R$ makes $L=0$. This gives the second line. Lemma 4.4 states the sum-face identity. Neither an assumption on the cost of $Q$ nor a reverse simulation of arbitrary lifts is used.

## Recovering the direct coefficient inside the conversion

Here is a version of the weight shift in Proposition 4.2, equation (3), retaining a linear output. Process each of the $G$ units once in topological order. After substitution its two arguments are linear forms $a,b$ in raw inputs and earlier shifted units. Add the same linear form $c$ to each argument, choosing its coefficients large enough to make both forms coefficientwise nonnegative, and replace the old value everywhere downstream by $z-c$, where

```math
 z=\max(a+c,b+c).
```

This leaves the comparison unchanged. Split the final linear readout into the difference of two nonnegative linear combinations $g-h$. They are supports $h_R,h_Q$ as above. Only $G$ units are needed for this description with free readout.

Take the epigraph rows $z\ge a+c$ and $z\ge b+c$ at each unit. At the actual evaluation at least one row per unit is tight. If two prices have identical tight sets, join their evaluation points in the space of prices and all shifted signals. The line segment extends a little past each endpoint with every strict row still strict and every tight row still tight. At every unit at least one equality still holds, so these extended points are still evaluations by induction. The linear readout $g$ therefore agrees with $h_R$ throughout this extended segment of prices. For any maximizer $r$ at one endpoint, the gap $g(w)-w\cdot r$ is affine and nonnegative along the extended segment with an interior zero. It vanishes at the other endpoint. Interchange endpoints and apply sum-face recovery. Thus a tight set determines the entire target face. This proves the ternary line, including hidden comparisons unused by the final readout.

Always choose the first branch on a tie. Given this binary record, forward substitution gives a fixed list of $G$ linear comparison rows in the $D$ prices. Let $J$ index a basis of the rows vanishing at the price. Store only $J$ and the binary choices **outside** $J$. The omitted choices are first branches, so the decoder recovers the whole binary record and all rows. A row vanishes exactly when it lies in the span of the rows indexed by $J$. One inclusion is the basis property, the other is evaluation at the same price. Thus the code recovers the whole tight set. A basis of size $j$ costs one subset of size $j$ and $G-j$ binary choices. This proves the last line, even on lower-dimensional cones, with zero rows and coincident comparisons.

For $G\le n^2\log_2 n$ the logarithm of the last bound is at most $G+O(D\log\log n)$ by $\sum_{j=0}^D\binom Gj\le(eG/D)^D$ for $D\le G$, or by $2^G$ for the sum when $G\lt D$. Larger $G$ already suffices. Stirling's estimate gives the coefficient in the table.

**Failure tests.** For $h_{[0,1]}(w)=\max(w,0)$, prices zero and one have the same first-branch choice and different maximizing faces. Repeating this comparison any number of times gives arbitrarily many ties at zero but row rank one. [Masden, v1, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) distinguish sign encoding for ReLU cells from a codimension formula under genericity and supertransversality. Counting zeros as independent constraints here would fail. A general positive lift also has no promised pairs of tight alternatives at each evaluation. Consequently the final two lines need the network structure. The direct constant does not follow by substituting the size bound of Theorem 4.1 alone.
