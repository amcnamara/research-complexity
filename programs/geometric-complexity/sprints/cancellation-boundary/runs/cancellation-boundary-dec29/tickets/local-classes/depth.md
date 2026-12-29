# Assignment as an adverse test for signed depth

Consider the Birkhoff polytope $`A_N`$ of $N$ by $N$ permutation matrices. This is a face of the [matching endpoint](fibers.md) on $2N$ rows by forbidding pairs within either side. Every assignment on this face comes from one cover. The ordinary description has $`N^2`$ nonnegativities and the row and column sum equations, by the determinant argument for [the bipartite addition](stretch.md). Its sparse indexed cost is $`O(N^2\log N)`$ bits.

**Claim.** Even here a polynomial comparison budget requires maximum depth $\Omega(\log\log N)$ for exact support on all real inputs. At fixed depth $d\ge1$ the path construction forces $`\exp(\Omega_d(N^{1/(2^d-1)}\log N))`$ comparisons. The same conclusions hold on the complete perfect matching polytope $`M_N`$ for even $N$. In the latter case the depth bound also holds for the support of **any** $Q$ such that $`M_N+Q=R`$ with a polynomial lift of $R$.

## Model and descent

Use the [FACE restriction argument](../face-transfer/directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859`. See also the stronger [projected correlation bound](../face-transfer/projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. Here the target itself can have a small ordinary description. This distinction matters when trying to deduce a depth bound **from** such a description.

Take a finite acyclic computation with arbitrary signed real affine gates, constants, fan-out and finite nonempty maxima, exact on the whole real input space. Depth counts the most maximum gates on a path, including paths from constants. Charge $`B=\sum_g\binom{f_g}{2}`$ comparisons over physical maximum gates of arities $`f_g`$, counting all input slots. A polynomial count of slots suffices for polynomial $B$. A ReLU uses one comparison.

Write $`h_C(x)=\max_{p\in C}p\cdot x`$ for a nonempty polytope's support and $`F_C(u)`$ for the entire maximizing face. For a linear map $\pi$, the right derivative at $u$ along $`\pi^\top x`$ is

```math
 D h_C(u;\pi^\top x)=h_{\pi F_C(u)}(x).
```

For fixed $x$, the finitely many vertex forms with strictly smaller base value lose for all sufficiently small positive steps. Take the largest directional slope of **all** base winners. At every gate the restriction to this ray is affine near the base on its positive side, by induction. Thus the network for the derivative drops affine biases and keeps all winning slots at each maximum. Slot selection depends only on $u$, so reuse, comparison count and depth are preserved or reduced. First take this derivative at zero with identity map. Homogeneity of the support gives a homogeneous computation of the same function, even if affine offsets hid some of the initial comparisons.

Suppose $C$ has a family of more than $B$ exposed faces, with direction spaces $V$ meeting pairwise only at zero. Each face admits a linear projection onto the same smaller target $C'$. The projections may differ. There are two cases.

* For a computation of $`h_C`$, use the following step on that computation.
* For $C+Q=R$ with a computation of $`h_Q`$ and a lift of $R$ of $`r_+`$ inequalities, use it on the computation of $`h_Q`$. All sets in the equality are nonempty polytopes. Equations are free and unbounded lifts are allowed.

List every nonzero difference of two input slopes at a maximum with no maximum ancestor. These slopes are linear forms on the current inputs. There are at most $B$ differences up to sign. A difference belongs to at most one $V$. Choose a face whose $V$ misses the whole list. The exposing normals for exactly that face contain a relatively open nonempty set in $`V^\perp`$, by strict inequalities against every outside vertex. No listed difference vanishes identically there as a functional on normals. Avoid the finite union of its zero hyperplanes. At the chosen normal $u$ every first maximum can have ties only between identical input forms.

Now take the derivative with this face's projection. Every first maximum reduces to a linear form. This drops depth by at least one whenever depth was positive. For example, any longest remaining chain of maxima in the old graph could have been preceded by a first maximum unless it already included one. The derivative computation only uses old dependencies. In the second case use

```math
 C'+\pi F_Q(u)=\pi F_R(u).
```

The unchanged lift with one new output equality exposing $`F_R(u)`$, followed by projection, still costs at most $`r_+`$. Iterating even after reaching zero depth is harmless. At depth zero a linear support forces a singleton by testing both signs of each coordinate. So in the first case the terminal target must be a singleton. In the second case its ordinary extension complexity must be at most $`r_+`$, since the last added summand is a point.

All normals here are existential. In these binary graph faces there is also a short integer choice. For dimension of the ambient coordinates $D$, solve for a basis of $`V^\perp`$ using independent vertex differences with entries $0,\pm1$. Clearing minors gives integral vectors with $O(D\log(2D))$ bits per entry by determinant expansion. Some combination with coefficients in $0,\ldots,B$ avoids all listed hyperplanes, since each proper linear equation removes at most one grid slice by solving for a variable with nonzero coefficient. Add a sufficiently large integer multiple of the zero/negative-one forbidden-edge mask. Its gap off the face is at least one, so any multiple larger than the sum of absolute values of the perturbation entries suffices. Among $B+1$ consecutive choices at most $B$ reintroduce ties. This uses $O(D\log(2D)+\log(2+B))$ bits per coordinate. It implies no bound on a permissible derivative step for arbitrary real network parameters.

## Complete sections

For $`A_N`$ use $\ell$ endpoints per side and $`h=\ell^2`$ pairs between them. For $`M_N`$ use even $\ell$ endpoints and $h=\binom{\ell}{2}$ unordered pairs. Take [the odd paths](stretch.md#odd-paths-for-complete-matching) with $k$ center pools. The required capacities are respectively

```math
 N\ge\ell+k\ell^2,\qquad N\ge\ell+2k\binom{\ell}{2}.
```

For assignment every center is on the right and every spare on the left. Match unused vertices by fixed pairs. The last-edge indicators recover the full smaller assignment or matching. Each has one alternating continuation. Thus all ties transfer, even if the face is reached through further restrictions from the original host. The reverse scan on the private rows from the last spare to the first applies unchanged. Its successive partial sums identify the permutation and every shift on any changing pair. This gives $`k!h^k`$ spaces meeting pairwise only at zero.

For any $d$ rounds satisfying the capacities and $`B\lt k!h^k`$ each time, descent applies. A polynomial budget $`B\le N^a`$ allows the same $`k=\lceil(a+2)\log_2 N\rceil+2`$ throughout by $`k!\ge 2^{k-1}`$. At current order $t$ take the largest even $\ell\le\sqrt{t/(2k)}$. While this square root is at least four, both capacities hold and $\ell\ge\sqrt{t/(8k)}$. After $i$ rounds the order is at least $`N^{2^{-i}}/(8k)`$ by induction. Through $`\lfloor(\log_2\log_2 N)/2\rfloor`$ rounds these orders grow faster than $\log N$ and all steps are valid for large $N$. Neither terminal target is a point. For $`M_N`$ the final ordinary cost exceeds any fixed polynomial in the original order by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369#page=3). This proves the depth assertions.

For fixed $d$ and direct support start from final order four. Iterating the sufficient capacity $`2k\ell^2`$ backwards $d$ times gives order $`(2k)^{2^d-1}4^{2^d}`$. Take $`k=\lfloor c_d N^{1/(2^d-1)}\rfloor`$ for a sufficiently small positive constant. Pad the first step to $N$. Then $B\ge k!$, as claimed.

## Failure of the proposed implication

Add $`0\times A_N`$ to both sides of the trivial pair for a segment in separate coordinates. The resulting equality is

```math
 [0,1]\times\{0\}+\{0\}\times A_N=[0,1]\times A_N.
```

Both sides used to compute the support difference have polynomial ordinary descriptions. Their supports each contain $`h_{A_N}`$ by setting the extra score to zero. Hence neither admits bounded maximum depth at polynomial comparison budget. The support difference and every target tie are unchanged. A common addition to a more complicated target can use these same extra coordinates if extra ambient directions are permitted. The standalone assignment obstruction needs no such permission. It is within the original matching face, and passes through any invertible change of output coordinates, including XOR with singles, by transposing the change on inputs.

Thus polynomial ordinary lift size does not imply bounded signed maximum depth at polynomial comparison budget, even on a matching control. This refutes an implication about a **given** lift output. It leaves open what a redesigned pair for a given target might do. A depth lower bound on both given supports alone need not survive common cancellation.

[Safran, Theorem 1.1](https://arxiv.org/pdf/2601.01417#page=5) studies the maximum of the inputs in ReLU networks, a different target and size question. [Kolman, Koreček and Tiwary, v1, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) concerns polynomial size without a constant-depth guarantee. No external signed upper bound is needed here. No assertion is made for finite inputs, approximations or unrestricted virtual cost.

## Reproduction

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/assignment.py`. The [check](assignment.py) exhausts all $720$ permutations at $N=6,\ell=2,k=1$. A mask perturbed away from three competing slopes leaves the selected two permutations tied. All $81$ ternary secondary score vectors on the smaller square preserve exactly the predicted winners. It also checks the private reverse scan on $384$ placements at $(\ell,k)=(2,3)$ and $162$ at $(3,2)$. [Layers.lean](Layers.lean) addresses the same algebra and list argument as in the [path tests](stretch.md#tests-and-boundaries). No circuit lower bound was inferred by sampling.
