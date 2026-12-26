# One estimate versus two on the same optional-switch source

**COINS · cr-switch · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** There are positive rational data tables in the assigned family, on $n$ data bits with all $`n-1`$ switches, with these simultaneous properties.

* A list of compatible real squares gives the **exact** weight $P$ on every word using $`O(n^{41})`$ expanded edges.
* The sum $Q$ of **two** polynomial-size smooth deterministic nonnegative circuits on the same prefix tree satisfies $`P\le Q\le 2P`$ everywhere.
* **One** structured unambiguous estimate needs $`2^{\Omega(n)}`$ edges even with a free choice of binary tree and orders and with multiplicative error as large as $`2^{2^{n/49}}`$ in either direction. This includes smooth deterministic structured-decomposable nonnegative circuits.

The estimates here are of the scalar weight itself. The two estimating circuits can have overlapping supports. Correcting the two estimates to get exact squares has a separate cost included in the first claim. This gives a limit on proposals to get one estimate from an arbitrary efficient target. It leaves open the general simulation question. A second example below separates the new upper bound from even many estimates in a more restrictive model.

## What a single estimate would give at a cut

Use a labeled full binary tree, with a finite set of states on each edge. A computation chooses a state on each edge. Its weight is a product of local scalars at leaves, at binary transitions and at the root. Sum over computations, requiring at most one nonzero computation per word. This is the unambiguous model. The inside computation can depend on the outside through which choice succeeds. Bottom-up determination of the inside state on its bits alone is a stronger condition.

On any edge with $D$ states, summing separately inside and outside gives

```math
Q(x,y)=\sum_{j=1}^D u_j(x)v_j(y).
```

The nonzero rectangles are pairwise disjoint, since two compatible computations with different states give two nonzero contributions. The same argument applies directly to a smooth structured circuit with at most one nonzero full parse per word. Stop the parse at the gate on the cut scope where it first enters this subtree. Smoothness and the prescribed product splits give one such entry. Grouping by the gate gives the above form with $`D\le S+1`$ for $S$ edges, counting just reachable gates. To see disjointness even with sharing, attach a nonzero parse of the gate to a nonzero exterior context. Two different entries give different full parses. In a deterministic nonnegative circuit, disjoint supports at each sum imply this unique-parse condition. The argument also allows signed unambiguous computations by taking absolute values of the factors.

If $`Q\gt0`$ everywhere, the base-two log of its matrix has rank at most $`2D`$. Indeed, on each rectangle add the restricted $`\log_2|u_j|`$ times the column support indicator to the row support indicator times the restricted $`\log_2|v_j|`$, defining these logs as zero outside their supports. Disjointness makes the sum exact. This direct rank calculation is related to [Vergari et al., Theorem 3.6](https://starai.cs.ucla.edu/papers/VergariNeurIPS21.pdf#page=7) on computing the restricted logarithm for deterministic decomposable circuits. We use it only for one fixed tree at a time.

## A family with many distinct partial sums on every tree

Let $r$ be a positive multiple of twelve. Choose a simple graph on $r$ vertices, with $`m\le24r`$ edges, having an edge between any disjoint two sets of $`r/4`$ vertices. For existence take 24 independent uniform permutations, join vertices to their images, ignore loops and erase repeated edges. For fixed disjoint sets, the probability that none of the images of the first set enters the second is at most $`(3/4)^{24r/4}\le e^{-3r/2}`$, by sampling without replacement. There are at most $`3^r`$ pairs of sets. Hence such a graph exists. One may take the lexicographically first, with no efficiency claim for finding it. On any vertex split with each side of size at least $`r/3`$, a maximal crossing matching has at least $`r/12`$ edges. Otherwise both unmatched sides still have a quarter of the vertices, contradicting maximality.

Use $`n=r+2m\le49r`$ data bits. Place the $r$ vertex bits $`x_v`$ first and two auxiliary bits $`y_e,z_e`$ per edge afterward. Number edges from zero and put

```math
Z=\sum_{e=uv}8^{j(e)}(x_u+x_v-y_e-2z_e)
=\sum_{i=1}^n w_i b_i,\qquad L=2^{4r}.
```

On bit $`b_i`$ the table is $`\mathrm{diag}(2^{Lw_i b_i},2^{-Lw_i b_i})`$. Use boundaries $`(2,1/2)`$ and $`(1,1)`$ and every independent choice of identity or the assigned matrix $M$. This is a linear-size monotone train, with potentially very large scalar encodings as permitted by the edge metric. At all identity switches the weight is

```math
P=2^{1+LZ}+2^{-1-LZ}. \qquad (17)
```

Fix the tree of a proposed estimate, including any switch leaves. Descend from its root toward the child with more vertex bits until the count first reaches at most $`2r/3`$. On the resulting edge both sides have at least $`r/3`$ vertex bits. Take a crossing matching of size $`h\ge r/12`$.

For each matched edge select the endpoint on the side **opposite its bit** $`y_e`$. Vary the selected vertices independently, setting all other vertices to zero. Set the two bits of **every** edge to the unique solution of $`y_e+2z_e=x_u+x_v`$. These $`s=2^h`$ words all have $`Z=0`$. Let the partial contribution to $Z$ below the tree edge be $a$. For a matched edge its digit in $a$ is plus or minus the selected vertex bit, with sign fixed by the cut, since the other endpoint and $`z_e`$ are zero. Every digit of $a$ lies between $`-3`$ and two. Differences in lower digits cannot cancel the highest nonzero digit difference, as $`5\sum_{i\lt j}8^i\lt 8^j`$. Thus all $s$ integers $a$ are distinct. So are their exterior contributions $`-a`$.

Sort them as $`a_1\lt\cdots\lt a_s`$. Combine the inside assignment of word $i$ with the outside assignment of word $j$, still pinning all switches to identity. This gives a square submatrix with $`Z=a_i-a_j`$. This step allows a new graph matching and a new submatrix for every proposed tree.

## Rank after multiplicative perturbations

Allow $`P/2^{2^r}\le Q\le 2^{2^r}P`$. The log matrix $H$ of this estimate on the submatrix satisfies

```math
\left|H_{ij}-L|a_i-a_j|\right|\le \epsilon,\qquad \epsilon=2^r+2 .
```

Indeed the larger exponent in (17) differs from $`L|a_i-a_j|`$ by at most one, and adding the other positive term costs at most one more bit of log. Take successive row and column differences, obtaining entries

```math
H_{i+1,j+1}-H_{i,j+1}-H_{i+1,j}+H_{ij}.
```

On the scaled distances this gives a diagonal matrix with entries $`-2L(a_{i+1}-a_i)`$. Off the diagonal the intervals are ordered and the absolute values cancel linearly, including at shared endpoints. Each perturbation after differencing is at most $`4\epsilon`$. Since $`4s\epsilon\lt2L`$ using $`s\le 2^r`$, strict row dominance gives rank $`s-1`$. Differencing cannot increase rank. Thus $`2D\ge s-1`$, proving the claimed lower bound even under the larger distortion above. The proof uses only (17), so transfers from the pinned slice to the full family.

There is another consequence for [condition (13)](scale.md#interval-condition) at `0f7228c1a25039f07451d90463041dfdd584a8a1`. The exponent $`1+L(a_i-a_j)`$ is positive exactly for $`i\ge j`$ and has absolute value at least one. The larger product beats the smaller by a factor of at least four. A valid orientation must therefore select the first product exactly on the lower triangle, including the diagonal. The indicator has rank $s$. Keep only acceptance with that orientation in an unambiguous classifier. Its cut rank is at most its state count, even on a freely chosen binary tree. In particular the whole interval requires exponential width in the layered model, where the cut can just be taken at a balanced vertex prefix.

Concatenate $r$ copies of the data sequence, absorbing the bias $`(2,1/2)`$ in the first table of **each** copy and taking exterior ones boundaries. Include the normal independent switches both within and between copies. The new grid parameter uses the full length. The orientation calculation on each full copy is unchanged. Thus every polynomial-width choice of graphs in (13) must designate at least $r$ pairwise disjoint intervals exceptional for large $r$, at total length $`O(r^2)`$. This disproves a universal small-exception hypothesis. It supplies no lower bound against a different implementation of the signed squares.

## Why two estimates and exact squares are cheap here

Return to a **single** copy, now with all switches free. Inside either the vertex portion or the auxiliary portion, all nonzero contributions to $Z$ have the same sign. A width-two graph remembers if any nonzero contribution occurred. If so, label the larger product by that sign and choose $`a=1/K`$ in (13), since the ratio of smaller to larger is at most $`2^{-2L}\le 1/K`$ with $`K=128n`$. The positive bias at the first vertex can only help. If none occurred, choose the first product with exact ratio one or, when the bias is included, $`1/4`$. Every other interval crosses the same boundary between the portions. Consequently $`\nu\le1`$ and [the exact construction (14)](scale.md#interval-condition) proves the first claim on **every word**, including stretches across this boundary.

For the two approximating circuits take one per possible choice bit in that construction. In a word having no exceptional stretch permit only the zero choice. Fixing the stretch count $d$, the forward rounded scalar $`F_d`$ of [the two-direction calculation](scale.md#the-two-directions-at-full-rank-switches) obeys

```math
P'\le F_d\le (1+1/(2d))^d P'\le 2P'.
```

Here $P'$ is the scalar for this choice with the constant $`5^{d-1}`$ still to be removed. Use the very same discrete path checks as in [the chronological compilation](scale.md#one-explicit-common-tree), with local scalar multipliers giving $`F_d/5^{d-1}`$. Each $`H_j`$ there is a product of singleton factors and each $`u_j`$ is determined by finite labels. No access to the exact continuous vector is needed. Take the disjoint union over $d$, enforcing its switch count. There is exactly one accepting path for each permitted word and none for forbidden words. All multipliers are nonnegative.

Trim states with no accepting continuation. Two different paths to the same state on the same prefix could be followed by a common accepting continuation, violating unambiguity. Hence the standard left-to-right sum over incoming transitions at each state has disjoint supports, using singleton bit indicators, and the accepting sum does too. These are smooth deterministic circuits on one prefix tree. Even keeping both directions gives width $`O(n^9)`$ per count and $`O(n^{20})`$ edges total over the counts and choices. Summing the two estimates gives the second claim. In contrast, the logarithm of this sum need not decompose over disjoint rectangles of either circuit.

The exact compiler pays the full price of (14) for the additional arithmetic. It does not require that an approximate weight be subtracted from the true weight by a nonnegative circuit. The signed readouts, local factorizations of nonnegative deficits and explicit self-products in [equations (15) and (16)](scale.md#exact-corrections-with-the-same-paths) perform that work.

## A separate control against many bottom-up estimates

Here the point is to keep all links genuinely optional with the same fixed full-rank $M$, while retaining the obstruction of [cr-range, different trees](../cr-range/trees.md) at `c9647d76fff5111c99af4503c81afec4ef53f136` and [its product comparison](../cr-range/probes.md) at `91b847ce940647052b49b04bf423fcce10db7ebb`. Use integers $`t\ge5`$, $`s=128t`$, $`k=8s^2`$ blocks of odd length $`b=24s+1`$, and $`n=kb`$ data bits. Number data positions globally from zero. Put

```math
B=2^{2^b},\qquad W=2^{n+1},\qquad w_i=W+2^i,\qquad
D_i(\sigma_i)=\mathrm{diag}(B^{\sigma_i w_i},B^{-\sigma_i w_i})
```

with signs $`\sigma_i\in\{-1,1\}`$ selected by the bits and both boundaries ones.

On **any** interval the majority determines the sign of the weighted sum, since the total perturbation has magnitude below $`W/2`$. At equality of counts the final sign wins by strict dominance of its power of two. A nonempty interval therefore has nonzero integer sum. The smaller product divided by the larger is at most $`B^{-2}\le 1/K`$. Remember counts and the last bit to get width $`O(n)`$ in (13), with $`\nu=0`$. Thus (14) gives exact polynomial size on all switches. The same estimate calculation as above now needs only **one** unambiguous path computation. The small `votes` replay in [scale.py](scale.py) uses $`W=2^n`$ and one-sided powers of 1024, equivalent up to a common scalar per site to signed powers of 32. It tests the majority and tie rule with the corrections, separately from the asymptotic comparison.

Pin $I$ inside each block and $M$ between blocks. Write $`z_j=\sum_{i\text{ in block }j}\sigma_i w_i`$ and

```math
P_*=\prod_{j=1}^k(B^{z_j}+B^{-z_j}).
```

Replacing each interblock matrix by all ones gives $`P_*`$. The true pinned weight lies in $`[P_*,2^{k-1}P_*]`$ by comparing each path. Hence any sum approximating the true source to factor $`B^{1/8}`$ in either direction satisfies (7) of the different-trees argument with reference $`P_*`$ and $`\Lambda=B^{1/4}`$, since $`k\lt2^b/8`$.

For precision, the proof there applies with these changes to the numbers.

* The reference product on the pin is exact. On the alignment diagonal every common sign gives the same block value. A disagreement across a split reduces that block by a factor at most $`2B^{-2W}`$, since each side has weight at least $W$. The dominance inequality $`4\cdot2^t\Lambda^2 2^k B^{-2W}\lt1`$ still holds using $`k+t+2\lt2^b`$. Thus (8) still bounds split blocks for the selected good term on its own tree.
* The distribution, disjoint hull selection, paired probes and fixed-futures counting use the same $`k,b,t`$ and only the locations of the block bits. They still give at least $`4t`$ edges with at least $`2^{2t-4}`$ common good rows per edge. Pinned switches carry no variable signs.
* The paired $W$ contributions cancel. The residual $`u=\sum_{i\ne p}\sigma_i2^i`$ in the probe block has $`|u|\lt W/2`$, and distinct retained orientations differ by at least two in $u$ by uniqueness of binary sums. Thus the block ratio for the two probe signs is within factor two of $`B^{2u}`$. The identical exterior quotient across rows and [the ratio comparison (4)](../cr-range/probes.md#from-simultaneous-success-to-separated-ratios) still give separation greater than $`B^2`$, as $`B^4/(16\cdot2^{2t}\Lambda^4)\gt B^2`$.

A nonnegative bottom-up deterministic weighted tree with $`2^t`$ states has cut rank at most $`2^t`$, and for fixed exterior probes it allows at most $`2^t`$ positive ratios. Each inside assignment selects one state and one multiplier which cancels in the ratio. Thus $`2^{2t-4}\gt 2^t`$ rules out any sum of at most $`2^t`$ such estimates, even choosing a different tree for each. This is a $`2^{\Omega(n^{1/3})}`$ lower bound on terms or states. The graph for whole stretches avoids it because the successful state at a prefix can depend on the future, including where the next full switch occurs.

## Scope and checks

[De Colnet, Theorem 1](https://arxiv.org/pdf/2101.01953#page=7) gives a DNNF lower bound for pseudo-Boolean constraints with exponent proportional to the square root of the number of variables. The orientation calculation above uses structure and unambiguity and obtains a linear exponent. [Leland and Choi, Theorem 4.1](https://arxiv.org/pdf/2506.01281#page=7) give a total-variation lower bound against deterministic decomposable circuits, allowing unstructured decompositions, for a source with hard support. The estimate separation here concerns pointwise multiplicative error, full support and freely chosen **structured** targets. No total-variation conclusion follows. These comparisons leave priority open.

[Distance.lean](Distance.lean) checks that mixed differences cannot increase rank and proves the perturbed rank lower bound for any disjoint ordered intervals of length at least one with possible common endpoints. Use the [pinned Lean command](cuts.md#verification-and-a-finite-failure-of-extension) with `Distance.lean`. Apply it to $`H/L`$ with error $`\epsilon/L`$. Both reports at trust zero give only `propext`, `Classical.choice` and `Quot.sound`. The extraction of the cut and grid, translation to circuits, two constructions and application of cr-range are hand deductions.

Run `python3 -B gap.py` here. The [integer check](gap.py) uses the complete graphs on six and eight vertices to test the local digit and distance arguments independently of the asymptotic sparse graph existence proof. Across all 232 balanced vertex splits it varies the placement of every matched low auxiliary bit exhaustively and the others by seeded draws. All 2,296 placements and 356,224 crossed entries passed, including extreme perturbations of both signs. These finite examples and the formal lemmas do not establish the full simulation or an unrestricted lower bound.
