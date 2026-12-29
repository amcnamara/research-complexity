# Small signed representations must cancel on many illegal labels

**WIDTH · structure · candidate.** On a family of locality-two matchings the forced colour is one printed bit. Consider instead the uniform law on labelled endpoints. Write $k$ for the treewidth of the graph used to construct the matching. For a signed smooth decomposable circuit with $L$ gates and any fixed total variation error below one, we obtain

```math
 L(1+B)\ge 2^{\Omega(k)}.
```

Here $B$ counts only **illegal** words made by exchanging parts of two endpoints. Combine all products using the same split first. Each split can contribute at most one target atom per illegal word, even when the actual values are unbounded. Thus exponential total absolute mass is necessary at small size, and concentrating it on a handful of words cannot suffice. The proof also gives a bound for words close to the endpoint set.

## Instance, output and observations

Use the [two-input selector construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps). We recall it to specify which labels count. Let $G$ be a connected simple graph with $`n\ge 2`$ vertices, $l$ edges, treewidth $k$ and maximum degree $`\Delta`$. Orient each edge $`e=(i,j)`$ arbitrarily. Let $p$ be a spanning tree parent map fixing its root $`\rho`$. Choose either colour $b$. For the $`m=2+2n+4l`$ labelled bits use these printed local maps, each column evaluated on its own input.

| Bit | $S$ | $P$ |
|---|---|---|
| $c$ | $b$ | $`b\land h_\rho`$ |
| $t$ | $1$ | $0$ |
| $`h_i`$ | $`h_i`$ | $`h_{p(i)}`$ |
| $`a_i`$ | $`a_i`$ | $`h_i\land a_i`$ |
| $`d_e`$ | $`d_e`$ | $`h_i\land d_e`$ |
| $`z_e`$ | $`z_e`$ | $`f_e\lor g_e`$ |
| $`f_e`$ | $`\neg d_e\land a_i`$ | $0$ |
| $`g_e`$ | $`d_e\land a_j`$ | $0$ |

A genuine tail is fixed by $`P\circ S`$. Thus $h$ is constant along parents, $`t=0`$ and $`f=g=0`$. All enables off gives exactly the zero tail, with successor $`(b,1,0,\ldots,0)`$. In particular the blue source is valid, with $`P(0)=0`$. All enables on gives $`c=b`$, arbitrary $a,d$ and

```math
 z_e=\begin{cases}a_i & d_e=0,\\[0pt] a_j & d_e=1.\end{cases}
```

The head keeps these data, takes phase $`t=1`$ and sets $f,g$ by the table. Conversely these pairs satisfy mutuality. Phases separate the tails and heads. All other words are isolated. The underlying string graph has width one, while the [bit incidence graphs](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-width-is-present-after-simplification) for either mutuality test have treewidth between $k$ and $`O(k+1)`$. With wire indices the printed length is $`N=\Theta(m\log(m+1))`$.

Let $X$ contain all endpoints, optionally excluding the source. Let $`X_1`$ contain just the enabled endpoints. Put

```math
 U=u\,\mathbf{1}_X,\quad u=1/|X|,\qquad
 \alpha=U(X_1)=2^{n+l+1}u,\qquad
 1-\alpha\le(2^{n+l}+1)^{-1}.
```

After seeing the entire printed instance choose any circuit, all its splits and real parameters. These stay fixed as the **word** varies. The output $Q$ is a nonnegative law on all words with $`\mathrm{TV}(U,Q)=\frac12\|U-Q\|_1\le\delta\lt 1`$. For an exact indicator scale all contributions by $u$ at the output. The quantity to preserve is

```math
 T=\sum_{x\in X_1}\min(u,Q(x)),\qquad
 \alpha-\delta\le T\le\alpha .
 \qquad (3)
```

The lower bound follows by summing the deficits against $U$. The construction, splits and circuit need no random coins. All random choices below are averages in the proof.

## Which variables to balance

Mark a set $W$ of at least two data coordinates $`a_i`$ using $G$ alone. A balanced split puts between one third and two thirds of the marks on each side. We can choose $W$ so every balanced split forces at least

```math
 s\ge\lceil(k+1)/4\rceil
```

distinct centres $i$ with some incident $`z_e`$ on the opposite side from $`a_i`$. Call these split stars.

Indeed, over vertex sets of at least two marks, maximize the minimum size of a vertex cover of the crossing edges over all balanced vertex bipartitions. Let $s$ be the value and $W$ an optimizer. It is at least one by marking adjacent vertices. The split stars cover every crossing edge, whatever the placements of the copy bits.

To see $`k+1\le 4s`$, decompose any induced subgraph on $V'$ with a prescribed boundary $`D\subseteq V'`$ of at most $`3s`$ vertices. Require a root bag containing $D$ and bag sizes at most $`4s`$. Up to $`3s+1`$ vertices one bag suffices. Otherwise mark $`3s+1`$ vertices including $D$. Restrict a balanced global partition with a crossing cover of size at most $s$ to $V'$, obtaining sides $A,B$ and cover $C$ in $V'$. Each side has at most $`2s`$ marks. Use root $`D\cup C`$. Recurse on $`A\cup C`$ with boundary $`(D\cap A)\cup C`$ and symmetrically on $`B\cup C`$. Each problem omits a mark and has boundary size at most $`3s`$. Every edge occurs in a subproblem and all vertices common to the children or to a child and root occur in the corresponding child roots. Joining those roots gives the required decomposition. Start with empty boundary. This is an existence proof of a witness, with no layout supplied to the circuit.

For the [bounded-degree examples](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#how-large-can-the-gap-be) one can simply mark **all** $a$ bits. The graphs have degree at most 42 and an edge between any two disjoint sets of size at least $`n/4`$ each. Removing at most $`n/12`$ split stars from a balanced partition would leave two such sets with no crossing edge. Hence one may use $`s=\lfloor n/12\rfloor+1`$ there. Balancing an arbitrary collection of physical bits can lose the property. For instance, on tails all the auxiliary $f,g$ bits are pinned to zero, and those alone can take a third of the leaves.

## One charge per physical gate

Use a finite acyclic arithmetic circuit with constant or one-bit leaves, sums of children with equal declared scopes and binary products on disjoint scopes with their union as scope. The root has all bits. Allow signed real leaf tables and sum weights, unrestricted fan-out and unrelated decompositions throughout. Charge one for each physical gate, including each leaf. Wires and parameter precision may be free for the lower bound.

Start at the root. Stop the first time the scope has at most two thirds of the marks. At a sum propagate to every child with its weight. At a product descend only into the child with more marks, breaking ties in fixed order, and multiply the context by the other child. A sum preserves the mark count. A product leaving a scope above two thirds keeps more than one third. Leaves cannot be above two thirds. Hence every stop is balanced.

By distributivity the root equals the sum of the stopped gate values times their contexts. Along a path the context depends only on the complementary variables, since every multiplication removes a disjoint sibling scope. At each physical stop $g$ add **all** its incoming contexts before multiplying by the gate function. This gives one product $`R_g`$ per stopped gate regardless of how many paths use it. It already includes the output normalization. Write

```math
 Q=\sum_g R_g=\sum_{j=1}^{J} M_j,\qquad
 \Gamma=\sum_g\sum_w |R_g(w)|,\qquad
 \Gamma'=\sum_j\sum_w |M_j(w)|\le\Gamma .
 \qquad (4)
```

The second sum combines every group using the same **unordered** split, dropping zero groups. The inner sums use all $`2^m`$ words. In the matrix whose row and column variables are the sides of split $j$, let $`r_j=\mathrm{rank}(M_j)`$. Each constituent product has rank at most one, so

```math
 J\le R=\sum_j r_j\le L .
```

There is no charge per occurrence. Ranks and sums of absolute values measure the resulting functions. The circuit need never evaluate these measures. In fact the next estimate holds for any sum of signed matrices on such splits with total rank $R$.

## Charge for an illegal word

Fix split $j$. Pin phase and selectors to $`y=(t,d)`$ in $`X_1`$. Each remaining bit is fixed or copies one of the independent fair $`a_i`$, including the $`a_i`$ itself. Write $`h_j(y)`$ for the number of these copy groups meeting both sides. Mark one crossing incidence per split star before exposing $y$. A mark succeeds if its edge selector chooses that centre. The successes count distinct split groups. If $v$ marks succeed, then $`h_j(y)\ge v`$. A singly marked edge contributes an average factor $`3/4`$ to $`2^{-v}`$. If both ends are marked exactly one succeeds, giving $`1/2\le(3/4)^2`$. Different edges are independent. Hence, under the uniform distribution of $y$ on $`X_1`$,

```math
 \mathbb E_y\, 2^{-h_j(y)}\le \lambda=(3/4)^s .
 \qquad (5)
```

For fixed $j,y$, the legal entries are $`D=2^{h_j(y)}`$ diagonal blocks. Each is a complete rectangle indexed by the values of the split groups. Their row sets are disjoint, as are their column sets. All have the same row count and the same column count because the unsplit groups can be set independently on their sides. Mixing the row of one block with the column of another violates a copy equality at this same $y$ with all enables on. It gives an **illegal** word outside $X$. Let $`H_{jy}`$ comprise all those off-diagonal cells, and $`H_j`$ their disjoint union over $y$. Define

```math
 \begin{aligned}
 B_{jy}&=u\sum_{w\in H_{jy}}\min\{1,|M_j(w)/u|^2\}, \\[0pt]
 B&=\sum_{j,y} B_{jy}
 \le C=\sum_j\sum_{w\in H_j}\min\{u,|M_j(w)|\}
 \le\Gamma'.
 \end{aligned}
 \qquad (6)
```

Thus small contributions pay quadratically in $B$, while even an arbitrarily large one pays at most $u$. A word may occur on different splits. There is no cost here for cancellations on legal words or elsewhere outside the indicated sets.

## Size versus cancellation

**Claim.** With the choices above,

```math
 T^2\le
 \alpha\left(\sum_j r_j\,\mathbb E_y\,2^{-h_j(y)}\right)(T+2B)
 \le\alpha\lambda R(T+2B).
 \qquad (7)
```

**Proof.** For each $`x\in X_1`$ allocate $`\min(u,Q(x))`$ among the splits as nonnegative amounts $`t_{jx}\le \max(0,M_j(x))`$. The positive parts cover the sum, so one can fill in any order. Every amount is at most $u$. Let $`T_{jy}`$ be the sum allocated to $j$ on the labels with pins $y$. In particular $`\sum_{j,y}T_{jy}=T`$ even if many splits contribute huge values at the same legal entry.

Fix $j,y$. Each legal diagonal block has target mass $`a=\alpha\,2^{-(l+1)}/D`$. Choose one uniform row and one uniform column from each block, all choices independent. Form the square submatrix of $`M_j/u`$ on the chosen rows and columns. Its rank is at most $`r_j`$. Give its diagonal cell sampled at $x$ weight $`t_{jx}/u`$. These are admissible diagonal weights in [the capped rank lemma, equation (2)](cap.md#a-charge-on-individual-off-diagonal-cells).

The expected sum of sampled weights is $`T_{jy}/a`$. For an ordered pair of distinct blocks the sampled entry is uniform on the corresponding off-diagonal rectangle. That rectangle also has $`a/u`$ cells. The expected sum of capped squares there and over all other off-diagonal rectangles is therefore $`B_{jy}/a`$. Applying (2) before averaging, and bounding the square of an expectation by the expected square, gives

```math
 (T_{jy}/a)^2\le r_j(T_{jy}+2B_{jy})/a,\qquad
 T_{jy}^2\le r_j a(T_{jy}+2B_{jy}) .
 \qquad (8)
```

Sum the square roots by Cauchy–Schwarz. The first sum of factors squared is $`\sum_{j,y}r_j a=\alpha\sum_j r_j\mathbb E_y 2^{-h_j(y)}`$. The other is $`T+2B`$. This proves (7) by (5). Throughout, the rank bound applies to sampled submatrices **before** applying any cap.

## How much actual cancellation is required?

For the exact normalized indicator $`T=\alpha`$, so

```math
 R(1+2B/\alpha)\ge (4/3)^s .
 \qquad (9)
```

For fixed $`\delta\lt1`$, take $n$ large enough that $`T\ge(1-\delta)/2`$. Equation (7) gives $`R(1+B)\ge (1-\delta)^2(4/3)^s/8`$. This implies the opening bound. For the bounded-degree family it costs $`2^{\Omega(N/\log N)}`$ in this product of resources.

To distinguish true cancellation from a small positive output on illegal words, let $Z$ be the set of illegal words with some $`M_j(w)\lt0`$. At such a word nonnegativity forces a compensating positive contribution. Let $`P_-`$ denote the sum of negative magnitudes from all splits on illegal words. The total positive residual outside $X$ is $`Q(X^c)\le\delta`$. Thus

```math
 B\le C\le \delta+2P_-\le \delta+\Gamma'-1,\qquad
 B\le C\le \delta+uJ|Z| .
 \qquad (10)
```

Indeed, the absolute sum outside $X$ is the residual plus twice the negative mass. Across the whole cube that negative mass is at most $`(\Gamma'-1)/2`$ since $Q$ is a law. For the second estimate use the residual alone outside $Z$, and at most $u$ per split inside $Z$. Hence if $`B\gt\delta`$ then $`|Z|\ge (B-\delta)|X|/J`$. The same argument can restrict $Z$ and the illegal mass to the union of the charged sets. On the linear-width examples, polynomial size would force cancellation on a set of distinct illegal words exponentially larger than the endpoint set. This is a statement relative to $`|X|`$, with no assertion about a constant fraction of the whole cube.

In particular $`L\Gamma\ge 2^{\Omega(k)}`$ for fixed error below one. A bound $`\|R_g\|_1\le\mu`$ at every physical stop implies $`\Gamma\le L\mu`$, hence $`L^2\mu\ge 2^{\Omega(k)}`$. Both are necessary conditions. In fact $`\log\inf(L\Gamma)=\Theta(\log m+k)`$ over all circuits in this model at fixed error. Full scope requires at least $m$ one-bit leaves and $`\Gamma\ge1`$. The [nonnegative construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#matching-order-of-growth) gives exact size $`O(m^2)2^{O(k+1)}`$ with $`\Gamma=1`$ under any such stopping rule. This last comparison uses the parent's matching count and compilation with the actual incidences. The lower bound needs no decomposition algorithm.

## Where the illegal words can be forced

There is also a local form. Choose any integer $`1\le q\le s`$. In each split mark just $q$ crossing incidences at different centres. For a given $y$ leave free only the data groups at successful marks, and pin all other data groups to consistent values in every possible way. The resulting strata can be different for different splits. In each stratum all remaining groups split. Each legal block is a singleton with target mass $u$. The number of strata at $y$ is $`2^{n-v_j(y)}`$ where $`v_j(y)`$ counts successful marks. Thus the sum of block masses over strata for this split is $`\alpha\,\mathbb E_y 2^{-v_j(y)}\le\alpha(3/4)^q`$. Off-diagonal sets within a split remain disjoint by the pins. The allocation and (8) work unchanged.

Every resulting illegal word can be repaired within the original phase and selectors. For each disagreeing group keep the value on the larger side and change the smaller side. The group has at most $`1+2\Delta`$ bits, so at most $`\Delta`$ changes per group suffice. With $`B_{\le q\Delta}`$ denoting (6) restricted to words at Hamming distance at most $`q\Delta`$ from $`X_1`$, this proves

```math
 T^2\le\alpha(3/4)^q R\bigl(T+2B_{\le q\Delta}\bigr).
 \qquad (11)
```

Indeed the smaller experiment charges only a subset of those cells. In (10) one can likewise count only cancellation in that neighbourhood. At bounded degree and linear width, even $`q=\lceil\log_2^2 m\rceil`$ forces superpolynomially many cancellations relative to support size at polynomial gate count.

## Excluding terms that make no useful contribution

The bound can even require **both halves** of an illegal word to help on legal entries of the same split. Fix any allocation in the proof of (7). For $`w\in H_{jy}`$, let $`p_j(w)`$ be the fraction of legal cells in its row in this stratum with $`t_{jx}\gt 0`$. Define $`q_j(w)`$ similarly for its column. Then (7) still holds with the smaller cost

```math
 B_* = u\sum_{j,y}\sum_{w\in H_{jy}}
   p_j(w)q_j(w)\min\{1,|M_j(w)/u|^2\}.
 \qquad (12)
```

Indeed, in every sampled square matrix zero out rows and matching columns for diagonal indices with zero allocated credit. This is multiplication by diagonal projections, preserving the credit sum and never increasing rank. Conditional on seeing a particular off-diagonal word, the two missing halves of the two diagonal labels are still independent uniform choices in their respective blocks. The chance that the off-diagonal entry survives is exactly the product in (12). Apply the same proof of (8) to the projected samples. Thus the bound ignores all terms on a split that receives no credit, and it discounts hybrids whose contributing rows or columns are rare. The argument allows each split its own projections. There is no requirement of a common layout.

## Adverse cases and scope

* **An enormous cancelled value.** Take an enabled tail with $`a=d=0`$, and flip just $`z_e`$ for $`e=(i,j)`$. It is illegal. It is a hybrid at any split that puts $`a_i`$ and the other copies of this data bit together opposite $`z_e`$. Use the tail with $`a_i=1`$ on the side supplying the flipped bit. Choose two balanced splits of this kind differing in the placement of the pinned colour bit. Each point indicator factors on each split. Add and subtract $M$ times this illegal point indicator using the two splits, with distinct physical stops. Each root product of the two sides stops in one child. For every integer $`v\ge 1`$, choose $`M=2^v`$. The extra cost is $`O(m+v)`$ gates with coefficient magnitudes at most one, by repeated full-scope doubling with reuse. If necessary add a distinct identity copy before each doubling. This can make $`\Gamma'`$ arbitrarily large while changing (6) by at most $`2u`$. If the splits coincide, their added contributions disappear on merging. If the splits are fresh, (12) ignores both. Bounding a weight on a wire cannot control the evaluated absolute mass.
* **One legal endpoint.** A product of unary pins placing unit mass there has $`O(m)`$ gates and total variation $`1-u`$. Any law supported on a subset $`Y\subseteq X`$ has error at least $`1-u|Y|`$. Even full support with an arbitrarily small positive tail away from one label gives no fixed overlap guarantee. The exact claim is for the indicator with its common normalization.
* **Two-cycles and mixed inputs.** In the [tag control](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#decision-for-the-sprint) a preserved tag selects this construction or a disjoint padding slice. The added input keeps locality at most three. Flipping the colour in both maps on that slice adds only two-cycles. Taking the two maps constant at different words of the opposite colour there adds one genuine opposite edge, making the instance mixed. Use the original enabled event with the tag also pinned. Every hybrid in that event is still illegal. The proof uses the actual $u$ and $`\alpha`$ of the enlarged target. A mixed instance imposes no answer on a separator.
* **The colour.** On both promised images a single rule reads $`S_c(0)=b`$, costing at most a linear scan of the printed tables. A family-wise inference from a cheap colour rule to fixed-error endpoint laws with polynomial size and polynomial absolute contribution therefore fails. For separators correct on the entire promise, the first missing step is a reason to preserve a positive fraction of the labelled target at such a cost. The proof also leaves open the size of signed circuits with unrestricted cancellation.

[Checks, source comparison and next test](checks.md) separate the inherited results, the candidate strengthening and the extent of formal verification.
