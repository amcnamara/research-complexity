# The optimized scalar cost has the inverse width rate

**JOINT · [slack](../../../../../../OBLIGATIONS.md) · author result.** Fix any sufficiently large $n$ and any actual all-price pair of cost $`P=a+b\le n^3`$. Allow a budget parameter $`P\le W\le n^3`$. After the [paid change (1)–(7)](pin.md) at `04fdef1f5e4159443e8f45184201e1e46ea0b3d8`, use **one pair** of bodies, independent of $W$. At each such budget one choice of lifts and prices of total width at most $`154W`$ has

```math
                Z\ \le\ C\,\frac{mdt}{W\log_2 n}                     \qquad (8)
```

for [the scalar cost (22)](../pr-joint/scalar.md) on **every path at every stage, for every matched sibling end and after every allowed erasure**. Here $C$ is absolute. This holds for the actual component columns. The same upper estimate works on the supervisor's grouped mixed solution at the unchanged averaged payments when using its directions in the scalar test. There is no unit threshold in this statement.

Conversely, even over arbitrary presentations of width at most $`154W`$, with a polynomial pre-mask menu and inverse-polynomial path coverage, the best simultaneous stage bound is at least a constant times (8). Constants in that direction allow fixed polynomial exponents. Thus after the paid change the order of this optimized scalar is determined by the **budget alone**, on any sequence on which that budget can be supplied. The unrestricted lower-bound decision stays **open**.

## 1. One precise comparison

Use the dimensions and full model of [the construction](pin.md#1-bodies-end-columns-and-price-rows). In (1) keep the total length per REGISTER direction fixed at the length $M$ there, irrespective of $W$. Realize this by $L$ independent equal segments of length $`M/L`$ each, with

```math
          L=\left\lceil\frac{W}{td}\right\rceil,\qquad
          a_0=a+2Ltd,\qquad b_0=b+2Ltd .                              \qquad (9)
```

All copies have the same endpoint on a leaf. The strict lower bound for $`C_i`$ in the construction uses their **sum** at the guard coordinate, still $`(2+2\lambda)M/2`$. The negative width is $`a_0+29b_0`$, the positive width $`b_0`$. Since $`td\le D\le b`$ by full dimension of $`R=Q+C_n`$, their sum satisfies

```math
        a+30b+62Ltd \le 30W+62(W+td)\le154W.                          \qquad (10)
```

For the dimension bound, an affine space cut by $b$ inequalities has the common kernel of their linear parts in its lineality, which must project to zero for a bounded image. The target spans its $D$ coordinates using the origin, singleton and pair words. A finite $`n^3`$ cap need not survive (10). At benchmark input width and $W=P$ the output is eventually within that cap. The scalar calculation itself needs only polynomial width.

Take as end any leaf $V$ agreeing with the path before stage $h$. The present start mask is $A$, the end mask $`V_h`$, and $`x=A-V_h`$ with $`H=\|x\|_2^2`$. Use all component labels (2). For each new physical negative position $u$ let $`d_{uj}=\Delta_{:j}z_u/\lambda`$ be its mixed column. In the new negative list $`I(A)`$ consists of the positions used on at least one current payload row and no previous stage's payload row. Given $`E\subset I(A)`$, $`|E|\le\lfloor m/2\rfloor`$, put $`S=I(A)\setminus E`$. With arbitrary signed coefficients use

```math
 Z=\frac md \inf\left\{
        \sum_{u\in S}\left(\sum_j |c_{uj}|\|d_{uj}\|_2\right)^2 :
              \sum_{u\in S,j} c_{uj}d_{uj}=x
             \right\}.                                                \qquad (11)
```

A polynomial menu at each parent can include any polynomially many of the ends, specified before the next mask. One entry suffices, for example current and future masks all zero after the realized prefix. The proof of (8) provides the estimates simultaneously even if one later tests other ends. The **converse** needs the menu restriction.

Let $s$ count positions $`\ell`$ of the old $`R_0`$ lift with positive multiplier at one of the first $`m-2`$ payload prices of this child and loose over the lifted terminal face of $V$. Use the product duals, with ordinary segment multipliers, in the original negative product. At these prices all duals are carried forward under (5), since the private changes touch only the last two payloads of stage $t$. For $`H\gt0`$,

```math
                        s\ge\max\{m-2,LH\}.                            \qquad (12)
```

The second estimate counts the $L$ paying orientations per mismatch. For the first, on the old product take the mixed difference at a coordinate $i$ with $`x_i\ne0`$, across the first $`m-2`$ rows and first $`m-2`$ payload columns. Subtract the prescribed multiple of the preceding row for every step after the first. The earlier stages match. The result is $`-\lambda x_i\,\mathrm{Id}_{m-2}`$. The old $`Q_0`$ preimage is constant across the grid. A position tight on the end has zero mixed columns. Thus this matrix factors through those $s$ positions. This uses the full old product including its residual.

Each counted position gives one new slot $`Z_{\ell,V_{t,i_0}}`$ in (5), loose at all these labels and used on a current payload. It could not have been used at a previous stage since $V$ wins all those prices and its slot is strictly positive. All these slots are distinct and belong to $`I(A)`$. They are singleton groups by (4). At least $`s'=s-|E\cap\{\text{these slots}\}|\ge s/3`$ survive and $`s'\ge m/3`$ for large $n$. No change is made to a dual or to a payment after the erasure. Erasures apply to (11) alone.

## 2. A collection of directions simultaneous on all large subsets

Write

```math
     k=\left\lfloor\frac{\log_2 n}{4\log_2 24}\right\rfloor,\qquad
     q=\left\lfloor\frac{t-2}{k}\right\rfloor .
```

Thus $`k=\Theta(\log n)`$, $`q=\Theta(n/\log^2 n)`$, and $`1\le q\lt m`$ eventually. For every block $u$ of [the four-history construction](pin.md#2-four-histories-and-seven-private-rows) and each $`1\le j\le q`$ take a vector $`v_{uj}`$ equal to the sum of $k$ independent uniform sign vectors in dimension $d$. Make all choices independently. Use $k$ separate intermediate stages per such $j$ within that block. At each stage choose complementary masks so $`b_g-a_g`$ is the desired sign vector. Put the weight increment one at that $j$ and zero elsewhere, with all increments zero on unused stages. This leaves (7) in the form

```math
                d_{uj}=\gamma_u\delta_u\epsilon_u\,v_{uj}             \qquad (13)
```

at every end eligible for that slot. A common positive rescaling per slot, including the one in the normalized group solution, has no effect. The other columns are still present. They can be given coefficient zero in (11).

For $`K_u`$ the convex hull of the signed unit directions $`\pm v_{uj}/\|v_{uj}\|_2`$ and zero, omitting zero vectors, there is one choice for which every subset $J$ of at least $`m/3`$ slots satisfies

```math
        \sum_{u\in J} K_u\supseteq |J|\rho B_2^d,\qquad
               \rho=\frac{1}{8\sqrt2}\sqrt{\frac{k}{d}} .             \qquad (14)
```

Here the sum is Minkowski addition and $`B_2^d`$ is the Euclidean unit ball.

**Proof.** With probability tending to one every vector has norm at most $`2\sqrt{kd}`$. Each squared coordinate lies in $`[0,k^2]`$ with mean $k$, independently across coordinates. The bounded-sum estimate gives failure at most $`\exp(-18d/k^2)`$ per vector. This follows by the log moment argument in [the earlier path estimate](../pr-joint/many.md#2-counting-paths), since the second derivative is a tilted variance at most $`k^4/4`$. There are only polynomially many vectors.

For a fixed unit vector $z$ and uniform sign vector $e$, $`Y=\langle e,z\rangle`$ has second moment one and fourth moment $`3-2\sum_i z_i^4\le3`$ by expansion. The inequality

```math
     12Y^2-6-Y^4\le36\, [Y^2\ge1/2]
```

follows by completing the square above the threshold, and from the negative left side below it. Expectation and symmetry give $`\Pr[Y\ge 1/\sqrt2]\ge1/24`$. Requiring all $k$ independent hits gives $`\langle v_{uj},z\rangle\ge k/\sqrt2`$ with probability at least $`24^{-k}\ge n^{-1/4}`$. Consequently the probability a slot misses at every $j$ is at most $`\exp(-q n^{-1/4})`$. This calculation precedes the norm restriction.

For a fixed subset $J$ of size $f$ and this $z$, the chance at least half the slots miss is bounded by $`2^f\exp(-fq n^{-1/4}/2)`$. Take a Euclidean $`\rho`$-net of the sphere of size at most $`(1+2/\rho)^d`$, by disjoint balls around maximal separated points. Union bound over the net and at most $`(2b_0)^f`$ subsets for each $`f\ge m/3`$. The negative exponent dominates $`O((d+f)\log n)`$ uniformly since $`q n^{-1/4}\gg\log n`$ and $`f=\Omega(d)`$. Summing over the polynomially many sizes still gives vanishing probability.

Fix a realization satisfying both events. At a net point each hit gives a normalized projection at least $`4\rho`$, so average support over the subset is at least $`2\rho`$. Each support function is one-Lipschitz. Approximation by the net and convex separation give (14). All the masks, weights and slots have now been fixed, before any path is drawn. No random resource is used to answer a price.

## 3. Price of the change and optimized converse

Apply (14) to the surviving $`s'`$ slots of Section 1. For $`H\gt0`$, decompose $`s'\rho x/\sqrt H`$ into one vector from each $`K_u`$. By its definition each such vector is a signed sum of the unit directions with total absolute coefficient at most one. Use (13) and divide by the actual column norms, skipping zero vectors. This gives an exact solution in (11) with length per slot at most $`\sqrt H/(s'\rho)`$. Consequently

```math
        Z\le\frac{mH}{d s'\rho^2}
          \le \frac{384mH}{sk}
          \le \frac{384m}{Lk}
          \le \frac{384mdt}{Wk}.                                     \qquad (15)
```

For $`H=0`$ use zero coefficients. This proves (8). The middle estimate also applies with just **one** copy of each guard, using $s$ from that cheaper presentation and its own tree. At a given end $s$ measures distinct activations loose on the same terminal face. There is no guarantee on the number of these positions receiving a unit payment. The coefficients in (11) can be arbitrarily large.

**Lower direction.** Fix an arbitrary single exact presentation in the comparison window, with the mixed identity of [JOINT (14)](../pr-joint/many.md#1-what-one-list-has-to-do) and at most $`154W`$ positions. This includes every redesign of the two bodies just used, with the common matched terminal choices, all its actual multipliers and preimages. It also applies to a different pair with the same test, or the positive-side version on a polynomial pre-mask menu. For the grouped auxiliary solution use vanishing at zero average and the mixed equations. Any earlier group with positive multiplier has zero average at these ends. In every version the list at an end must be fixed before predecessor testing.

Here is the [scalar lower estimate](../pr-joint/scalar.md#1-one-vector-all-surviving-mixed-columns) in this notation. For independent bits of mean $`1/3`$, put $`\xi=A-\mathbf1/3`$. At a parent with at most $`n^j`$ menu entries, except with conditional probability at most

```math
      n^j(2^{-d/16}+308 W m\exp(-2v)),\qquad v=C_j\log_2 n ,
```

all entries simultaneously have $`H\ge d/6`$ and every offered column has $`|\langle \xi,d_{uj}\rangle|\le\sqrt v\|d_{uj}\|_2`$. The distance bound follows from the expectation of $`2^{-H}`$ and the second bound by the same bounded-sum estimate. Choose $`C_j`$ sufficiently large for conditional failure at most $`n^{-4}`$. On success, $`\langle \xi,x\rangle\ge H/3\ge d/18`$. Testing (11) and using Cauchy–Schwarz across positions gives $`|I(A)| Z\ge md/(324v)`$ for each menu entry and erasure. This uses no assumption on conditioning.

By successive conditioning the chance of failure on at least half the stages is at most $`2^t n^{-4\lceil t/2\rceil}`$. On a path the sets $`I(A)`$ are disjoint, so at most a quarter of the stages use more than $`616W/t`$ positions. Hence except on exponentially small path mass, at least a quarter of stages have $`Z\ge c_j mdt/(W\log_2 n)`$ for every allowed choice. Each individual presentation satisfies that estimate. The exceptional set can depend on the presentation. There is no union bound over presentations and no path selected simultaneously for all of them.

Thus for any fixed polynomial menu bound at least one and any fixed inverse-polynomial required path mass, minimize the achievable simultaneous upper bound in (11) over **one** presentation of width at most $`154W`$, its choices and the covered paths. On our fixed altered bodies the infimum is

```math
                 \Theta\!\left(\frac{mdt}{W\log_2 n}\right)
                 =\Theta\!\left(\frac{n^3}{W\log_2^2 n}\right).         \qquad (16)
```

The two bounds still apply if one allows any other exact pair in that window using the same common-column experiment. The upper bound uses the specified alteration. It does not give a small cost on every fixed unaltered body. At $W=P$ (16) is $`o(n/\log_2^3 n)`$ **if and only if** $`P=\omega(n^2\log_2 n)`$. If $W/P$ grows, substituting the actual factor $`154W/P`$ in the width estimate cancels the apparent gain. No hypothetical benchmark sequence is exhibited. A lower bound on that sequence cannot follow merely by making the mixed directions well distributed and then counting the inequalities used to do so.

## 4. Scope of the failure

[The supervisor's affine comparison](../../reports/2026-12-31-142300-sibling-cost.md) at `3836a7fe86a8` counts support appearances of vectors combining responses on **all sibling columns** into affine functions. This construction uses one array for all columns. It takes **different signed coefficients at different ends** in (11). Even though (7) gives a fixed direction whenever eligible, it is gated by a subset of leaves. In particular it is zero on ineligible ends. There is no affine response guarantee or upper bound on the number of appearances needed to obtain one. Nor does this price the old residual $`z'_\ell`$ by any multiplicity argument. The direction count, width and affine count cannot be added.

[CUT's grouped method](../pr-cut/groups.md) at `5c8009b115ef` enlarges a list of estimates before testing a predecessor and redistributes lengths on existing edges. [The earlier interpolation test](../pr-joint/spans.md) at `4986d61ab90c` changes the kernel while keeping every averaged payment fixed. The new list uses the extra positions in (6) and replaces actual duals at the stated seven rows per block. Zero off-list averages there force the new directions. The distinction matters for the scalar infimum. A ray cap with selected unit edges, different ends per step and a prescribed allocation is a separate question.

## 5. Checks

[Cost.lean](Cost.lean) checks the fourth-moment inequality and finite probability bound given the moments, rescaling, the sum of squared costs from the per-slot estimate, the width arithmetic and the cone inequality used in the two-column comparison. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](cost.py) checks 3,900 direction moment cases, 3,456 cofactor rows, 924 planar subset normals, 378 signed reconstructions and 162 width substitutions. The probabilistic construction, convex separation, geometric transfer and asymptotic conclusion are hand proofs. No independent verdict or priority claim.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint-02"
python3 -B "$p/cost.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Cost.lean")
node graph/github_math.cjs "$p/rate.md"
```
