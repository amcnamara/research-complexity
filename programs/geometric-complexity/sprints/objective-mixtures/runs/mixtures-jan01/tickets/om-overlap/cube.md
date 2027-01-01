# Restoring the losses in the unit Hamming example

**Candidate comparison for [slack](../../../../../../OBLIGATIONS.md).** On the direct prices of [the mixture test](../../../../MODEL.md), the single-slot version of the [winning-swap cube](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md#7-a-restricted-table-with-linear-cost-and-width-one) takes $`O(D)`$ inequalities and factors at pure prices even with every losing column restored. The Hamming offset has **unit** scale. At equal mixtures of just two disjoint masks this same body needs at least $`(3/2)^r`$ positive factors. Even the old one-hit columns suffice. At each anchor these factors must be inactive on the anchor row. This says nothing yet about the minimum over redesigned bodies.

## Checks on the model

Here and in the source comparisons the repository pin is `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. Take $`r=\lfloor n/12\rfloor\ge1`$, $k=3r$, $`D=n(n+1)/2`$. The target word $x$ has bits $s,t$, a set $V$ on the $k$ labels and arbitrary ignored bits. For $`j=|A\cap V|`$ the pure loss is

```math
 H_A(x)=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j),
 \qquad g(h)=(h-1)(h-2)/2.
```

Substitution uses $`s^2=s`$ and $`t^2=t`$. This is nonnegative on all integer arguments, with the all-zero word tight. Hence support stays zero on the entire simplex, and the target losses average exactly. In a real lift of $`C_n+Q`$ take a preimage at each word plus each vertex of $Q$. Finite attained support supplies a dual multiplier at every mixture, by linear programming duality. Equations give zero residual and the support leaves no constant excess at a maximizing preimage. Unbounded fibers and simultaneous maximizers do not affect this. Thus the same slack columns work for every row, proving $`B(n)\le V(C_n)`$. The direction of that inequality prevents importing a lower bound for $`V(C_n)`$.

For the older **fixed order** use only the [specified extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices). Both linear maps from ambient directions to readings indexed by $A$ have the same image. For the direct one the coordinates $`t,tv_i,v_iv_j`$ give constants, singles and distinct products of mask bits. For the older one the displayed coefficients plus a common exposing penalty give inclusion in this space. Subtracting the common tight second-part point from each second-part word realizes the direct word readings up to the agreed loss sign. Words of weights one and two span the moment space by subtraction. This gives the reverse inclusion. A linear section of each reading map on the image transports the other body without increasing its lift size. Mixture deficits are preserved on its points, and image vertices can use fixed preimages. Duplicating second-part columns gives the direct table. In the reverse direction copy the zero-word columns for the first part and add one row-independent target term for its fixed losses. This proves $`B\le\widetilde B\le B+1`$ for those layouts only. Neither a given body in its original coordinates nor simultaneous orders are preserved.

## One cube with every column

Use $`d=k+\binom k2`$. For $`a_i=1_{i\in A}`$ let $w$ list the $a_i$ and $`a_i a_j`$ for $i\lt j$. Map the unit cube into the price space by sending coordinate vectors to

```math
 d_i=e_t+2e_{tv_i},\qquad d_{ij}=e_t-2e_{v_iv_j}.
```

These vectors are independent. Their direct readings are $`2w-\mathbf1`$ coordinatewise. The resulting $Q$ costs at most $2d$ inequalities and its pure support loss at code $`z\in\{0,1\}^d`$ is $`\|w-z\|_1`$. No consistency of the code is required.

Write $`h=t(1-s)`$ and let $\ell$ list $`(s-t)1_{i\in V}`$ and $`1_{\{i,j\}\subseteq V}`$. Set $`P=h+z\cdot\ell`$. On a pure row the desired entry is

```math
 P+\sum_l\left[
 w_l(1-z_l)(1+\ell_l)+(1-w_l)z_l(1-\ell_l)
 \right].                                                     \qquad (1)
```

The only possible negative term is $P$, and only when $`(s,t)=(0,1)`$. In that case put $`U=\{i\in V:z_i=1\}`$ and let $e$ count present pair bits within $V$. Then $`P=1-|U|+e`$. Fix a maximal set of disjoint pairs within $U$ with $`z_{ij}=0`$. This choice uses the column alone. For each such pair the three terms at its two singles and pair are

```math
 2(1-a_i)+2(1-a_j)+2a_i a_j
     =2+2(1-a_i)(1-a_j).
```

Replace these terms and add the two constant units to $P$. If there are $p$ pairs and $`u=|U|-2p`$ unmatched elements, every pair of unmatched elements is present. Thus $`e\ge\binom u2\ge u-1`$ and $`P+2p=1-u+e\ge0`$. No original term is used twice.

The dictionary of row functions consists of $1$, the $2d$ functions $`w_l,1-w_l`$ and the $`\binom k2`$ functions $`(1-a_i)(1-a_j)`$. All column coefficients are now nonnegative. Interpolate in $z$ to cover the entire cube if desired. On an old one-hit column with consistent code $`z=w_{A'}`$ and $`|A'\cap V|=1`$ we have $P=0$ and no replacement. The same holds on the zero-word anchor. Thus the original winning-swap entries and their mixed changes in the original factors survive unchanged, with zero new coordinates there. This proof retains the unscaled cube, whereas the [previous complete-column construction](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md#coefficients-that-do-not-come-from-labels) used large discrepancies to pay for a failed consistency check.

## Which rows break this completion?

Fix any $A$, a pin $`p\in A`$ and split its complement into two sets $U,F$ of size $r$. For every $`J\subseteq U`$ pad $J$ to $B$ of size $r$ from $F$. For every $`Y\subseteq U`$ use the word with $`(s,t)=(0,1)`$ and $`V=\{p\}\cup Y`$ at the **same** negative code $`w_A`$. These are old one-hit winners at $A$.

At $`(1-\alpha)u_A+\alpha u_B`$ for $`0\lt\alpha\le1/2`$, every coordinate preference still permits $`w_A`$. At equality all disagreeing coordinates tie and the cell across the tie favors $`w_B`$. The entry at the old column is exactly

```math
                    \alpha\,g(|J\cap Y|).
```

Hence the joint width on even the midpoints is at least $`(3/2)^r`$. Indeed each factor covers a rectangle avoiding singleton intersections and together they cover all $3^r$ disjoint entries. Each such rectangle contains at most $2^r$ disjoint entries by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). For completeness, project the disjoint entries with last bits $00,10,01$ to collections $D_0,D_1,D_2$. The last two cannot intersect by crossing their lifts. Both $`D_0\cup D_1`$ and $`D_0\cup D_2`$ lie in the disjoint entries of admissible shorter rectangles by fixing one last bit zero. Their two sizes sum to at least the original size. Induct from one entry.

Every index positive in the coefficient vector at $A$ vanishes on every chosen column. Consequently at least $`(3/2)^r`$ **other** indices are required in any simultaneous factorization including $A$. This holds for every choice of corrections in the signed kernel in [equation (3)](../../../../MODEL.md#the-exact-subtraction-problem). It would be invalid to add these counts over $A$. For arbitrary $Q$ the same proof applies if one fixed point wins at $A$ and at some positive parameter for each $B$, with parameters allowed to vary by row. Such a point exists for sufficiently small parameters if $A$ exposes a unique vertex. The proof gives no reason to assume it exists at a tied anchor. Compare the [earlier balanced perturbations](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md), which preserve individual frequencies on two different bodies.

## Verification

[Cube.lean](Cube.lean) checks the direct identity, coordinate expansion, missing pair identity, final count from clique size and midpoint signs. Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](cube.py) checks 370,944 pure entries, including all 64 codes at $r=1$ and 95 selected codes at $r=2$. It also checks the two optimizer signs and 27,300 scaled target entries at quarter increments for $`1\le r\le6`$. The matching argument, width and geometric implications are hand proofs. No independent verification or priority claim.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-overlap
python3 -B "$T/cube.py"
node graph/github_math.cjs "$T/cube.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Cube.lean")
```
