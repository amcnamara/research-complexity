# How much cancellation must remain after grouping rows?

**Necessary condition on every lift.** Assume [the complete cone condition (2)](boundary.md). Forget locations and hidden coordinates in the output. Subtract lifted slacks along a crossing, normalize, and allow exact cancellation inside each block of rows. On the singleton intersections defined below, every polynomial-size presentation in blocks of ordinary rank $`s=o(\sqrt{d/\ln d})`$ still has mean total negative part at least $`1-o(1)`$. The scale here is a unit disjoint slack. The condition also applies to arbitrary signed numerical decompositions, and the constant one is sharp for those. No bound on individual magnitudes, finite precision or nonnegativity within a block is required.

## 1. From projected edges to signed tables

Use $`A,X\subseteq[d]`$, allowing all pairs of a fixed cardinality $`1\le\ell\le d/4`$. Take $`z_A=(-1,w_A)`$ with single prices one on $A$, pair prices $-2$ inside $A$, and zero otherwise. For $`t=|A\cap X|`$,

```math
                   -z_A\cdot b_X=1-t+2\binom t2=(1-t)^2=:D_{AX}.       \qquad (9)
```

The calculation for unrestricted words shows $`z_A\in N`$. Use [exact recovery (3)](boundary.md#1-exact-recovery) to fix one crossing per $X$. In a lift of $H$ with $b$ paid inequalities take arbitrary preimages of the endpoints, or use any lifted edge above a nondegenerate subsegment. Write $`\Delta_X\gt0`$ for the projected rise and $`S_i^\pm(X)`$ for the two slacks of inequality $i$, with the plus sign at the higher endpoint. Choose **any** nonnegative optimal dual certificate $`\lambda(A)`$ for $`z_A`$. Then

```math
        D_{AX}=\sum_{i=1}^b \lambda_i(A)
                       \frac{S_i^+(X)-S_i^-(X)}{\Delta_X}.             \qquad (10)
```

Indeed the two support slacks differ by the left side times the rise. Equations vanish on both points. The identity needs no common basis, vertex lift or bounded fibers. Even any two points with the required normalized difference suffice. Keep one choice per column across rows. If choices can change between $g$ groups of price rows, extend each group's products by zero on other rows. There are then at most $gb$ terms, still of ordinary rank at most one. A partition of the physical inequalities into blocks of size at most $s$ within each group gives block matrices of ordinary rank at most $s$. The argument below needs only this last rank bound and the sum identity on the two tested layers. Blocks may be changed completely under redesign.

## 2. A threshold bound for signed matrices

Let $`\mu_i`$ be the uniform law on pairs of $`\ell`$-subsets of $`[d]`$ with intersection size $i$, for $i=0,1$. Fix $`0\lt\epsilon\lt1`$ and set $`c=\epsilon^2/16`$. For every rectangle $R$ we use

```math
 (1-\epsilon)\mu_0(R)-\mu_1(R)\le\eta,\qquad
 \eta=\exp(-c\ell+O(\ln\ell)).                                          \qquad (11)
```

This is the binary case of [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (6)](https://arxiv.org/pdf/1204.0957v3#page=10) ([journal](https://doi.org/10.1287/moor.2014.0694)), a quantitative form of Razborov's bound. Their ground set has $`4\ell-1`$ elements. Restrict to a uniformly random subset of that size and average. Both layer laws are then uniform on the larger ground set by symmetry.

Here is a reduction for any real table $W$ of ordinary rank at most $`s\ge1`$. Define

```math
 \begin{aligned}
 \phi(u)&=\min(1,\max(u,0)),\qquad \nu=d^{-1}\exp(-2\ell^2/d),\\[0pt]
 \delta&=\nu\exp(-c\ell/(4s)),\qquad m=\lceil(2d+1)/\delta\rceil,\\[0pt]
 E&=(m+1)^s\eta+2\delta/\nu .
 \end{aligned}
```

Then

```math
              (1-\epsilon)\mathbb E_0\phi(W)-\mathbb E_1\phi(W)
                  \le E.                                               \qquad (12)
```

**Change of measure.** Under independent uniform choices of the two $`\ell`$-sets the probabilities $`p_i`$ of the tested layers are both at least $`\nu`$. Indeed

```math
 p_0=\prod_{j=0}^{\ell-1}\left(1-\frac{\ell}{d-j}\right)
       \ge\exp\left(-\frac{\ell^2}{d-2\ell+1}\right),\qquad
 \frac{p_1}{p_0}=\frac{\ell^2}{d-2\ell+1}\ge\frac1d .
```

Use $`\ln(1-u)\ge-u/(1-u)`$ and $`4\ell\le d`$. A small error on the product law thus transfers to **both** conditional laws. The dependence on $`\ell^2/d`$ matters.

**Approximate a strict threshold by disjoint rectangles.** For fixed $`0\lt t\lt1`$ consider the table $`[W_{AX}\gt t]`$. Sample $m$ columns independently and uniformly with replacement. Any two rows differing on more than a $`\delta`$ fraction of all columns agree on this sample with probability at most $`\exp(-m\delta)`$. There are at most $`4^d`$ pairs of rows, so some sample separates all such pairs.

Write $`W_{AX}=u_A\cdot v_X`$ in $`\mathbb R^s`$. On the sample, the number of patterns is at most $`\sum_{j=0}^s\binom mj\le(m+1)^s`$. Indeed the $m$ hyperplanes $`u\cdot v_X=t`$ in the row variable have at most this many open regions, omitting empty hyperplanes. Adding a hyperplane splits at most the number of regions cut out on it by the previous ones, giving the binomial sum by induction from dimension zero and zero planes. Ties create no extra patterns since moving $u$ slightly toward zero preserves all strict tests and puts equalities below $t$.

Group rows with the same pattern and replace each by a single representative's full binary row. The new event is a disjoint union of at most $`(m+1)^s`$ rectangles, one per group. Its symmetric difference from the original event has product probability at most $`\delta`$, hence conditional probability at most $`\delta/\nu`$ on each layer. Sum (11) over these disjoint rectangles and pay at most $`2\delta/\nu`$ for the two errors. Integrate the resulting inequality in $t$ from zero to one to get (12). Only finitely many distinct events occur. Sampling here proves an inequality and imposes no random choices on the original lift.

## 3. The quantitative obstruction

Let $`W_1,\ldots,W_B`$ have ordinary ranks at most $s$ and sum to one on disjoint pairs and zero on singleton hits. All signs and other entries are unrestricted. Set $`[u]_+=\max(u,0)`$. Then

```math
             \mathbb E_1\sum_{j=1}^B[-W_j]_+
                    \ge 1-\epsilon-BE.                                 \qquad (13)
```

On a disjoint pair either one term reaches one or the sum of the positive parts is at least one without any truncation above one. On a singleton hit the sum of the positive parts equals the sum of the negative parts. Thus the sum of the clipped terms is at least one on the first layer and at most the negative mass on the second. Summing (12) proves (13).

For both choices below let $`s=o(\sqrt{d/\ln d})`$. The estimate

```math
             s\ln(m+1)\le c\ell/4+2s\ell^2/d+O(s\ln d)
```

gives $`E\le\exp(-c\ell/2)+2\exp(-c\ell/(4s))`$ for sufficiently large $d$ at each fixed $`\epsilon`$.

* Take $`\ell=\lceil\sqrt{d\ln d}\rceil`$. Then $`s\ln d=o(\ell)`$. If $B$ is polynomial in $d$, (13) gives the announced $`1-o(1)`$ lower bound by using every fixed $`\epsilon`$.
* For a test with fixed gap $`0\lt\gamma\lt1`$, take $`\epsilon=\gamma/2`$ and $`\ell=\lfloor cd/(32s)\rfloor`$. Now $`2s\ell^2/d\le c\ell/16`$ and again $`s\ln d=o(\ell)`$. A mean at most $`1-\gamma`$ forces $`B\ge\gamma/(2E)=\exp(\Omega_\gamma(d/s^2))`$ as a lower bound. For example at $`s\le d^{1/2-\alpha}`$ with $`0\lt\alpha\le1/2`$ this requires at least $`2^{\Omega_\gamma(d^{2\alpha})}`$ blocks.

**Sharp countertest.** Take the signed rank-one monomials from (9), the constant one, the negatives of the single intersection indicators and twice the pair intersection indicators. These $`1+d+\binom d2`$ terms attain mean exactly one at every size. They even give the full matrix outside the two layers. Consequently a unit upper bound on the negative mass is insufficient. Taking the whole table as a single unrestricted block makes the negative part zero. Neither test asserts realization by a cheap lift.

**Reopening.** A uniform derivation from each admissible pair, on any one of its list projections and allowing a new presentation, of $`B\le\mathrm{poly}(W(n),d)`$ blocks with the fixed gap and the power bound on $s$ would imply the requested stretched exponential in $n$ since $`d=n-O(\log n)`$. For excluding all polynomial budgets it would suffice to obtain such a gap for hypothetical polynomial pairs at unbounded lengths with the first choice of $`\ell`$ and polynomial $B$. Control must apply to the same table of columns within each group. Selecting a crossing from $`H^{z_A}`$ separately on every singleton hit would make both endpoint payments zero there by (3) and complementary slackness. Such changes lose the rank bound unless separately justified.

## 4. Previous guarantees and checks

[The paired slack calculation, equations (9)–(10)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/balanced.md) uses capped nonnegative **products** on a balanced universe. [The grouped transfer review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) keeps common columns within groups with controlled additive shifts. [The compatible supports test](../uw-cones/mixing.md#2-a-criterion-for-merging-supports) gives nonnegative products for each compatible union. These comparisons use published revision `cf7fdb74fdfe721f478585d25111ef4c8641bf33`. [Fawzi and Parrilo, November 2013, Theorem 1](https://arxiv.org/pdf/1311.2571#page=3) give an exponential correlation lower bound for products of fixed-size positive semidefinite cones. Their individual contributions are nonnegative and have bounded positive semidefinite rank. Here the intermediate matrices may have either sign, only their ordinary ranks enter, and the allowed cancellation is tested in mean. The sparse choice of layer sizes is what pays for converting product approximation to conditional approximation. These are author deductions with priority open.

[Blocks.lean](Blocks.lean) verifies the rectangle error sum, both pointwise clip estimates, (13) given the per-block estimate, and two identities for the [padding test](split.md). Six declarations use only `propext`, `Classical.choice` and `Quot.sound` in the printed lists. [blocks.py](blocks.py) checks 60,522 signed pairs, 5,485 threshold entries, 15,390 pairs of common deficits and 58,968 split-block tests exactly. The rank, sampling, external bound, asymptotics and geometric interpretation are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary
python3 -B "$d/blocks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean"
)
```
