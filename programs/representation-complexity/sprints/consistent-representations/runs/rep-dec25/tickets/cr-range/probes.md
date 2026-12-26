# Two outside assignments force many scales in the same amplitude

**COINS · cr-range · 26 December 2026 UTC · simulation.** I get a necessary condition on the **outputs of any small target**, even after changing the tree, rotating the amplitude vector and splitting its energy into groups. It rules out a polynomial sum of separately rescaled approximations with a bounded range of conditional ratios on the target tree. It leaves open general signed amplitudes with unrestricted ratios.

## Statement

At a rooted tree edge write $x$ for all the bits below it and $y$ for the others. Given a nonnegative function $H$ and two fixed outside assignments $`y_+,y_-`$, look at the positive ratios

```math
\frac{H(x,y_+)}{H(x,y_-)}
\quad\text{over rows where both values are positive.} \qquad (1)
```

Row factors cancel. Column factors rescale the entire set by one constant. Say the ratios are separated by a factor $D$ on a set of rows if any two of them, larger over smaller, have quotient greater than $D$.

For each integer $`s\ge2`$ put

```math
k=8s^2,\quad b=24s+1,\quad d=kb,\quad n=2d-1,\quad
W=2^{b+1},\quad B=2^{2^b},\quad \Lambda=B^{1/4}.
```

There is an explicit Boolean width-two nonnegative train $P$ of length $n$ with positive rational tables, one bit per position and independently selectable mixing between all consecutive data positions, with this property.

* Allow **any** rooted binary target tree on the bits. Suppose $Q$ has flattening rank at most $`2^s`$ at each edge, and $`P/\Lambda\le Q\le\Lambda P`$ pointwise. In particular one can take $`Q=\sum_j f_j^2`$ for a compatible family of signed real amplitudes with at most $`2^s-1`$ total expanded edges.
* Partition the energy however desired, $`Q=\sum_{j=1}^m H_j`$ with $`H_j\ge0`$, $`1\le m\le 2^s`$. The functions need no circuit restriction of their own. This includes the individual squared amplitudes, squared norms after grouping them, any fixed orthogonal change of basis before grouping, and even input-dependent divisions of the mass among the $m$ functions.
* For **one and the same** $`H_j`$, at **at least** $`3s`$ different edges, there is a pair of fixed outside assignments per edge for which (1) has at least $`2^{4s}/(4m^2)\ge2^{2s-2}`$ values separated by a factor $`B^2`$. Both entries on every selected row are at least a $`1/m`$ share of $Q$ on their respective inputs.

In particular, for any polynomial-size exact compatible sum, some **single real amplitude** exhibits this conclusion for its squared values. Taking absolute values of the amplitude instead gives separation by $B$. The sizes and separation factors depend on length alone. The source has $`O(n)`$ edges but no polynomial bit-length promise.

The target edge implication uses [Loconte, Mengel and Vergari, Definitions 1–4](https://arxiv.org/pdf/2408.11778v3#page=2). Use the actual DAG after compatible multiplication and charge the final sum. At a proper subtree stop at gates of precisely that scope. Every product above it sends the scope through only one child. Collection through sums and products therefore expresses the output as a sum of inside gate functions times outside functions. Sharing only collects more coefficients on the same gate. With $S$ reachable edges there are at most $`S+1`$ such gates. A full-scope sum with explicit output links has at most $`S+1`$ terms, also covering the single-term case. Even if copies of a root share an edge after collecting repeated terms, their proportional squares may be grouped. The proof only uses this rank consequence and the number of groups.

## A positive source with a product restriction

Make $k$ consecutive blocks of $b$ data bits, with one mixing bit between every two successive data bits, also across block boundaries. Use all-ones vector boundaries. At local index $`i=0,\ldots,b-1`$ encode a data bit by a sign $`\sigma_i\in\{-1,1\}`$, and put $`w_i=W+2^i`$. With $J$ the two-by-two all-ones matrix, $I$ the identity and $`\epsilon=B^{-10nW}`$, the data table and two mixing choices are respectively

```math
\begin{pmatrix}
 B^{\sigma_i w_i}&0\\[0pt]0&B^{-\sigma_i w_i}
\end{pmatrix}+\epsilon J,
\qquad I+\epsilon J,
\qquad J+\epsilon I .
```

Each square matrix here is strictly positive and invertible. Absorb boundary vectors at the ends. Ordinary matrix multiplication with a table per bit gives the linear-size smooth monotone prefix circuit.

Pin the first mixing choice within blocks and the second between blocks. For this restriction write $`P_*`$ for the value at $`\epsilon=0`$. Then

```math
P_*=\prod_{\text{blocks}}\left(B^z+B^{-z}\right),
\qquad z=\sum_{i=0}^{b-1}\sigma_i w_i,
\qquad P_*\le P\le 2P_* . \qquad (2)
```

The first equality uses $`J=\mathbf 1\mathbf 1^\top`$. The comparison follows by expanding each path. With at most $`2^{n+1}`$ paths and at most $`2^n`$ terms per path, the sum containing at least one perturbation is bounded above by $`2^{2n+1}\epsilon B^{2nW}\lt1`$. Every old entry is at most $`B^{2W}`$ and $`P_*\ge1`$. We will only need (2) on this pinned slice. The other settings are free in the original task.

## Finding many useful cuts of any small target

At an edge that splits the data of $q$ blocks, choose, independently per split block, a common sign for all its inside bits and another common sign for all its outside bits. Fix the remaining data. In (2) each split block gives a two-by-two matrix with equal diagonal entries and equal off-diagonal entries. If the two sides have weight sums $u,v$ then the off-diagonal over diagonal ratio is

```math
\frac{B^{u-v}+B^{v-u}}{B^{u+v}+B^{-u-v}}
\le 2 B^{-2\min(u,v)}\le 2 B^{-2W}.
```

Thus on this $`2^q`$ square submatrix of $Q$, the sum of off-diagonal entries in each row divided by its diagonal is at most $`2\Lambda^2\,2^q\,2B^{-2W}\lt1`$ since $`q\le k`$. Strict diagonal dominance gives rank $`2^q`$ by testing the coordinate of largest absolute value of a putative kernel vector. Consequently $`q\le s`$. No exact rank is inferred by taking a limit of approximations.

Use the minimal connected hull of each block's data leaves in the target tree. An edge is used by at most $s$ hulls. An internal vertex in a hull touches at least two used edges of that hull, so at most $`3s/2`$ hulls pass through any internal vertex. A leaf belongs to at most one. The hull argument is related to [the slot selection for the branching test](../cr-segments/tree.md#sparse-intersections-and-descendant-branches) at `d6bc201b5d7e08d0cfdb7e3414dd88030d3e4b81`. Here we can select deterministically. Pick a remaining hull whose highest vertex is deepest. Every remaining hull intersecting it contains this vertex, since both highest vertices are ancestors of any intersection point. Keep the chosen hull and delete it and its neighbors from further consideration. At most $`2s`$ are removed per selection. Retain $`4s`$ mutually disjoint hulls.

In each retained block choose an edge with between $`b/3`$ and $`2b/3`$ of its data bits below it. Descend through the child with more of those bits until first at or below the upper threshold. This edge is in the block hull. There are at least $`8s`$ data bits inside and at least one outside. The chosen edges are distinct. Order them with descendants before ancestors. **No data of a later chosen block are inside an earlier chosen subtree.** Otherwise its hull would cross the earlier edge since its own chosen edge is outside that subtree. This is the point of the ordering, including for very unbalanced trees.

## Two settings of one outside bit

At each chosen block take $`8s`$ inside data bits and split them into $`4s`$ pairs. Give opposite signs to the two members of each pair, choosing the orientation independently. This gives $`N=2^{4s}`$ rows. Choose one outside data bit as a probe, say at index $p$. Give fixed signs to the remaining $`b-8s-1`$ bits, half of each sign. All bits outside the selected blocks are fixed. Before inserting the probe the block sum is

```math
r=\sum_{i\ne p}\sigma_i 2^i,\qquad |r|\lt W/2 .
```

The common $W$ offsets have canceled. The $N$ values are distinct by uniqueness of subset sums of powers of two, and any two differ by at least two. With probe signs plus and minus, the two exponents are $`w_p+r`$ and $`-w_p+r`$. Their respective absolute values differ by $`2r`$.

Draw all the row choices and all the probe signs independently and uniformly. Call a point good for group $j$ when $`H_j\ge Q/m`$. Choose a group with good probability at least $`1/m`$, possible since these good sets cover the product. Keep just this group and write $G$ for its good set.

A stage is useful if, after some fixed past, there are **two fixed futures**, one for each probe sign, with at least $`N/(4m^2)`$ common good rows for that stage. A past or a future specifies both rows and signs of all its stages. The earlier ordering means all the future choices are outside the current subtree. Thus these really are two assignments of the exterior, independent of the current row. The fixed past supplies identical values for all other inside bits. It remains to show many stages are useful.

## A counting lemma for fixed futures

Let $`D_i`$ be the maximum conditional density of $G$ after fixing the first $i$ stages. These numbers are nondecreasing by averaging, start at least $`1/m`$ and end at one. At a non-useful stage $i$ fix any past and write $`a_x,b_x`$ for the fractions of futures good at row $x$ with plus and minus probes. Both are at most $`D_i`$. Averaging over two independently drawn futures gives

```math
\mathbb E_x a_x b_x\le \frac1{4m^2}\le \frac{D_i}{4m}.
```

Now expand $`(D_i-a_x)(D_i-b_x)\ge0`$, average and divide by $`D_i\gt0`$. Taking the best past gives

```math
2D_{i-1}\le D_i+\frac1{4m}. \qquad (3)
```

So the excess above $`1/(4m)`$ at least doubles at every non-useful stage, and never decreases elsewhere. If there are $h$ such stages, $`2^h\cdot 3/(4m)\le1`$, whence $`h\le s`$. At least $`3s`$ stages are useful. No independent success events for the chosen group were assumed.

## From simultaneous success to separated ratios

At a useful stage the other blocks in the two completions contribute a fixed positive quotient $C$ to $`P_*`$. By (2), the approximation guarantee and goodness, the group ratio on every common good row lies in

```math
\left[
\frac{C B^{2r}}{4m\Lambda^2},
\ 4m\Lambda^2 C B^{2r}
\right] . \qquad (4)
```

Indeed the within-block quotient is between $`B^{2r}/2`$ and $`2B^{2r}`$, and on good inputs $`P_* /(m\Lambda)\le H_j\le 2\Lambda P_*`$. The quotient between separated rows is at least $`B^4/(16m^2\Lambda^4)\gt B^2`$. This proves the statement.

## Verification status

[Probes.lean](Probes.lean) proves the independent averaging equality, the finite weighted inequality underlying (3), and the doubling contradiction at $`2^h\ge2m`$. The code takes the two good indicators as real functions whose means meet the given bounds. It assumes those bounds. The source estimate, rank and tree arguments, interpretation of the conditional densities and (4) are hand proofs. From the repository root, with the pinned sibling Mathlib packages built, run

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-range
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Probes.lean")
```

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for `bad_step` and `too_many`. Candidate result pending independent review. No priority claim.
