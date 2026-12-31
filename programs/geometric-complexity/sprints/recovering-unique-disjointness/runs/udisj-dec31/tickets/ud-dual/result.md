# Arbitrary loss on every ordinary coordinate copy in one supplied lift

DUAL · [Sprint](../../../../SPRINT.md) · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author candidate. [Dual comparison and exact examples](dual.md) · [Tightening lemma](survival.md).

**Answer.** Optimizing the common translation, all common preimages and the fresh support duals can still leave an arbitrarily large worst row loss. This persists for coordinate copies chosen **after** the lifts, even with different copies for different groups. A product lift of the same sum with the same inequality count removes the entire extra motion. Repeating the logical bits on a face also defeats the example.

## 1. Quantifiers and cost

Let $`D=n(n+1)/2`$, $`n\ge3`$. Begin with any identity $`R_0=C_n+Q_0`$ with supplied real lifts costing $`b_0,a_0`$, respectively for $`R_0,Q_0`$. Fix any $M\gt0$. We give an additional polytope $H$ and **two** positive lifts for

```math
 Q=Q_0+MH,\qquad R=R_0+MH=C_n+Q,\qquad
 a=a_0+2G,\qquad b=b_0+4G,\qquad G=O(D\log D).
```

Here $a,b$ count the displayed inequalities, equations are free, outputs affine and base fibers unrestricted. The lifts are exact for all prices. There is no coefficient bound. Fix them before choosing any of the following data.

* Within one group use all $`2^k`$ columns of an arbitrary coordinate subcube, $`3\le k\le n`$. Inject its logical labels into the physical bits, complement any subset, and fix every other bit arbitrarily. Write $`x(B)`$ for the word at column $B$.
* Optionally expose a common face at price $u$ retaining **all** these words in $`C_n`$, and apply one linear projection $L$ to all three terms. This includes $u=0$ and the identity. Require that the free physical singles can be read from the projected output, for instance by keeping the selected singles and products. Precisely, for each free $i$ assume an affine function $`g_i`$ with $`y_i=g_i(Ly)`$ on the exposed positive face. Use $`c_B=Lp(x(B))`$.
* Allow any prices and positive row scales giving the prescribed support slacks for intersections of size zero or one, verified on the **whole resulting target**. Entries at larger intersections need only be nonnegative. Choose any common translation in the resulting addition and any feasible preimages shared across rows. Tighten all right sides as in the brief, with the face equation kept, and reoptimize. All these choices can change between groups.

**Coupled lift.** For any two rows $A,A'$ in the same group with nonempty intersection, the normalized residuals satisfy

```math
 \delta_A+\delta_{A'}\ge M\,|A\cap A'|\,|A\setminus A'|\,|A'\setminus A| .                      \qquad (1)
```

Consequently the minimized worst residual in one group containing all rows is at least $`M\lfloor k/3\rfloor^3/2`$ by taking three disjoint blocks of size $`\lfloor k/3\rfloor`$ for the intersection and the two differences. In particular at $`M\gt2(\rho-1)`$, a partition meeting the limit $`\delta_A\le\rho-1`$ needs at least

```math
 \binom{k}{\lfloor k/2\rfloor+1}
```

groups. Distinct sets at this level intersect and are incomparable. Each group can contain at most one of them, regardless of which physical subcube it picks. The indicated layer is a largest layer for odd $k$ and at least half as large as the largest for even $k$. Thus its size is at least $`2^{k-1}/(k+1)`$, so the allowed $D$ groups at $`k=\lceil40\log_2 D\rceil`$ and $`\rho=2`$ do not suffice for this test.

**Product lift.** The minimum worst residual is at most the corresponding one on the supplied base lift for the same target copy. For an unconditional comparison take $`Q_0=\{0\}`$ and the vertex simplex for $`R_0`$, so $`a_0=0,\ b_0=2^n`$. Then the product minimum is zero. [The smaller examples](dual.md) give exact positive coupled minima and a strict separation between fresh duals and reusing the best old ones.

## 2. Forcing all the pair comparisons

For each physical bit $i$ form a list $`a_1,\ldots,a_m`$ of the **two signs** of every unit pair direction $`e_{ij}`$ incident with it, $`m=2(n-1)`$. Build the sum of segments

```math
 P_i=\sum_{1\le h\lt j\le m}[a_h,a_j].
```

If the $m$ evaluations are sorted as $`t_1\le\cdots\le t_m`$, its support is $`\sum_{j=1}^m(j-1)t_j`$. Each pair of entries contributes the larger one, including at ties. This is a linear image of a translated permutahedron. A comparator costs one binary maximum since the smaller output is the sum minus the maximum. The established [Ajtai–Komlós–Szemerédi sorting network](https://doi.org/10.1007/BF02579338) uses $`O(m\log m)`$ fixed comparators, as stated also in [Goemans, pp. 2–3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=3). Summing over all bits gives the claimed $G$. This uses only existence of such networks.

All vectors $`v_0,v_j`$ of the compiled [triangular representation](survival.md#1-the-triangular-representation) of this support can be taken in the span of the incident pair coordinates. Write $`H_i`$ for its padded polytope there. Use $`H=\sum_i H_i`$. For the visible **base** point $`x\in R_0`$, write $`m_i=\min_{R_0}x_i`$ and $`W_i=\max_{R_0}x_i-m_i`$ on its single coordinate. We have $`W_i\ge1`$ by addition of widths. In the construction for bit $i$ use

```math
 f_i(x)=\frac{x_i-m_i}{W_i},\qquad d_i=\frac{1}{2W_i}.
```

Use one unscaled lift of each $`H_i`$ with output multiplied by $M$ on the negative side. On the positive side take the two copies of [the tightening lemma](survival.md) with scales $`f_i(x),1-f_i(x)`$. Their outputs sum over the $n$ networks and are multiplied by $M$. All systems over the base use the same $x$. This realizes precisely the displayed addition and counts.

Because **every** added output has zero singles, the single of the actual base preimage equals that of the total output before projection. At a free coordinate $i$ the latter single changes by one across columns. For the affine recovery variant, $`Lp(x(B))+q`$ and $`Lp(x(B'))+q`$ are images of points in the face differing by $`p(x(B))-p(x(B'))`$ before projection, using any one lift of the translation to its exposed negative face. Recovery thus gives exactly the same difference on arbitrary positive preimages. Therefore the observed range of $`f_i`$ equals $`2d_i`$. The tightening lemma applies independently to every free bit, through **the same selected column**, irrespective of how its preimage decomposes.

## 3. Opposite prices through one common winner

Identify logical labels with their injected coordinates. Let $`\epsilon_i=1`$ for an unchanged bit and $`-1`$ for a complemented bit. For a function of the columns take the mixed difference at $`\{i,j\},\{i\},\{j\},\varnothing`$ with signs $`+,-,-,+`$. On the word vectors the result is exactly

```math
 d_{ij}=\epsilon_i\epsilon_j e_{ij}.
```

All four words were retained at $u$, so $`u\cdot d_{ij}=0`$. On the normalized row score with pulled-back price $`z_A=L^\top w_A/\lambda_A`$ the same difference gives

```math
 z_A\cdot d_{ij}\begin{cases}
 =0 & \text{if }\{i,j\}\not\subseteq A,\\[0pt]
 \le -1 & \text{if }\{i,j\}\subseteq A.
 \end{cases}                                                         \qquad (2)
```

In the second case both singleton columns win, the empty column loses one and the two-bit column cannot beat the true support. In the first case all four scores are prescribed. Prices invisible on the subcube leave (2) intact.

Choose a singleton in $`A\cap A'`$ as the shared winner and keep its selected preimage. For each

```math
 i\in A\cap A',\qquad j\in A\setminus A',\qquad h\in A'\setminus A
```

the segment $`[d_{ij},d_{ih}]`$ is a summand of $`P_i`$ tied at $u$. These are distinct summands indexed inside their respective networks. By [exposure and simultaneous use](survival.md#3-exposure-projection-and-simultaneous-use), the tightened body contains, through this selected point, one translate of the sum of **all** these projected and scaled segments. Decompose the point once and write $\theta$ for its fraction toward the second endpoint of a particular segment. By (2), moving to that endpoint gains row $A$ at least $`M(1-\theta)`$ in normalized units. Moving to the first gains row $A'$ at least $`M\theta`$. The two rows may optimize at different points of this same tightened body. Sum over the segments in each row. Since both started at true translated winners, the two gains are bounded by the corresponding fresh residuals. This proves (1). No restriction on the reoptimized multipliers was used.

For the product presentation use fixed half scales instead. At the initial exposure choose maximizing extra outputs, and use one fixed pair of preimages for them across all columns. A feasible preimage of each base column then extends at the same extra translation. Tightening the extra copies to those points freezes them by backward substitution in (1) of [the lemma](survival.md). The residuals of this choice are exactly the base residuals. This proves the upper bound and charges the identical number of inequalities.

## 4. Which freedom breaks the example?

**Repeated coordinates.** For $`n\ge2k`$ impose $`x_{i+k}=x_i`$ for $`1\le i\le k`$ and pin the remaining bits to zero. The negative sum of squared discrepancies and pinned bits is a linear price on word points after reducing squares. Its maximizing face $F$ projects on the first $k$ labels and their products to $`C_k`$. Let $`W=\mathrm{span}(F-F)`$. For each physical bit $i$, the space of directions supported just on pairs incident with $i$ meets $W$ only at zero. In fact every single of such a direction vanishes. A product within a repeated pair equals its single on $F$. Every product across two repeated pairs equals all four corresponding products on $F$, including one avoiding $i$. Pinned products vanish too. These linear relations hold on differences.

Choose a price in $`W^\perp`$ sufficiently close to the exposing one to preserve strict vertex gaps outside $F$. Avoid ties between distinct vertices of each $`H_i`$. Each forbidden hyperplane is proper there by the intersection just proved. Hence the added $H$ has a unique optimizer. In the zero-base-addition example the coupled lift too now has residual zero, even before tightening, at the canonical projected prices. This is the elementary repetition case of the avoidance principle in [GEOMETRY, Section 1](../ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. No general selection theorem is needed here.

**Budget and implication.** The example adds $6G$ inequalities combined. Starting at $`O(D\log D)`$ would preserve that order. Starting strictly below $`D^{3/2}`$ only guarantees staying below the threshold when the margin covers the added cost. Existence of an initial cheap identity is open. Thus an assertion that **every supplied** pair below that threshold admits the specified coordinate test would itself exclude base pairs with $`a_0+b_0+6G+1\lt D^{3/2}`$. The unconditional simplex example is expensive. This does not rule out different embeddings, a projection hiding the triggering singles, or any affordable replacement of the lift. Indeed the equal-cost product presentation is such a replacement. The [grouped factorization](../ud-extract/transfer.md) at `3f81e3e52cf1cf61413d3e04a93af16e00b6c814` assumes its witness and is unaffected.

The unrestricted benchmark and the signed maximum count do not increase. The earlier [triangular review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79` would transfer a lower bound on **all** pairs to $`4(G_{\rm phys}+1)`$ for $`G_{\rm phys}`$ shared binary maxima. No such new lower bound follows here.

## 5. Checks

[The exact replay](comparisons.py) uses a four-wire, five-comparator sorting network on two signed coordinates. It enumerates all 32 endpoints of each tightened triangular system and its readout correction. The two scaled copies keep a fixed combined contribution with changing splits. There are 900 price checks of the support identity before and after face restriction, including a nonzero exposing price tying the tested segment. The script also checks 77,232 opposite signed comparisons on layers for $3\le k\le6$, with complements and a pinned bit. The counts include repetitions across tests. These finite checks supplement the general proof. [The Lean coverage](survival.md#4-formal-boundary) stops at the triangular support difference and scalar inequalities.

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual
python3 -B "$d/comparisons.py"
python3 -B "$d/intervals.py"
node graph/github_math.cjs "$d"/*.md
```
