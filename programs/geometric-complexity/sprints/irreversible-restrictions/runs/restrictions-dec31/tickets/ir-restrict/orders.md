# Counting faces that still project onto the full smaller hull

**RESTRICT · author argument · [signed](../../../../../../OBLIGATIONS.md)**
[Model and record test](../../../../SPRINT.md) · [Pinning theorem](pinning.md) at `fc6c2b88a8d5bd2a04b39dc77c5b2f3f0a6ab51b`

## Decision

Let $`1\le k\le m/2`$, $`n=m-k`$, $`r=D_m-D_n`$ and fix the retained $n$ labels. Count **all** faces of $`C_m`$ projecting onto $`C_n`$ on those labels and their pairs. This allows ties among completions, including extra winners on a small set of retained words. With binary logarithms, the count $N$ satisfies

```math
 \log N=\Theta(mk\min(k,\log m)).                              \qquad (1)
```

Even faces containing the entire zero pinning face on the discarded labels give the lower order. Let $s$ be the largest number of strict comparisons on **one** price exposing exactly that pinning face in any given graph for $`h_m`$. Then

```math
 G(n)\le M-s,\qquad s=\Omega(mk\min(k,\log m)),              \qquad (2)
```

where $M$ counts all physical binary maxima. The quantifier includes minima, all signed skips and reconvergent uses. As in the brief, take the homogeneous limit first. This gives a logarithmic gain over dimension when $`k=\Theta(\log m)`$. It reaches the scale of the current baseline after iteration. The upper bound in (1) shows why growing the family and using just its logarithmic cardinality cannot give a diverging gain over that baseline. It also holds if one counts across choices of the retained labels, at a factor at most $`\binom{m}{k}`$ in $N$. It does not bound actual losses from above or treat arbitrary linear projections.

## 1. An off setting with every payload free

For $`k\ge 2`$ use $`b=\min(\lfloor k/2\rfloor,\lfloor\log n\rfloor)`$ bits for an integer $`0\le v\lt B=2^b`$ and $`t=k-b`$ selector bits $`y_j`$ with sum $u$. Use $`l=\lfloor n/B\rfloor`$ disjoint blocks of $B$ retained bits, ignoring leftover bits. For each selector and each block choose an arbitrary permutation of positions $`0,\ldots,B-1`$. Write $`a_{ji}`$ for the position of $i$ in its block for selector $j$. Sum over used retained bits only. Maximize

```math
 -lv^2+\sum_i x_i\left(2v-\sum_{j=1}^{t}(2a_{ji}+1)y_j\right)
 -(2nB+1)\big(Bu(u-1)+(1-u)v\big).                          \qquad (3)
```

This is a legal quadratic. The term in large parentheses is at least one unless $`u=1`$ or $`u=v=0`$, so all other settings lose. With the switches and counter off the score is zero for **every** retained word. With only selector $j$ on, the best block score before subtracting $`v^2`$ is

```math
 \sum_{a=0}^{v-1}(2v-2a-1)=v^2 .
```

Every used bit is forced by the sign and each block selects its prefix of length $v$. Thus all these settings also win. The prefixes through length $`B-1`$ recover the entire order in each block, including its last entry. There are $`L=(B!)^{lt}`$ distinct faces. Since $`lB\ge n/2`$ and $`\log(B!)=\Theta(Bb)`$, this gives the lower half of (1). For $`k=1`$ use $`-y_1\sum_{i\in S}x_i`$ for all $`S\subseteq[n]`$, giving $`L=2^n`$.

This uses the odd increments in [the reviewed prefix argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. Compare [overlapping orders](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e`. Here the binary counter replaces the payload square so that every order shares one entire pinned copy. The block repetition matters when the counter is short.

## 2. One execution on the interior of one normal cone

Let $H$ be that pinning face and let $E$ be the space of prices constant on it, of dimension $r$. All the prices just constructed lie in its closed normal cone. Generic prices in the relative interior avoid kernels of every formal resolved gap nonzero on $E$. At such a price record all signs, including ties. Two distinct generic records have disjoint sets of compatible binary resolutions. Indeed in a shared resolution the forms vanishing at either generic price vanish on $E$ and hence at both. The remaining signs are fixed by the shared word. Each record allows at least $`2^{M-s}`$ binary words, so there are at most $`2^s`$ records. Every eligible price is a limit of generic interior prices with one such record, by density and finiteness.

For a fixed record choose any compatible binary resolution. It remains valid at every such limit by continuity. The only extra ties are among at most $s$ rows and are determined by a basis of the newly vanishing forms restricted to $E$. There are at most $r$ basis members. Their span recovers exactly which rows vanish, and the other signs persist. The ternary record determines the full directional derivative graph and hence the exposed face by all its supports. Therefore

```math
 L\le 2^s\sum_{i=0}^{\min(r,s)}\binom{s}{i}
   \le 2^s\binom{s+r}{r}.                                   \qquad (4)
```

The last inequality is Vandermonde's identity with the extra factors $`\binom r i\ge 1`$. At a generic price at least $r$ comparisons are strict by injectivity of the gap input matrix and triangular resolution. Consequently $`r\log(e(1+s/r))=O(s)`$ and (4) gives (2). For one discarded label the rank bound already suffices. This argument allows the actual row matrix to change arbitrarily from one cell to another within the given graph. Compare [the boundary packing test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/packing.md) at `85f24e283810b52202192252bb7704608827cd55`.

At a price attaining $s$ substitute the strict slots in the directional graph, retain and share every remaining tie, and feed the ordinary retained prices. There are no repairs. This one scalar graph handles all prices for $`C_n`$. It costs $`M-s`$ irrespective of which signs certify the other orders. Iterating for $`k=\lceil 2\log m\rceil`$ down to half size gives order $`m^2\log m`$. When $M$ is of order $`m^3/\log^2 m`$, the sufficient strict loss at a record of that scale would be of order $`m^2/\log m`$, beyond the estimate here.

**Two lifts.** For any $`Q,R=C_m+Q`$ consider generic interior prices for $H$ with locally fixed maximizing face of $Q$ in $E$. Let $J$ count the distinct such faces and $T$ be the maximum number of rows of a fixed lift of $R$ tight throughout the lifted winning face there. A limiting price retains that face upstairs. For each fixed choice among $J$ the interior positive face is fixed by addition, so at most $`2^T`$ different larger lifted faces can occur. Tight sets recover whole faces even with unbounded fibers by the averaging argument in [Section 5](pinning.md#5-one-price-one-graph-two-separate-costs). A positive face recovers the target face since $`p\in C_m`$ wins precisely when $`p+Q`$ meets the positive face. Therefore $`T\ge\log L-\log J`$. At a price attaining $T$ the two lifts restrict and project at cost at most their original total minus $T$. No bound on $J$ sufficient for (2) is assumed for arbitrary $Q$.

## 3. Upper bound by short lists with fixed moments

Put $`h=\lceil\log(n+1)\rceil`$ and $`a=2^h`$. Choose $n$ distinct nonzero binary vectors of length $h$. Evaluate their linear forms modulo two on all $a$ seeds. This [standard pairwise independent construction](https://www.cs.cornell.edu/courses/cs6815/2022fa/lec4.pdf#page=2) has balanced columns and every pair of columns takes all four values equally often by independence of the two forms. Allow every translate by a fixed binary word, so any given retained word can be the first row. In each row append any $k$ bits, independently across rows. Sum the $a$ full correlation vectors, then discard the retained singles and pairs, whose sums are fixed. The remaining $r$ coordinates are integers in $`[0,a]`$. Take the convex hull of **all** such sums in those coordinates.

Every face counted by $N$ induces a face of this one polytope. The original price evaluates on each list up to a fixed additive constant by the omitted-coordinate identity. The sum of $a$ optimum scores is achievable since each retained word can be completed. Thus a list wins exactly when all its rows win. Each individual original winner occurs in such a list by translation and completion of the other rows. Two different original faces therefore have different winning sum faces.

By [the reviewed sum encoding, part 4](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) adapted to this grid, the number of faces is at most

```math
 (1+(r+1)a)^r .
```

Indeed take affinely spanning vertices of each face and repeat one up to list length $`r+1`$. Equal sums imply the same average, so every term in either list belongs to both faces by the supporting equalities. The two faces coincide. This proves $`\log N=O(mk\log m)`$ uniformly.

## 4. Short registers

It remains to sharpen the bound when $`k\le(\log m)/4`$. Use [the pinning theorem, Section 2](pinning.md#2-a-common-quadratic-on-the-retained-words). There is a set of $`c\le 8(2^k-1)`$ retained positions meeting every nonzero retained pair. Indeed the stated subcube with auxiliary bits fixed leaves all other retained bits free at constant score. Call the $c$ bits $z$ and the $k$ auxiliary bits $y$. The score on the other retained bits is affine with fields

```math
 f_i(z,y)=a_i(z)+w_i\cdot y
```

for affine $`a_i`$. For each $z$ choose $`y_z`$ completing at least a $`2^{-k}`$ fraction of all outside words to winners. There are at most $k$ nonzero fields there. Select a basis of the vectors $`(1,z,y_z)`$ from this list. At most $`k(1+c+k)`$ outside indices have a nonzero field on some basis member. Put these exceptional bits with $z$ to form an enlarged set of $`p=O(k2^k)`$ retained positions.

For all other indices $i$ the field vanishes on the whole span of that basis. From just the basis, choose for each $z$ the first $`d_z`$ in binary order for which $`(1,z,d_z)`$ belongs to the span. Such a value exists. Then

```math
 f_i(z,y)=w_i\cdot(y-d_z).
```

The ordering with ties of $`w_i\cdot y`$ over the auxiliary words specifies every field sign, in $`O(k^2)`$ bits per index. Indeed this is the sign pattern of at most $`4^k`$ linear forms in $k$ variables. A basis of at most $k$ zero forms specifies the flat. On that flat $H$ hyperplanes have at most $`\sum_{j=0}^k\binom H j`$ open cells, by inserting them one at a time and charging split cells to the induced arrangement on the new hyperplane.

It remains to record which joint words on the enlarged set and register actually attain the optimum after maximizing the other bits. Write $u$ for the enlarged word, including $z$. The maximized score minus the optimum is of the form

```math
 R(u,y)+Z(y,d_z),\qquad
 Z(y,d)=\sum_{i\ \mathrm{outside}}[w_i\cdot(y-d)]_+ .
```

Here $R$ is quadratic including a constant. No pair connects a new exceptional bit to a remaining outside bit. Allow independent real entries in $Z$. There are at most $`1+D_{p+k}+4^k`$ parameters. A basis of those evaluation rows giving zero, chosen from at most $`2^{p+k}`$ words, recovers exactly the full zero set by taking its span. The field signs then recover every winning word, even with ties. The choices of the two index sets, the first basis and the final zero basis cost in total

```math
 O\big(k2^k\log m+(1+c+k)^2+(1+p+k)(1+D_{p+k}+4^k)\big)
   = O(mk^2)
```

in this range. Adding the orderings proves (1). The proof counts faces and allows many encodings for one face. It supplies no upper bound on strict work.

## Coverage

[Orders.lean](Orders.lean) checks the odd sum, the block maximum as a sum of positive parts and the witness transfer from equality of optimum lists to individual winners assuming the through-word and completion properties. Lean 4.19.0 uses `propext`, `Classical.choice` and `Quot.sound`. [orders.py](orders.py) tests 192,752 scores in three small experiments, with 64, 576 and 19 distinct faces respectively, and all 2,046 translated designs through ten retained bits. Counting, genericity, pinning applications, lift and circuit arguments are by hand. This is an author candidate. Independent review and priority are open.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict
python3 -B "$d/orders.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Orders.lean")
node graph/github_math.cjs "$d/orders.md"
```
