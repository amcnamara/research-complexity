# The price of sharing across translated vertices

RED · [BRIDGE and R2](../../../../../../SECOND-LOOK.md) · Candidate hand proof · [Group test](groups.py) · [Placement test](positions.py)

The [same observations](squares.md) have inexpensive exact conversion circuits. Nevertheless, expanding the conversions into affine rules **simultaneously over the summand** can cost exponentially many inequalities. On these controls we can price both vertex information and a literal common addition, down to where each added block occurs.

## The count

Use $m$ layers with all third products, unit coefficients on the segment lengths and block vertices $`p_i=(b_i,u_i,v_i,w_i,b_i u_i,b_i v_i,b_i w_i)`$. Write $`P_i`$ for their hull, $P$ for the product and $A$ for the two segments per block in [the construction](squares.md#a-change-to-the-matching-control). Fix any subset $H$ of layers. Add the product $`Q_H`$ of $`P_i`$ on $H$, zero elsewhere, to both $A$ and $P+A$. Its lift $`E_H`$ is one simplex of 16 choices per selected layer. Keep this literal product lift on the destination.

Let $S$ be the synchronized flow on common letters with both states. Test any of these receiving lifts of $`(P+A)+Q_H`$.

* $`V\times E_H`$, with the coupled switch $`t\oplus(bs)`$.
* $`S\times E_H`$, which supplies both endpoints and a common distribution of labels.
* A best choice of intermediate polyhedral lift providing **affine** readouts into both endpoint lifts with their required projected output. An unrestricted lift projecting only to the summed body is outside this comparison.

For the first two use their specified observations. For the third require feasibility of both endpoint witnesses and the stated error at both endpoints. A common affine readout to the coupled lift, $`V\times E_H`$, suffices for the lower bound. The synchronized construction gives the upper bound.

The [common rule cost](../redesign-control/rank.md) uses fixed lifted domains with affine images covering exactly $`A+Q_H`$. On each domain and for every vertex $p$ of $P$, an affine rule must provide a feasible witness projecting to $p+a$ within total absolute error $`\epsilon`$ on **every** lifted point representing $a$. Count each domain's inequalities plus one, with equations free. The rule coefficients may depend on $p$. All choices of domains precede the objective.

Permit up to $`2^k`$ groups of vertices for $`0\le k\le m-\lvert H\rvert`$. Each group gets its own common domains. This relaxes R2 by allowing $k$ bits of the vertex to select a group. Minimize the **maximum** group cost $K$ even over arbitrary partitions. Thus $k=0$ is exactly the simultaneous question. Positive $k$ tests what happens when the domains can depend on vertex information. It leaves the separate requirement of a single global change of coordinates untouched.

Write $`r_i=\lvert[1,i]\setminus H\rvert`$ and put

```math
F(H,k)=\sum_{i=1}^m 2^{\max(0,r_i-k)}.
```

For all three choices, with absolute constants independent of the mask and grouping,

```math
\max\{2m,\ (1-4\epsilon^2) F(H,k),\ \sqrt{F(H,k)}\} \ \le\ K\ \le\ 256 F(H,k)+1 \qquad(0\le\epsilon\lt 1/2).
```

Thus $`K=\Theta_\epsilon(F(H,k))`$ at fixed subthreshold error. At and above $1/2$ it is $`\Theta(m)`$. In contrast $`U\times E_H`$ always has exact cost $`\Theta(m)`$ without grouping.

Without additions the answer at fixed subthreshold error has order $`m+2^{m-k}`$. With $h$ added blocks and no advice the first $h$ positions cost order $`h+2^{m-h}`$, the last $h$ positions order $`(h+1)2^{m-h}`$. Here $h$ counts copies, with $k=0$. The paired objectives and added graph sizes can be matched by relabeling the blocks. A relabeling of the **internal processing order** can therefore change the cost by an unbounded factor.

## Why depths add

Take rows indexed by the bits $x$ outside $H$. Use $b=x$ there, set $b=0$ on $H$ and all three exit flags to zero everywhere. Choose a group containing at least $`2^{r_m-k}`$ such rows. At each depth $i$ these rows have at least $`2^{\max(0,r_i-k)}`$ distinct prefixes because each prefix has at most $`2^{r_m-r_i}`$ completions.

Columns are all $2m$ segment bits $s,t$ together with the zero vertex of $`Q_H`$. From the chosen group's domains take one representative per column, shared across its rows. Test the signed $V$ state mass at each depth $i$, including the switch into the final sink, for one row of each distinct prefix. The desired reading is

```math
(-1)^{\sum_{j\le i} t_j+\sum_{j\le i,\ j\notin H}x_j s_j}.
```

Use the signed price $(2b-1,-1,-1,-1,2s-1,0,2t-1)$ per layer. The requested vertex maximizes it on each original block and zero does so on each added block since $b=0$ there. A wrong bit or segment costs at least one in the original response. No improvement on the added copy can pay for this. Thus each reading differs by at most $`2\epsilon`$ even if the witness redistributes mass between the two factors.

Different depths give orthogonal sign rows because their $t$ prefixes differ. At equal depth the distinct $x$ prefixes give distinct characters in $s$. One lifted column point serves **all** these readings. Even if their vertex rules differ, the [slack factorization](../redesign-control/rank.md#a-rank-test-including-arbitrary-common-lifted-features) puts every bounded affine reading in the same $K$ features. On a domain the kernel of the inequality normals after parameterizing the equations consists of whole lines, so a bounded affine functional factors through those normals and a constant. Use disjoint feature positions across domains.

For $`R\ge F(H,k)`$ selected rows and $`N=2^{2m}`$ columns the exact table $T$ satisfies $`TT^\top=N I_R`$. Project onto the orthogonal complement of the actual reading matrix's column space. The squared projected norm of $T$ is at least $N(R-K)$ and the total squared error at most $`4\epsilon^2 NR`$. This proves the fixed-error term. Separately some domain must have image of dimension at least $2m$, because a finite union of lower dimensional affine spaces cannot cover the box. Bounded image and the same factorization give the dimensional term.


**A vanishing margin.** Even arbitrarily close to $1/2$ from below the signs agree. [Forster's bound, as stated in section 5 of Razborov and Sherstov](https://web.cs.ucla.edu/~sherstov/pdf/sign.pdf#page=14) gives rank at least $`\sqrt R`$ here. For clarity, here is the argument including the [radial normalization](https://arxiv.org/abs/2005.04918).

Factor a matrix with the required strict signs as row-column inner products in dimension $d$. Assume $`1\le d\lt R`$, perturbing the row vectors $`u_i`$ into general position without changing any sign. Minimize the determinant of $`M=\sum_i e^{z_i}u_i u_i^\top`$ on $`\sum_i z_i=0`$. Cauchy–Binet expands it as a positive weighted sum of exponentials of all $d$-subset sums. The largest such sum tends to infinity with the norm on this hyperplane, since it is strictly positive on the compact unit sphere and homogeneous. At a minimum the log determinant derivatives $`e^{z_i}u_i^\top M^{-1}u_i`$ are equal, hence each $d/R$ by summing. Transform the rows by $`M^{-1/2}`$, the columns by $`M^{1/2}`$, and normalize each vector. The resulting unit-row matrix $`U_*`$ satisfies $`U_*^\top U_*=(R/d)I_d`$. Write the $N$ unit column vectors as rows of $`V_*`$. For each column, absolute inner products dominate their squares. By Cauchy and orthogonality,

```math
NR/d\le\langle U_*,T V_*\rangle_F\le\sqrt R\sqrt N\sqrt N.
```

This gives $`d\ge\sqrt R`$. The sign argument and the mean-square term apply to arbitrary fixed scalar features shared by a group with affine final readings, counting their total width including constants in place of $K$.

## One matrix, different right-hand sides

Use the first $k$ positions outside $H$ as the group bits. Call these positions fixed. The remaining positions outside $H$ are free. Use one common unit flow per group. At every step read $s,t$. At added layers also read the complete four-bit vertex of that added block. At fixed layers read an extra bit $d$ and impose one equation that the total flow with $d=1$ equals this group's corresponding bit. By nonnegativity and unit flow the letter is fixed on every path of positive weight. These $k$ right-hand sides are the **only** differences between the group domains.

The domain reports the segments and, on $H$, the added vertex. It accepts every such sequence. The image is exactly $`A+Q_H`$. Keep two parity bits and the string of $s$ bits at free positions so far. At depth $i$ the parities are

```math
\sum_{j\le i}t_j+\sum_{j\le i,\ j\in H}b'_jv'_j,\qquad \sum_{j\le i}t_j+\sum_{j\le i,\ j\in H}b'_js_j+\sum_{j\le i,\ j\ \text{fixed}} d_j s_j \pmod 2,
```

using primes for the added letters. The depth has at most four times $`2^{\max(0,r_i-k)}`$ states. At most 64 letters per state give the stated bound on nonnegativities, counting states before each step and using monotonicity.

For a given row use its vertex on layers outside $H$ and the added vertex on $H$ in the synchronized network. Send the row's vertices on $H$ to $`E_H`$. Add the row's known $`b_jv_j`$ prefix outside $H$ to the first parity to recover the $U$ state. Add the dot product of its free $b$ prefix with the stored string to the second parity to recover the $V$ state. Thus each active arc routes to one determined joint arc. Ignore inconsistent fixed letters, whose masses vanish. This is a linear rule on all fractional flows, and the exchange of blocks preserves the exact sum. Projecting from the synchronized flow uses the same two linear maps for **all** vertices. Only the R2 input rules into it vary with the vertex.

At error $1/2$ drop the stored string. Until the first free layer where the row has $b=1$, both states are still determined by the two parities and the row. At that layer split the reported $s$ equally between zero and one, keeping $t$ unchanged. Only one segment changes and the absolute change in that coordinate is at most $1/2$. For each domain state the $V$ mass is now uniform with $U$ still determined. Subsequently route half of each letter from either $V$ state. Permutations preserve uniformity. If there is no such layer the original rule is exact. For $U$ alone no split or stored string is ever necessary.


## Resources and transfer decision

* Each added factor uses 16 nonnegative coordinates, one equation and a linear block readout. Both endpoints append the identical factors. Maximizing labels combine by Cartesian product, with all signed ties. Exchanging equal block types during a translation preserves total output but may exchange which copy realizes a maximizing label. The half-error witness has no exact tie guarantee.
* The domain graph, equations, column maps and one row's sparse affine routing need $O(F(H,k))$ entries of bounded magnitude. Printing with state names, layer indices and position flags takes $`O(F(H,k)(m+\log(m+1)))`$ bits and polynomial time in this bound. Prefix dot products can be generated incrementally or by scanning up to $m$ bits per state. A common graph description plus a row's $k$ input bits suffices to set its group. Explicit tables for all rows can still be exponential. R2 charges neither such a table nor its generator as domain inequalities.
* A common extra lifted domain or a chain of intermediate refinements cannot remove the lower bound if its **final** witnesses are affine on the resulting shared pieces. More generally, suppose each original domain with $`f_i`$ inequalities has a common lifted cover by $`J_i`$ charts, each using at most $`e_i`$ additional inequalities. If every row's composed transfer is affine on each chart, the destination cost is at most $`\sum_i J_i(f_i+e_i+1)`$. This follows by using those very charts with the composed rules. For example $`h_i`$ common affine cuts on the domain suffice at $`J_i\le2^{h_i}`$ and $`e_i=h_i`$ when the branch formulas apply on the closed sign cells, including ties. The cuts must be shared **after** substituting the vertex's input rule. A fixed min circuit alone does not ensure this.
* [R2](../../../../../../SECOND-LOOK.md) gives the ordinary extension bound with a single shared system. Packing the group matrices into one printer does not prove that premise, since different right-hand sides create different feasible sets. The case $k=m$ and no added copies makes this explicit. Conversely adding every copy gives linear cost with $k=0$. The [separated input test](separate.md#what-survives-adding-the-same-summand) still charges exponential joint formulas for converting supplied witnesses under the original split. These conclusions price different demands.
* Apply an invertible affine output change to the pair, using the linear part on added vectors and assigning any offset once. All exact domain and piece counts are unchanged by composition with the inverse. The same holds for an error ball transported by the linear part. In a fixed new norm use the operator norm in each direction. For the product-to-XOR substitution retaining singles, the forward and inverse one-norms are at most four in reduced coordinates, with entries of magnitude at most two and at most a factor two to clear denominators. Transpose pullback preserves the entire maximizing face. An internal order change is a different operation.

## Replay

Run `python3 -B groups.py` and `python3 -B positions.py` here. The former checks 344,864 endpoint transfers and group Gram identities through four layers without additions. The latter covers all 48 placement and advice counts at four layers, 374 orthogonal rows across the groups, 15,334 subsets testing the prefix count, 4,096 local exchanges and 3,145,728 effective routing and error cases. The asymptotic results are hand deductions. The [earlier rank note](../redesign-control/rank.md) already discussed combining multiple dictionaries. The depth sum, group upper bound and placement comparison here do not rely on a new rank inequality or an independent review.
