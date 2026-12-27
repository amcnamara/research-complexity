# When the number of labels is close to the word length

**Candidate for the decoder obligation.** In the [exact model and box formulation](square.md) write $M=t+s$ for the label budget, usually $M=2^p$. Use $K$ for the optimal maximum projection size and $Q$ for the optimal common report in bits. If $M\le t$, then $K=h$ and $Q=bh$. Otherwise take $s\ge1$ and $t\ge3s-2$. Put

```math
D=2M-3(s-1),\qquad R=\left\lfloor 2h/D\right\rfloor,\qquad
H(r)=Mr-(s-1)\left\lfloor 3r/2\right\rfloor .
```

* If $h\ge H(R)$, $Q=bK=b(h-R)$. This includes all even $R$, all $s\le2$, and all $h$ for which the rounding slack absorbs the odd correction.
* Otherwise $R$ is odd and $b(h-R)\le bK\le Q\le b(h-R+1)$. When $R=1$, $Q=bK$ regardless of which endpoint is attained. The [integer refinement](#integer-refinement) also proves $Q=bK$ for **all** $h,b$ whenever $`t\gt(s-1)\binom{2s+1}{3}`$ in the stated range.
* At $s=2$ the best cyclic interval cover can be strictly worse. With $M=8$, $t=6$, $h=13$ the individual and common optima are $11b$. Any cover restricted to cyclic intervals in the respective coordinates costs at least $12b$. This separates two design constraints. It does not give a gap between the two optimized costs.

## Lower bound over all partitions

A box of width at most $h-r$ omits at least $r$ symbols in each coordinate. Fix exactly $r\ge1$ of them for each label and coordinate, enlarging the boxes. Duplicate boxes to use $M$ labels if needed. For each coordinate $u$ and symbol $x$, let $L_u(x)$ be the labels omitted by that symbol. Each label belongs to exactly $r$ sets in each coordinate, counting symbols with multiplicity. Covering means that choosing one symbol in each coordinate can never omit all labels.

A group of $g$ labels in one $L_u(x)$ saves $g-1$ coordinates compared with omitting those labels one by one. Disjoint groups on distinct coordinates with total saving at least $s$ contradict covering. Indeed, after picking their symbols, assign every remaining label a distinct unused coordinate and a symbol omitting it there. This also proves the case $M\le t$.

Take any available group of size $g\ge3$, remove those labels and that coordinate and continue on the remaining labels. If at any point the total saving reaches $s$ we are done. Otherwise write $m,n,j=m-n$ for the remaining numbers of labels, coordinates and required saving. At each removal $j$ drops by $g-1$ and $n$ by one, so $n\ge3j-2$. At termination every remaining symbol omits at most two remaining labels.

For each remaining coordinate, form the loopless multigraph with one edge per symbol omitting two remaining labels. It has maximum degree at most $r$ and at least $mr-h$ edges by counting the $mr$ incidences. Two established results apply.

1. [Shannon, 1949, p. 148](https://doi.org/10.1002/sapm1949281148) partitions the edges into at most $`S=\lfloor3r/2\rfloor`$ matchings. The integer floor matters. See also the [modern multigraph statement](https://arxiv.org/abs/2307.06579v3).
2. [Aharoni, Berger, Chudnovsky, Howard and Seymour, v5, Theorem 1.9](https://arxiv.org/pdf/1611.03648v5#page=2) give a rainbow matching of size $j$ from $3j-2$ matchings of size $j$ in a general graph. The matchings may repeat. Choose one matching of size $j$ per coordinate when possible, ignoring multiplicities within it. The common host is the simple graph on the remaining labels. A rainbow matching gives $j$ disjoint pairs on distinct coordinates. [Aharoni, Briggs, Kim and Kim, v2, Theorem 1.9](https://arxiv.org/pdf/2004.07590v2) reduce the number to $3j-3$ for $j\ge3$. We keep one uniform threshold including $j=2$.

Consequently $mr-h\le (j-1)S$, or the required rainbow matching would exist. Restoring a group of size $g$ increases the label incidence count by $gr\le (g-1)3r/2$. Summing gives

```math
Mr-h\le (s-1)3r/2,\qquad r\le R.
```

The last step charges the whole group, since other coordinates may assign all of its symbols to additional labels. In particular one cannot replace $3r/2$ there by $S$ for odd $r$ without another argument.

## Construction with one decoder

Assume $h\ge H(r)$, with $r\ge1$. Make $s-1$ disjoint triangles on the labels and keep the remaining $M-3(s-1)$ labels single. Use the same omission sets in every coordinate. Give each single label $r$ private symbols that omit it. For each triangle allocate $3d+2e$ fresh symbols where $r=2d+e$ and $`e\in\{0,1\}`$. Give each pair of vertices $d$ symbols omitting that pair. If $e=1$, add one symbol omitting the first pair and one omitting the third vertex. Unused symbols omit nothing. Each label misses exactly $r$ symbols. The count consumed is

```math
(M-3(s-1))r+(s-1)\lceil 3r/2\rceil=H(r).
```

Omitting a triangle requires at least two coordinates, so omitting everything would take at least $M-(s-1)=t+1$. The boxes cover. Assign each supplier word any surviving label.

There is one binary $r$ by $h$ matrix whose columns on the missing set of **each** label form a basis. For each single label use the standard basis. For each triangle take the three pair classes in order, with columns respectively $e_i$, $e_{d+i}$ and $e_i+e_{d+i}$ for $1\le i\le d$, where the subscripted vectors are standard basis vectors. Every vertex uses two classes, which supply a basis on the first $2d$ coordinates. Give both extra symbols the last unit vector if $r$ is odd. Zero columns suffice elsewhere.

Use the kernel words as the binary array. Given any pattern on a label's $h-r$ present symbols, the $r$ missing entries are uniquely determined by the zero syndrome. Thus the same $2^{h-r}$ rows suffice for every label. Take independent copies for the $b$ bit positions, sending exactly $b(h-r)$ bits. For $r=0$ use the full table. This proves the first two bounds because $2H(r)=Dr+(s-1)(r\bmod 2)$. If $R=1$ and $K=h-1$, the even-parity array projects onto every proper subset. If $K=h$ use the table.

## The cyclic interval restriction

Set $s=2$, $t\ge4$. Suppose each box side lies in an interval of length $h-r$ in a common cyclic order for that coordinate. Enlarge it to that interval. The missing sets are cyclic intervals of length $r$. Assume $r\ge1$. The lower bound already gives $h\ge(M-3/2)r\gt3r$.

In each coordinate the intersection graph of missing intervals has no triangle. Three pairwise intersecting intervals leave some point outside their union, so cutting there gives three line intervals with a common point. One symbol would omit all three labels and save two coordinates. If $h\lt(M-1)r$, after deleting any one vertex there is still an intersecting pair by counting. A triangle-free graph of this kind has two disjoint edges, since a nonempty pairwise intersecting family of edges without a triangle has a common endpoint. The rainbow theorem with $j=2$ gives two disjoint pairs on distinct coordinates, a contradiction.

Hence the best possible $r$ for these interval covers is $`\lfloor h/(M-1)\rfloor`$. Attain it using only $M-1=t+1$ labels with disjoint missing intervals and the single-label matrix construction. For arbitrary boxes the optimum is $`\lfloor 2h/(2M-3)\rfloor`$. At fixed $M$ the difference grows linearly with $h$. The array still adds zero bits to the unrestricted optimum.

## Integer refinement

Here is a sufficient dimension bound for recovering the odd rounding loss. We show for $r\ge2$ that $h\lt H(r)$ is impossible when $`t\gt(s-1)\binom{2s+1}{3}`$.

First remove groups of size $g\ge4$ as above. For $r\ge2$, $gr\le(g-1)S$ since $S\ge4r/3$. Thus the strict inequality $mr-h\gt(j-1)S$ persists, as does $`n\gt(j-1)\binom{2j+1}{3}`$. Stop if the saving suffices. Otherwise all remaining groups have size at most three.

Fix one remaining coordinate. Temporarily allow repeated use of it. There is a collection of disjoint groups in this coordinate with total saving at least $j$. To see this, repeatedly take an available triple and remove its labels **and the one symbol chosen for it**. That symbol omitted exactly those three remaining labels. The incidence excess drops by $3r-1\le 2S$. Every surviving label still has all $r$ omissions. When only pairs and singletons remain, Shannon's bound yields a matching providing the rest of the saving. Trim the final group if necessary to obtain exactly $j$.

We now turn these separate collections into a single collection on distinct coordinates. For each starting coordinate $u$, try replacing its groups one at a time by groups of the same size from any as yet unused coordinate, keeping them disjoint from all other current groups. A replacement may reuse the starting coordinate once. Success gives the forbidden saving. If every attempt fails, record for each $u$ its first unreplaceable original group $A_u$ and the union $B_u$ of its other current groups. They are disjoint, $`2\le |A_u|\le3`$, and $`|B_u|\le 2(j-1)`$ because every group costs at least one unit of saving. For each $u$, at most $j-1$ indices $v$ can have $A_v$ disjoint from $B_u$ **and of the same size** as $A_u$. Such a $v$ must already have been used for a replacement.

Suppose $j\ge2$. In a random order of the labels, mark $u$ when all of $A_u$ precedes all of $B_u$. For fixed group size $g$, the other groups have total saving $j-g+1$, so $`|B_u|\le 2(j-g+1)`$. The marking probability is at least $`1/\binom{2j-g+2}{g}`$. If there are marked indices of that size, take one whose last element of $A_u$ is latest. All marked $A_v$ of that size avoid $B_u$, so at most $j-1$ are marked. Taking expectations, adding the two sizes and applying Pascal's identity gives

```math
n\le(j-1)\left(\binom{2j}{2}+\binom{2j-1}{3}\right)
\le(j-1)\binom{2j+1}{3}.
```

At $j=1$ one group already suffices. This contradicts the maintained strict bound and proves the refinement. Applied with $r=R\ge2$ in the odd rounding band, it forces $K=h-R+1$, which the construction attains with $Q=bK$.

## Scope, comparison and checks

For arbitrary integer $M=t+s$ in the indicated linear range, a consequence for [Kopparty and Sha, *Small Shadow Partitions*, v1, Section 3.2](https://arxiv.org/pdf/2410.22040v1#page=7) is the exact one-dimensional projection optimum on the continuous unit cube, $`\rho_{t,1,M}=1-2/D`$, for measurable projections. Their Theorem 3.6 gives an iterated ceiling lower bound. At $(t,M)=(6,8)$ it allows width $5/6$ (the iterates are $2,3,4,5,6,8$), whereas the exact optimum is $11/13$. The finite bound transfers by grouping points of each coordinate by their memberships in the finitely many projections. Approximate the masses by multiples of $1/h$ summing to one using only present types, for arbitrarily large $h$. Every tuple of present types belongs to a common label because representatives form a covered point. The resulting discrete boxes cover, with normalized widths converging to the original widths. Conversely thicken the finite construction at $h=D,r=2$ into equal half-open cells, including the last endpoint. This gives the stated optimum. The comparison concerns one-dimensional shadows, separate from their main result on codimension one.

The permutation argument is a set-pairs count. [Pohoata, Sauermann and Zakharov, v2, Theorems 1.2 and 1.3](https://arxiv.org/pdf/2212.07580v2#page=2) discuss rainbow matchings with uniform edge size and fixed matching size. Here sizes two and three can occur in the same collection, and the objective is total saving. We claim no improvement for uniform hypergraphs. The triangle construction uses known linear algebra and the converse uses established edge coloring and rainbow matching in the exact forms above. The proposed contribution is their application to the optimized projections and one common decoder. Priority unresolved.

[Replay](triangles.py) with `python3 -B triangles.py` checks the reachable unions and ranks of 98 explicit covers, the 2048 binary words at $(8,6,13)$ in label, coordinate and alphabet order, and 64000 rounding cases. The converse and the continuous consequence are hand deductions. No independent or formal verdict on these steps.
