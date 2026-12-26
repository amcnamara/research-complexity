# A sharp limit on separately charging the coupled interpolation

**Result.** At $`m=n^2`$ the least log budget for the method below is
```math
\Theta\left(\frac{n\log\log n}{\log n}\right).
```
In particular the order in [Tripodo, Hexagon v1, Theorem 7 and §7](https://hexagonmath.org/pdf/2611.01187v1#page=8) is sharp for this way of charging residuals. The result allows different block sizes at different nodes, arbitrary signed mask choices and even optimal collision expansions after fixing the groups. It concerns the cost **before combining different groupings and recursive branches**. It gives no superpolynomial lower bound on unrestricted plain identities at this ratio.

## The accounting rule

Work on the [full Boolean board](pullback.md#experiment) using only empty rows and same-hole pairs. At a node with $M$ rows and $h$ holes, $`M\gt h`$, choose $`1\le b\le h`$ holes to delete. On these $b$ holes write
```math
1=R+\sum_\alpha c_\alpha E_{S_\alpha}. \qquad (3)
```
A mask requires its set of rows to be empty **on these holes only**. Repeated sets, either sign and the empty set are allowed. Charge the following objects separately.

* Decompose $R$ into functions of the activity of at most $2b$ disjoint row groups per function on the deleted holes, possibly requiring additional disjoint groups inactive. The groups may vary. Each function vanishes when at most $b$ of its groups are active. Pay the sum $P$ of the masses of their collision expansions, including all multipliers. A coefficient on a function is included in its mass. Arbitrary refinements are allowed. Absolute convergence suffices for an infinite decomposition.
* For an ordinary branch, use a certificate on $`M_\alpha`$ of the masked rows and the $h-b$ remaining holes, where $`h-b\lt M_\alpha\le |S_\alpha|`$. At zero holes use cost one on any nonempty set of rows. Multiply by the mask. Every collision is still genuine, and each empty row used now has all its entries zero. Pay $`|c_\alpha| C_\alpha`$ for child budget $`C_\alpha`$.
* Allow fallback branches to use the current board at total absolute mask weight $`U\lt1`$. The budget charged at this node is at least
```math
C=\frac{P+\sum_{\text{ordinary }\alpha}|c_\alpha| C_\alpha}{1-U}. \qquad (4)
```
Indeed the sum of fallback masks with their coefficients has ordinary literal mass at most $U$. The geometric series in this sum absorbs fallback exactly. Products preserve legal sources or vanish. As there are finitely many cubes, an absolutely convergent series of coefficients gives a finite identity after consolidation. We study the displayed budget regardless of savings after consolidation.

Rows may be ignored for free. At positive $h$ the method may finish with any plain identity on a retained board with between $h+1$ and $2h$ rows, charging its actual mass. This includes the one-surplus terminal used in §7. Split only finitely many times along a branch, since holes decrease. One can use finitely many mask branches after combining identical masks of each type and keeping a cheapest eligible child. The lower bound also works with countable branches by the same weighted average.

In Tripodo's proof, condition on the prefix and $2b$ bins in the coupling of Lemma 18. An active prefix makes both interpolants zero. Otherwise their difference depends only on bin activity. At most $b$ active bins make this difference zero by exact interpolation. Thus the above rule applies **even if all terms for each fixed labelling are combined before pricing**. In the subsequent first-active-bin partition the same condition holds. The independent row samples at the interpolation nodes give the masks of (3). Small samples are the fallback in (4).

## The price of a step

Every budget is at least one by pointwise evaluation. On the all-ones board every ordinary mask vanishes. The residual there has absolute value at least $1-U$. When $`b\ge2`$, the [projected cube and discrete extrapolation bound](masks.md#what-it-costs-to-repair-a-discrepancy-on-a-few-groups) gives
```math
P\ge (1-U)e^{b/4},\qquad \log C\ge b/4 . \qquad (5)
```
In the other direction, evaluate (3) on a board in which each deleted hole receives exactly one mark in an independent uniform row. Repetitions are allowed in this experiment. There are at most $b$ active rows and no collision. Hence $R$ vanishes. The mask expectation is $`(1-|S_\alpha|/M)^b`$. Taking absolute values, subtracting at most $U$ for fallback and using the child row count gives
```math
1\le\sum_{\text{ordinary }\alpha}\frac{|c_\alpha|}{1-U}\exp(-bM_\alpha/M).
```
Consequently there is a positive-weight ordinary branch with
```math
\log C\ge\log C_\alpha + b M_\alpha/M . \qquad (6)
```
Otherwise the ordinary cost alone in (4) would exceed $C$. This comparison does not assume a common cutoff or uniform mask sizes. It is the point where discarding a small probability without a paid fallback would break the argument.

## Following one costly branch

Write $B$ for the log budget at the root, $X=1+B$, and $`L=\log(2m/n)`$. Follow (6). Each deleted block has $`b_i\le4X`$, including singletons. A terminal board on $h$ holes has $`h\le54 X`$ by [Tripodo Theorem 1](https://hexagonmath.org/pdf/2611.01187v1#page=1), which gives log mass at least $0.149h-8$ there. This is the external lower-bound premise for allowing arbitrary small-ratio terminals.

If $`X\ge n/108`$ we already have the order needed. Otherwise at least half the holes must be removed. Stop just after crossing that threshold. Put $`H=\sum b_i\ge n/2`$ on this prefix and $`r_i=M_i'/M_i`$ for its child-to-parent row ratios. The last child has more than $`n/2-4X\gt n/3`$ rows. Thus
```math
\sum_i\log(1/r_i)\le\log(3m/n)\le 2L,\qquad\space
\sum_i b_i\log(1/r_i)\le8XL.
```
Free row deletions only decrease the sum of charged log ratios. The weighted arithmetic-geometric mean inequality and (6) now give
```math
X\ge B\ge\sum_i b_i r_i\ge H e^{-8XL/H}\ge\frac n2 e^{-16XL/n}.
```
For $`y=16XL/n`$ this implies $`ye^y\ge8L`$. Since $`e^{2y}-1\ge2ye^y`$, both cases give the uniform lower bound
```math
1+B\ge \frac n{108}\frac{\log(1+L)}{L}. \qquad (7)
```

**Where an improvement must enter.** Even if a stage uses more than $2b$ groups, (6) remains true. At $`m=n^2`$ suppose $`B=O(\log n)`$ could be achieved in this enlarged model. Before crossing half the holes, a step of size at least $n/4$ would already be linear. Otherwise the crossing child retains at least $n/4$ holes. Writing $`b_*`$ for the largest block so far gives
```math
B\ge H\exp\left(-b_*\log(4n)/H\right),
```
forcing $`b_*=\Omega(n)`$. At a linear block at least one function nonzero at all-ones must use $`\Omega(n^2/\log n)`$ groups, by [the lower bound for the mask price](masks.md#a-discrete-lower-test) applied at the largest such group count and the factor $1-U$ in (5). This is a necessary condition, without a sufficiency claim.

## Matching charged construction and controls

At $`m=n^2`$ take $`t=\lfloor(\log n)/(8\log\log n)\rfloor`$ for sufficiently large $n$. Apply [Tripodo's schedule](https://hexagonmath.org/pdf/2611.01187v1#page=9) with $`b=\lceil n/t\rceil`$, $`p=t^{-2}`$ and $`M_i=(n+1)(4t^2)^{t-i}`$. Then $`M_0\le n^2`$ and there are at most $t-1$ steps. At each step the weight sum is $`W\le\exp(3b/t)`$. A sample at any node has mean at least four times the next row count, so the fallback weight is at most $`W\exp(-M_{i+1}/2)\lt1/2`$. Lemma 18 charges the entire residual at most $`C_0^b M_i^2(1+W)`$ for an absolute constant $`C_0`$ using precisely the admissible groups. Consequently the next budget multiplies by at most $2W$ with additive charge at most $`2 C_0^b M_i^2(1+W)`$. At most $b$ remaining holes use [Potechin–Zhang Theorem 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) at cost at most $`2^{5(b+1)}`$. The log budget is $`O(b+t+\log n)`$, matching (7). This upper bound is the published construction.

At $m=2n$ the same lower proof gives $`B=\Omega(n)`$, and the terminal alone gives $O(n)$. Here the plain obstruction is known even after unrestricted cancellation. The comparison with functional cost $`O(n^{5/2})`$ is [Tripodo Corollary 6](https://hexagonmath.org/pdf/2611.01187v1#page=2). At $`m=n^2`$, (7) is a barrier for the specified transfer alone.

**Verification.** [Masks.lean](Masks.lean) checks `branch` from the finite weighted inequalities and `telescope` from the weighted log loss via a tangent inequality. The latter uses $`u_i=\log(1/r_i)`$ and $`a=8XL/H`$. These and `projected` print only `propext`, `Classical.choice` and `Quot.sound`. The recursion, endpoint normalization and asymptotics are hand proofs. Run with Lean 4.19 and the [same sibling Mathlib revision](pullback.md#checks-and-limits).

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-plain
python3 -B "$d/masks.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Masks.lean")
```
