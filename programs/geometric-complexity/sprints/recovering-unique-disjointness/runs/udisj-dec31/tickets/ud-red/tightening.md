# Tightening with partial observation of the singles

**RED · [slack](../../../../../../OBLIGATIONS.md) · author result.** [Brief](../../../../SPRINT.md) · [Coordinate losses and outer lifts](pairs.md) at `5896fd2ba19fe985688fe20abaedb658b0a14176`.

The designer can force exponentially many groups **after** simultaneous tightening and fresh optimization in one exact presentation, at counting-order overhead per side. This holds for any redesign **before** the addition. An equal-cost replacement **afterward** removes the addition. This quantifier change is essential.

**Overlap.** [DUAL’s result](../ud-dual/result.md) at `c3dfcd59650631db6302cc35f2b9999437589010` proves the full-retention obstruction with a stronger numerical bound via surviving segments. Count that result once. The additional statement here is (3) for a rank of mixtures with no individual readout, with a direct comparator argument in (8)–(10). This derivation used the earlier DUAL interval split. It is not an independent review.

## Statement

Start from any nonempty polytope $`Q_0`$ and $`R_0=C_n+Q_0`$ with real lift counts $`a_0,b_0`$, $`n\ge3`$. The same pair works for all real prices. Count inequalities only. Allow affine outputs, equations and unbounded fibers. Fix any finite tolerance $`\tau\ge0`$, for example one. Before choosing any test there is one pair-only summand $Z$ and a coupled lift of $R$ with

```math
 Q=Q_0+Z,\qquad R=R_0+Z,\qquad
 a=a_0+2ng,\qquad b=b_0+4ng,\qquad g=O(n\log n).
 \qquad (1)
```

Here $g$ counts comparators in a sorting network on $`2(n-1)`$ inputs. The increment in $`a+b`$ is $`O(D\log D)`$ and hence $`o(D^{3/2})`$. We do not assume any bound on $`a_0+b_0`$. Scaling with $`\tau`$ and the starting widths is free in this model.

Allow the following choices **separately per group** after seeing (1).

* Take any coordinate cube on $k$ free physical bits with all other bits fixed, in any order and with arbitrary complements. Keep all logical subset columns. Common face restrictions retaining the cube and common linear projections are allowed. Use the induced lift, imposing face equations and composing output maps. Exposed faces can be larger than the cube. Require the true two slack levels on the projected columns with support over the full resulting first body. Take any positive row scales and any prices, including invisible adjustments.
* Choose any one translation in the resulting negative body. Choose arbitrary simultaneous preimages of each translated column, with each column fixed across rows. Apply the [brief's tightening](../../../../SPRINT.md) and use the true new support. Require $`\delta_A\le\tau`$ on every row of the group. No restriction on the optimizing dual is needed.
* First suppose the projection retains the physical free singles. More generally, assume that at least $r$ independent linear combinations of those $k$ singles can be read affinely from the final output on the positive face in use. The readouts must be valid on every feasible preimage there. With no projection take $r=k$.

Under full retention, any two rows in a successful group are disjoint or nested. In particular at $`k\ge3`$,

```math
 L\ \ge\ \binom{k}{\lfloor k/2\rfloor+1}.
 \qquad (2)
```

For $`1\le r\le k`$, every level $`1\le s\le k`$ gives

```math
 L\left(r+\binom{k-r}{s}\right)\ \ge\ \binom ks ,
 \qquad (3)
```

where an impossible binomial coefficient is zero. At $`s=\lfloor k/2\rfloor`$ this forces $`L\ge2^r/(k+1)^2`$. Thus losing a bounded fraction of the free single readings still gives an exponential obstruction. The proof also applies if one has the required ranges directly, as detailed below.

## A lift with a positive load at each comparison

For each physical bit $i$, form the sorted list of the prices $`w_{ij},-w_{ij}`$ over $`j\ne i`$. Drop no wire. Implement a comparator by a high output $`h_\ell=\max(L_{\ell0},L_{\ell1})`$ and a low output $`L_{\ell0}+L_{\ell1}-h_\ell`$. Express its incoming forms using earlier high outputs in chronological order,

```math
 L_{\ell t}=a_{\ell t}\cdot w+\sum_{j\lt\ell}B_{\ell t j}h_j,\qquad
 \gamma_{\ell t}(w)=h_\ell-L_{\ell t}.
 \qquad (4)
```

The coefficients $B$ may have either sign. All $a$ are supported on the incident pairs of $i$. No calling price enters the formulation. These forms only define the fixed coefficients.

For the moment, let $`0\le f\le1`$ be a scalar. Use two nonnegativity inequalities per comparison and free equations, with output $z$.

```math
 p_{\ell0},p_{\ell1}\ge0,\qquad
 p_{\ell0}+p_{\ell1}= f c_\ell+
    \sum_{j\gt\ell,t}B_{jt\ell}p_{jt},\qquad
 z=\sum_{\ell,t}a_{\ell t}p_{\ell t}.
 \qquad (5)
```

Let $`l_i`$ be the minimum physical single $i$ on $`R_0`$ and $`W\ge1`$ its range, possibly different for each $i$. Set $`K=4g(2\tau+1)`$. Choose constants in reverse order,

```math
 d_\ell=\sum_{j\gt\ell}\max_t|B_{jt\ell}|\,U_j,\qquad
 c_\ell=2W(K+2d_\ell),\qquad U_\ell=c_\ell+d_\ell.
 \qquad (6)
```

Each total in (5) lies between $`f(c_\ell-d_\ell)`$ and $`f U_\ell`$ by reverse induction. Every split of that total is feasible for continuation. The polytope of outputs is $`fZ_i`$ where $`Z_i`$ is the output at one, including zero output at zero mass. For every price, substitution of (4)–(5) gives

```math
 f\sum_\ell c_\ell h_\ell(w)-w\cdot z
     =\sum_{\ell,t}p_{\ell t}\gamma_{\ell t}(w).
 \qquad (7)
```

The left leading term is support because choosing only maximizing arms in reverse order makes the right side zero. At any optimum, all strictly losing arms have zero load.

Take $`Z=\sum_i Z_i`$ using mass one. For the positive lift keep the initial lift with visible $`x\in R_0`$, and at each star $i$ use **two** copies (5) at masses
$`f=(x_i-l_i)/W`$ and $`1-f`$. Output $x$ plus all the star outputs. The two scaled copies sum exactly to $`Z_i`$ at each $x$ by convexity. This proves the identity and counts (1). If a primary price $u$ is used, the equality of its value with the full support implies optimality separately on $`R_0`$ and each scaled copy. Multiple successive exposures and projections can be pulled back to a single such price on the original polytopes, by successive sufficiently small perturbations on their finite vertex sets. Use $u=0$ when no face is taken.

## What is still variable after tightening

Fix one group and all its chosen preimages. Write $`x_B`$ for the initial component of the positive point at column $B$. Call a free bit $i$ *varying* if
$`\max_B(x_B)_i-\min_B(x_B)_i\ge1`$.
There are at least $r$ varying free bits. Otherwise the space of $r$ retained linear combinations contains a nonzero vector supported on the nonvarying bits, by killing fewer than $r$ coefficients. Reading this combination on the lifted columns gives exactly its value on the free bits plus a constant, since the translation is fixed and $Z$ contributes zero singles. Its range on all binary patterns equals the sum of the absolute coefficients. On the selected $`x_B`$ the triangle inequality gives strictly less. This contradiction proves the assertion even if the preimages exploit coincidences in the projection.

Fix a varying $i$ and **any** one column $B$. Among the two copies there is a mass $m$ at this column with

```math
 m-m_0\ge 1/(2W),\qquad m_0=\min_{B'}m(B').
 \qquad (8)
```

Indeed the differences for the two complementary masses add to the range of $f$.

In this copy tightening changes each $`p_{\ell t}\ge0`$ into $`p_{\ell t}\ge v_{\ell t}`$, the minimum on the selected preimages. At the column attaining $`m_0`$ the sum of the two minima is at most $`m_0(c_\ell+d_\ell)`$. For **every** choice of later loads in this copy consistent with their own equations and tightened bounds, the new freely allocable mass at comparison $\ell$ is at least

```math
 m(c_\ell-d_\ell)-m_0(c_\ell+d_\ell)
 \ \ge\ c_\ell/(2W)-2d_\ell=K .
 \qquad (9)
```

This reverse induction uses only the original upper estimates on later loads, which still hold. Hold $`x_B`$, its lift and every other copy fixed. One may now reassign the residual loads in reverse order to whichever arms maximize a given price. If those arms are primary winners the new point remains on the required positive face, since every $`v_{\ell t}`$ at a strict primary loser is zero. All other tightened inequalities are unchanged.

Write $`w_A`$ for the pulled-back row already divided by its positive scale. For each of two tested rows choose a common sufficiently large $T$ and use
$`\xi_A=T u+w_A`$.
By finiteness of the comparison network every strict primary comparison keeps its sign for such $T$ (use continuity and positive homogeneity). Thus this reassignment respects the face. Its gain in $`w_A`$ equals its gain in $`\xi_A`$. By (7) this is exactly

```math
 \sum_{\ell,t}(p_{\ell t}-v_{\ell t})\gamma_{\ell t}(\xi_A)
 \qquad (10)
```

evaluated on the **old chosen column**, since the new residual terms above the minima have zero gap. If $`|A\cap B|=1`$, that column attains the first body's support plus the fixed translation. Consequently (10) is a lower bound on the fresh normalized residual. This uses feasible points in the tightened lift and holds against every dual choice.

## Why two overlapping incomparable rows cannot pass

Suppose $`A,A'`$ both contain the logical label corresponding to a varying physical bit $i$ and are incomparable. Use the same logical singleton column for $i$ in both rows. Choose physical labels $`j,j'`$ belonging to the two opposite differences. By [the four-corner calculation](pairs.md#which-rows-are-permitted), on the star at $i$ the $ij$ pair has magnitude at least one in the first normalized price and zero in the second. The $`ij'`$ pair has the reverse property. Both pair coefficients vanish in $u$, since the whole cube survives the primary exposure. In the two signed lists for $`\xi_A,\xi_{A'}`$ there are therefore two fixed input positions whose order reverses with a margin of at least one in each list. Choose the signed copy making each nonzero reading positive. Other inputs are unrestricted.

Some comparator has opposite strict winners on the two exact executions with **both gaps greater than** $`\epsilon=1/(4g)`$. Otherwise at each comparator pick a common high arm losing at most $\epsilon$ on each exact execution. Route both lists by those fixed choices. This gives one common permutation. After $h$ comparators each routed wire differs from its true wire by at most $`h\epsilon`$, since an approximate choice on exact inputs loses at most $\epsilon$ also on the low output. The true final lists are sorted. The common permutation can therefore invert values only within $`2g\epsilon=1/2`$ in either list, impossible for the two marked positions.

At this comparator the sum of (10) over the two rows is at least $`K\epsilon=2\tau+1`$ by (9). Both rows cannot have fresh residual at most $\tau$. This proves the asserted nesting through each varying pivot. With all bits varying, sets of size strictly above half all meet and hence each group contains at most one such set of each size. This proves (2). With $r$ varying bits marked in a group there are at most $r$ rows of size $s$ touching them and at most $`\binom{k-r}{s}`$ others. Sum over groups for (3), even though the marked bits can change.

## What replacement costs

Use the same initial lift and the same two copies per star with constant masses $`1/2,1/2`$. This is an exact lift of **the same** $R$ at **the same** count (1). Given any successful extraction on the initial pair, carry it through all the same faces and projections with a single fixed optimizing point in the added face, decomposed once and held fixed across columns. Choose the same star preimages for each column. Tightening makes every load at least that fixed load. Reverse induction in (5) fixes both loads at each gate because their sum is then fixed. Thus every new residual equals the original one. This remains true at every scale. Using only one mass-one copy instead even saves $`2ng`$ inequalities. This is a replacement within budget.

For $`Q_0=0`$, one group with zero loss works after replacement. Here $`b_0\le2^n`$ by the simplex. The **minimum** positive count for this example is at least $`(3/2)^{\lfloor n/2\rfloor}`$. The paired-bit exposure of [equation (10)](pairs.md#the-full-positive-cost-and-redesign) has nonzero and distinct absolute pair prices. Hence each signed comparison has a strict winner and (7) forces a unique optimizer for every star. The same reasoning applies with the signed permutahedron from that proof as $`Q_0`$. With any supplied lift in either example, repeating bits thus gives an exact extraction by restricting to that face. Moreover when $`Q_0`$ is the signed permutahedron, (5) of that note gives a small outer lift on each chart even after adding these stars, by appending the exposed added factor. This combines numerical agreement and the supplied-lift obstruction on one pair, with different positive budgets.

The result also has a conditional consequence at small budgets. If full pairs with $`a_0+b_0=o(D^{3/2})`$ exist, the obstruction can be installed at the same asymptotic budget, including for $`a_0+b_0=O(D\log D)`$. Under a strict finite ceiling one needs room for $`6ng`$ extra inequalities. The conclusion holds for the supplied presentation and the indicated single readings. An arbitrary replacement may bypass every new comparison. No cheap starting pair, proof against all replacements or improvement of the unrestricted lower bound follows.

## Evidence and provenance

The [DUAL split](../ud-dual/dual.md) at `c3f7926a3a206a25ec45e7b6e0f550aa76aaacb8` supplies the motivating two capacities for a segment. The [earlier cone for maxima](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/mixtures.md) and [common-remainder lifts](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/lifts.md) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79` already inject positive loads and couple other slacks. Here the reverse induction reserves **newly allocable mass after all the minima**. The two conflicting orders are chosen only after seeing the addition, and (10) measures the actual new supports. The sorting size input is as in [pairs](pairs.md#comparisons). Hertrich and Loho [v4, Theorem 4.1 and Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) supply the network comparison and face rule. The inequalities here concern explicit lifts, with no conversion back into a signed scalar cost.

[Exact replay](tightening.py) tests 146,901 pairs of conflicting signed orders on six wires, then 512 sampled tightened systems on four to ten wires. It compares direct gains to (10), keeps primary supports, changes the later loads and freezes a constant copy. The finite tests use insertion sorting. The asymptotic count uses the cited sorting network theorem. The tests cover local recourse given the ranges, without needing an entire projected table. [Lean](Tightening.lean) checks the complementary mass choice, the scalar induction step (9), the opposing gain, the terminal sorting contradiction and fixed-load equality. Lean 4.19 with trust zero and fatal warnings reported only `propext`, `Classical.choice` and `Quot.sound` on these five declarations. The combinatorics, lifts, composition of the local statements and resource bounds are hand proofs. Priority and independent review remain open.

```sh
t=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red
python3 -B "$t/tightening.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Tightening.lean")
node graph/github_math.cjs "$t/tightening.md"
node --test graph/test_markdown_math.cjs
```
