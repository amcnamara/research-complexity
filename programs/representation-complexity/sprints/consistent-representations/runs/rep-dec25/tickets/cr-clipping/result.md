# Which parity bounds survive clipping?

SYNTH · `cr-clipping` · `reuse` · 26 December 2026 UTC · candidate results and failed transfers

**Keep the full outside mass in the unrestricted list proof.** All strict quadratic events obeying the proposed product bound would be equivalent to clipping on both sides. The separate single-parity estimates and the full-outside inequality do not by themselves give that conclusion. I obtained a transfer with a quantitative restriction on outside hits, two exact cases with cross interactions and three obstructions to a general proof. The exact general strict-event question is open in this return. Neither the abstract test table nor the cut example below is a counterexample to that global claim.

## One score, three different tests

Let $C$ prescribe a parity in each of $m$ disjoint blocks of lengths $`r_i`$ on the sign cube. Empty products are one. Write $`g=2{\bf1}_C-1`$, $`B_r=\binom r{\lfloor r/2\rfloor}`$, $`b_r=2^{-r}B_r`$ and $`B=\prod_i B_{r_i}`$. For arbitrary real quadratics $p$ on all spins allow all cross terms, fields and constants. For $`f=e^p`$ and $`t\gt0`$ compare

```math
 \begin{aligned}
 E(p)&=\sum_x g(x){\bf1}_{p(x)\gt0},\\[0pt]
 T(f,t)&=\sum_x g(x)\min(f(x),t),\\[0pt]
 F(f,t)&=\sum_{x\in C}\min(f(x),t)-\sum_{x\notin C} f(x).
 \end{aligned}
```

The universal claims $`E(p)\le B`$ and $`T(f,t)\le Bt`$ are equivalent. Indeed integrate $`E(p-\log s)`$ over $`0\lt s\lt t`$ to get $`T(f,t)`$. Conversely subtract a small constant to make every tie strictly negative, keeping all positive values positive. For the shifted score $q$ let $`f=e^{\lambda q}`$, $`t=1`$, and take $`\lambda\to+\infty`$. The clipped values converge to the desired indicators. Ties left at zero would spoil that direction.

The full comparison has

```math
 F(f,t)=T(f,t)-\sum_{x\notin C}(f(x)-t)_+ .
```

A positive outside score can make the subtracted term diverge under the same limit. The [proved exponential estimate (11)](../cr-two-marks/product.md) at `6c8cbb8285bd7143e23ab6545c28192e712507d1` bounds $F$. The [independent review](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` covers that statement and its application to two tilts. Its verdict does not extend to $E$ or $T$. For a single block the voting polynomial theorem gives $E$, hence all three. For separate scores added across blocks the [prefix argument](../cr-two-marks/rectangles.md) gives the two-block product, and it iterates by treating the conjunction so far as the next desired event.

## What passed and what failed

| Test | Consequence |
|---|---|
| [Outside hits](sections.md#a-transfer-at-arbitrary-interactions), `3dcacc4b6156fd1a737944a4a4af3c89b06cd3a3` | With $m$ fixed, equal lengths $n$ and at most $`2^{(1-\delta)mn}`$ positive words outside $C$, the event excess is at most $`(\delta^{-m/2}+o(1))B`$ for fixed $`0\lt\delta\le1`$. Subexponentially many permit $`(1+o(1))B`$. Zero permits $B$ exactly. |
| [Two triples](triples.md), `849d6e8199f0d079898d37f80c03aadee5be7036` | All real quadratic scores obey the sharp strict bound for two blocks of lengths three or four. Signed coordinate identifications supply the missing diagonal tests. |
| [Four-row reflection](reflection.md), `6b007449e53089e6db21c73b23fd67753ad8b046` | A block of length three or four against any single count obeys the sharp strict bound. The quadratic may distinguish every spin in the short block and need not have convex superlevel sets. |
| [One fixed witness space](spaces.md), `f9634501a19863e23ce965fc3ba94a17b3c778e9` | At two blocks of nine even an arbitrary fixed space whose squares annihilate all signed quadratic tests loses at least 16,128 coordinates. The product permits only 15,876. The order of the unavoidable loss for fixed $m$ equal blocks is the one-block order. |
| [Replacing the two indicators](reflection.md#why-the-pairing-step-still-needs-care) | On two triples the square of the strict excess is nine while the signed sum from thresholding paired score sums is $`-21`$. |
| [Charging every cut separately](sections.md#why-a-product-estimate-on-each-cut-fails) | Even for a quadratic unchanged by the flip, one cut can exceed the proposed local product by a factor of order $`\sqrt d`$ at half-length $d$. The first displayed failure is 40 against 36. |
| [Abstract test table](sections.md#a-table-separating-the-inequalities-alone) | A table on two triples passes every coordinate-face single-parity bound and the full bound at all scales. It gives $`E=10`$ and $`T=299/32`$ at unit cap after rescaling, both above nine. A signed identification proves it cannot be a quadratic threshold. |

The first obstruction concerns a specific dimension argument. The other two concern the pairing and its local product. A proof of the exact unrestricted threshold statement must address dense outside hits, and could use a score-dependent certificate or an estimate combining different cuts. The [quarter-mass proof](../cr-four-marks/quarter.md) at `7130a9f469c0eea16bf9a34d2cc3aff63afe410c` also keeps the full comparison mass. Its different coefficient and ignored cells are outside these strict tests.

## Consequence for the same prechosen list

Suppose $P$ is uniform within each cell, all $m$ blocks have positive length $n$, and $`P(C)=\rho\gt0`$. One label from a prechosen list selects a normalized law on all visible signs. There are no extra sites or free shared choices. Write $`f_\ell=w_\ell q_\ell`$ for its already weighted terms, $`Q=\sum_{\ell=1}^K f_\ell`$, $`t=2^m\rho\,2^{-mn}`$ for the target atom on $C$, and require $`\mathrm{TV}(P,Q)\le\epsilon`$ on the entire word. Suppose $`F(f_\ell,t)\le D_\ell t`$. Then

```math
 \begin{aligned}
 \rho-\epsilon
 &\le \sum_{x\in C}\min(P(x),Q(x))
 \le \sum_\ell\sum_{x\in C}\min(f_\ell(x),t) \\[0pt]
 &\le Q(C^c)+t\sum_\ell D_\ell
 \le 1-\rho+\epsilon+t\sum_\ell D_\ell .
 \end{aligned}
```

This uses subadditivity of the cap and a single whole-law TV guarantee. It never conditions an error guarantee on a label or on a count.

* **Visible quadratic exponentials.** Use $`D_\ell=B_n^m`$ without any hit restriction. Each label may use a new graph, arbitrary strengths and cross interactions. Zero weights are trivial and limits follow by continuity. For two tilts with $`P=4^{-n}(1+X/2)(1+Y/2)`$ on two blocks, $X,Y$ their parities, take the positive-positive cell. With $`\rho=9/16`$ and $`\epsilon=1/100`$, this gives $`K\ge7/(150b_n^2)`$. The [one-list upper bound](../cr-two-marks/counts.md#one-list-of-linear-size) at `332d02e3e0857b3c96ee097344009e6690e6cab2` gives order $n$. This is DEPEND's result. Applying a single parity after fixing the other gives only the square-root order lower bound. The resulting fixed-address lower bounds have leading terms $`\log_2 n`$ and $`(\log_2 n)/2`$, respectively.
* **A restricted extension.** Also allow any nonnegative nondecreasing function of a quadratic score, normalized to a law, if each strict superlevel set with **positive** signed excess has at most $`2^{(1-\delta)mn}`$ outside hits for some fixed $`0\lt\delta\le1`$ common to the list. On a finite cube every such superlevel set is a strict score threshold, including by shifting a weak cutoff. Scaling by the actual weight preserves the property. Apply [the uniform finite estimate (2)](sections.md#a-transfer-at-arbitrary-interactions) at each level, using zero as an upper bound for nonpositive excesses. Integration gives $`T(f_\ell,t)\le(\delta^{-m/2}+o(1))B_n^m t`$, hence the same bound for $F$. The error term is uniform over the list by using the common upper bound on the number of hits in the choice of restriction length. Ordinary exponentials may still appear unrestricted by the previous bullet.

For fixed $m$, fixed $`\epsilon\gt0`$ and $`\rho\ge1/2+\epsilon+\gamma`$ with fixed $`\gamma\gt0`$, even this combined class costs $`\Theta(n^{m/2})`$ labels. For the upper bound retain a box of count tuples within $`c\sqrt n`$ of their respective fair means. The target density relative to fair signs is at most $`2^m`$, so Chebyshev and a union bound give omitted mass at most $`2^m m/(4c^2)`$. Take $c$ large enough for strict slack, then renormalize the retained tuple weights. Each tuple is uniform conditionally and is one strict threshold of a negative squared count penalty with a positive offset below one. It lies wholly in one cell. Thus all its positive-excess levels have zero outside hits. Tuples in other cells only give nonpositive levels. For pure exponentials approximate the same tuples by finite penalties using the TV slack. In both constructions charge one global list including the entire tuple. The price concerns representation, with no sampling, learning, normalization-time or precision guarantee.

An unrestricted threshold theorem would remove the hit restriction for arbitrary monotone score functions. No such removal is claimed. The proof of linear cost for the original two tilts does not depend on that step.

## Sources and verification

[Source comparison](sources.md) records editions, the nearest hypotheses and gaps in coverage. These results address the [reuse obligation](../../../../../../OBLIGATIONS.md) only. The general price for arbitrary correlated collective levels remains open.

[Hall.lean](Hall.lean) checks the grid count. [Slices.lean](Slices.lean) checks the support dimension and slice averaging implications. Both were replayed on Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `--trust=0 -DwarningAsError=true` and printed only the standard three axioms or subsets. The prior [list calculation](../cr-pairing/ListCost.lean) at `09fde994960c93b9bfe8888aea7bf45c229b7566` takes the full cap premise for the two tilts. The new reductions and extension above are hand proofs. For exact controls run [triples.py](triples.py), [reflection.py](reflection.py) and [table.py](table.py) using `python3 -B -W error`. See [pinned replay](triples.md#checks) for the Lean commands.
