# Signed circuits at one price

**Supervisor verification · queries-dec31 · 31 December 2026.** Lean now proves the signed transfer for every graph in the stated model, including graphs with uniform bounded absolute error on the entire price space. This closes the signed verification gap in the [lift report](2026-12-31-lift-proof.md). I checked the prior evidence at `d122717cd60a60876ae9115766b10a6a2f84394d`.

With $`u=\lfloor n/5\rfloor\ge128`$, $`r=\lceil\log_2(u^5)\rceil`$ and $`b=\lfloor n/(2r)\rfloor`$, the two conclusions involving signed maxima are

```math
 G(n)\ge bT(u),\qquad
 G_{\rm uniform}(n)=G(n).
```

Here $`G_{\rm uniform}`$ allows any finite additive error bound fixed for the graph, uniform over every real price. In fact the **sets of feasible counts** coincide. [SlqSigned.lean](SlqSigned.lean) gives the exact theorem `transfer`, the pointwise graph bound `uniform` and the equivalence `sameCost`. [SlqQuery.lean](SlqQuery.lean) defines the same attained minimum $T$ as in [the sprint](../../../SPRINT.md). The separate [lift theorem](SlqNative.lean) proves $`V(n)\ge bT(u)`$, including the stronger charge on the positive lift alone.

## Model and obligation

The [signed obligation](../../../../../OBLIGATIONS.md) concerns physical binary maxima with arbitrary signed affine reuse. `SlqSigned.Program` describes a topological ordering of such a graph. The initial input is a real linear objective on singles and unordered pairs. Every step keeps all preceding scalars, including the original input, and appends either a signed affine expression or the maximum of two such expressions. Only the latter increments the count. The output is affine in everything available. In a graph with shared wires each node is listed once, and each consumer can read it. Conversely the sequence itself describes an acyclic graph. The formal model uses this ordering directly. It does not parse a separate graph format.

`hullSupport` proves that maximizing over the finite words and maximizing over their convex hull agree at every price. `scan` constructs a graph for a finite maximum, giving existence and attainment for the minimum in `G`. `compress` eliminates arbitrary affine-only wires by substitution at unchanged cost. Unlike an expansion into a tree this operation preserves the common scalar for every preceding maximum.

## Rays and signed cancellation

[SlqGates.lean](SlqGates.lean) converts a binary maximum into a hinge and a signed bypass. The identity $`\max(l,r)=r+[l-r]_+`$ adds one scalar, available to every later wire. For each affine program $f$ this gives **one** homogeneous hinge program $F$ with the same number of gates and

```math
 \forall x,y\ \exists c\ \forall t\text{ sufficiently large},\qquad
 f(tx+y)=tF(x)+c.
```

This is an exact eventual equality over real $t$. Unequal slopes eventually decide a comparison irrespective of intercepts. When slopes agree, take the larger intercept. The threshold and intercept may depend on the ray. For $y=0$, a uniform bound on the error from a support function forces the slopes to agree at each $x$. Otherwise an affine function of $t$ with nonzero slope stays bounded on a half-line. `SlqSupport.removeError` proves this contradiction. `SlqSigned.implement` realizes the homogeneous result with the same physical count. For a bounded price box alone even the constant zero graph has finite error, so the domain matters.

At a base price $x$ of the homogeneous graph write $D$ for the function satisfying $`F(tx+v)=tF(x)+D(v)`$ eventually for every $v$. A strict gate passes its winning derivative by linear substitution. A tie retains **one** hinge. This construction fixes the program computing $D$ before $v$ is supplied.

## A recursive dictionary without a full-rank input convention

[SlqColumns.lean](SlqColumns.lean) verifies the simultaneous count directly by induction. For any homogeneous hinge program on $E$ of cost $N$, it exhibits a subspace $K$ with $`F(x)+F(-x)=0`$ on $K$. For any linear extraction $X$ vanishing there, `dictionary` yields a fixed set of at most $2N$ vectors in the target of $X$. For **each** $x$ the set has a subset $S$ spanning $Xx$ and there is an entire tangent program of cost $m$ satisfying

```math
                       m+|S|\le N.
```

To see the induction, let $g$ be the first gap and $H$ the subspace from the remaining program on $`E\times\mathbb R`$. Take $`K=\{x:g(x)=0,\ (x,0)\in H\}`$. Opposite inputs there reach opposite tail inputs. Since $X$ vanishes on $K$, it factors through

```math
                  x\longmapsto \big(g(x),\ (x,0)\bmod H\big).
```

Extending the factor from its image gives a vector $d$ and a linear map $Y$ annihilating $H$ such that $`Xx=Y(x,0)+g(x)d`$. Hence

```math
 Xx=Y(x,[g(x)]_+)+g(x)
 \begin{cases}
 d-Y(0,1)&g(x)\gt0,\\[0pt]
 d&g(x)\le0.
 \end{cases}
```

Prepend those two candidate vectors to the fixed dictionary for $Y$. A strict gate needs at most one extra vector and no extra comparison in the tangent. A tie needs no extra vector and at most one extra comparison. Duplicated vectors can merge. The argument counts neither edges nor separate output lists.

For the geometric application we can work on redundant matrix coordinates, since [expansion](SlqNative.lean) sends each native word to the symmetric product with singles on the diagonal. For an objective $p$ the condition $`F(p)+F(-p)=0`$ makes all word scores equal. The four-word mixed difference $X$ vanishes on such objectives even when $p$ itself is nonzero. `SlqSupport.kills` makes this precise. Consequently the extraction works without asserting injectivity on redundant prices.

## Restriction and payment

[SlqSupport.lean](SlqSupport.lean) applies [the one-price lemma](SlqStep.lean) after fixing this dictionary. Under $`2N\le u^3`$ it produces one request $a$ and one $z$ with $`\|z\|_1\lt1`$ such that every list spanning $`az^\top`$ costs at least $`T(u)`$. At the [register price](SlqExposure.lean) $p$ scoring $`d(z^\top y-d)`$, where $`d=a^\top x-U`$, the extraction is exactly that matrix. Every word has base score at most zero and every retained word extends to a zero-score winner. Thus $`F(p)=0`$ and the tangent costs at most $`N-T(u)`$.

The tangent computes the entire smaller support. For a retained price $v$ pulled back to the original coordinates, the values at $`tp+v`$ and $`(t+1)p+v`$ both equal the tangent for sufficiently large $t$. A winner at the latter point must have base score zero. If its base score were negative, that same word at the earlier point would beat the optimum. Its projected score attains the tangent, and every retained word scores at most the tangent by extending it to a winner. This two-evaluation argument is `smaller`. It allows ties, varying threshold and arbitrary signed reuse.

`drop` proves the physical cost step, `iterate` takes exactly one child at each step, and `charge` handles the initial large-budget case using $`2b\le u`$ and $`T(u)\le u^2`$. Each new dictionary is fixed before selecting its next request. No sibling costs are added.

## Exact adverse test

[check_signed.py](check_signed.py) uses two bits per bank, five register bits and one spare bit. The test uses all $`16^2`$ queries and four legal perturbations per query. Its graph tests the local identities outside the large-size and storage hypotheses.

One maximum $H$ compares two word scores with distinct mixed coefficients. It feeds 1,022 negative edges into $`[s_w-H]_+`$ and a positive bypass. A balanced reduction takes the maximum of those 1,022 clipped values and adds $H$ back. The graph has 2,044 physical maxima and computes the maximum over all 1,024 words. The test extracts columns before the sweep. In the two anchor branches the columns are the mixed atom of the first word and the negative mixed atom of the second.

| Check | Exact result |
|---|---|
| Price extraction | All 1,024 matrix identities hold, with 495 positive, 510 negative and 19 tied anchor gaps. |
| Reuse the negative-branch column on both signs | All 495 positive cases fail. |
| Correct tangent with shared comparisons | All 2,048 child tests agree with the smaller maximum and with two consecutive evaluations. |
| Discard the second input on equality | All 2,048 tested directions fail. |
| Add word bias $`-w`$ and take the tangent before removing biases | Word zero wins uniquely at every base price. The spare-bit derivative is wrong in all 1,024 cases. |

The biased maximum differs from the exact target by at most 1,023 on the whole price space. Shifting the base by the spare-bit objective makes its homogeneous optimum one. The biased evaluations at scales 2,048 and 2,049 differ by one in every test. The proof of uniform-error removal is independent of these finite tests.

## Replay and attribution

```sh
r=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31
python3 -B "$r/reports/replay_signed.py"
python3 -B "$r/reports/check_signed.py"
```

[replay_signed.py](replay_signed.py) builds the four signed modules together with the fourteen input modules from the [lift replay](replay_lift.py) and [query replay](replay_query.py). It pins the last four lift modules at `9d710c960f9afe4fc45693e4ddd6042a29921233` and the preceding query proof at `009486c3fcd50b7d779f8bcbc55baa76b5d256d7`. The clean build with Lean 4.19.0 and Mathlib used `--trust=0` and warnings as errors. All 97 distinct printed axiom reports used only `propext`, `Classical.choice` and `Quot.sound` or a subset.

The [pre-launch argument](../../../TRANSFER.md) credits RECURSE's exposure, columns and iteration at `be8ae202d2767d403717fbb980b57bfb49e5ab01`. [TRANSFER](../tickets/slq-transfer/transfer.md) at `fd22a0dc285161cc5b7536322fb54bbb0212f3d4` gives the homogeneous graph and global price argument. [CHECK](../tickets/slq-check/review.md) at `bdbe4b7ebf9e985aafd91182e8954164729638d0` independently confirmed the original two transfers, including the signed error model, on the sole source pinned at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The supervisor formalization uses CHECK's pointwise selection and supplies the recursive factorization and two-evaluation proof above. It has no separate independent verdict. The [query attribution](2026-12-31-query-proof.md) to CONSTRUCT, parallel TENSOR, Schönhage, Coppersmith and Lee v2 applies. Priority remains open.

The [verified upper bound](2026-12-31-query-proof.md) refutes the quadratic query target and caps the term $`bT(u)`$ at $`O(n^3/\log^2 n)`$ for each transfer. This is a limit on this lower-bound argument. No graph or lift upper bound follows. Both smaller unrestricted lower targets and a strict saving below $`u^2/\log u`$ remain open. No class claim follows.
