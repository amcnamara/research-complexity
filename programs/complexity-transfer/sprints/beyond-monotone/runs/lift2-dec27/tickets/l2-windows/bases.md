# One fixed sparse basis test for the global-comparison question

**SUPPORT · circuit · unconditional hand reduction for the window problem.** It suffices to separate two sets of words on **one explicit binary matrix and one fixed target per order**.

* At the central weight accept every basis.
* Exactly $g$ weights higher, reject every set spanning a hyperplane missing the target.

No other answers are required. In particular there are no requested answers at intermediate weights or on sets of larger rank deficiency. The matrix and target are independent of $g$. Each column has at most three ones. The cost of passing from this special promise to arbitrary one-column target membership on $`d=g+1`$ consecutive weights is $`2^g`$ times a fixed polynomial and a quadratic increase in order. This preserves the question of one exponent for all fixed widths.

The gap that remains is the binary monotone circuit complexity of this **single-output** comparison. Neither the [cost of supplying omitted responses](omissions.md) nor the [single threshold obstruction](scores.md) imposes a necessary condition on all such circuits.

## Exact claims

Use nonuniform binary AND/OR circuits, counting physical gates once, with free wires, fan-out, constants and depth. For $n$ variable columns over the binary field and a target, the yes predicate is membership of the target in their enabled span. Take the dimension at most $`n+1`$ by restricting to the joint span. Let $`H(n,d)`$ be the worst minimum cost over all data and all intervals of at most $d$ consecutive weights, with no requirement elsewhere.

Set $`m=2n`$ and $`M=2m(2m-1)`$. Make $m$ disjoint outgoing full binary trees and $m$ disjoint incoming full binary trees, each on $m$ labelled leaves. Direct edges away from the outgoing roots and toward the incoming roots. To fix shapes one can always split an ordered leaf list into halves rounded down and up. For each pair $`i,j`$ join leaf $j$ of outgoing tree $i$ to leaf $i$ of incoming tree $j$ by a directed edge. Let $D$ be the adjacency matrix of this fixed acyclic graph, with tail indexing the row. Set

```math
U=I_M+D,\qquad A_*=[I_M\mid U],\qquad \tau_*=e_{\text{first outgoing root}} .
```

Write $`B(n,g)`$ for the least cost of a monotone separator on these $`2M`$ inputs, with one bit per column. The exact requirements are acceptance at weight $M$ and rank $M$, and rejection at weight $`M+g`$ and rank $`M-1`$ **when** the span misses $`\tau_*`$. For $`1\le g\lt n`$ we have, for an absolute $c$,

```math
B(n,g)\le H(2M,g+1),\qquad
H(n,g+1)\le 2^g(n+1)^c\bigl(B(n,g)+1\bigr). \qquad (1)
```

The first inequality is immediate. The second has three steps. First reduce target membership to full row rank with the row count equal to the bottom weight. Then show that for full row rank, deficiency one at the top suffices. Finally program all those challenges into the fixed matrix. The reductions use only constant and wire substitutions in the supplied circuits, and dual copies when specified. All sampling below chooses fixed data for a circuit, with exact correctness thereafter.

## 1. From the target to full row rank

Enlarge shorter windows to length $`g+1`$. Handle constant predicates directly. We can assume a nonzero target in the full column span $V$ of dimension $R$. For the bottom weight zero, compute on $`[1,1+g]`$ and also require weight at least one. Thus consider $`[a,a+g]`$ with $`1\le a\le n-g`$. Put $`b=n-a-g`$. Let $X$ be the enabled set, $`S\subseteq V`$ its span, $`r=\dim S`$ and $`\nu=|X|-r`$.

### A rank threshold at or below the bottom weight

On an interval with bottom weight $h$, a test of rank at least $p$ for $`1\le p\le h`$ on any fixed matrix with $n$ columns is an OR of $`O(n+1)`$ full row rank tests on matrices of size $`h\times n`$. Take $p$ random independent draws of uniform linear combinations of the rows, then append $`h-p`$ independent uniform binary rows of length $n$. Each new matrix still has one column per input. If the original enabled rank is below $p$, the first rows cannot be independent. Otherwise, on each fixed word of weight at least $h$ and enabled rank at least $p$, the probability of full row rank is at least $`c_*^2`$ for

```math
c_*=\prod_{i\ge1}(1-2^{-i})\ \ge (1-1/2)(1-1/4)(1-1/8)(1-1/8)=\frac{147}{512}\gt\frac9{32}.
```

Indeed the first restriction is uniform in a space of dimension at least $p$, the second stage in a quotient of dimension at least $`h-p`$. Expose the rows successively. The product tail bound uses $`\sum_{i\ge4}2^{-i}=1/8`$. A union bound over $`2^n`$ words gives a fixed list. A matrix of total rank below $h$ gives constant false and can be dropped.

### A bound on surplus dimension

Try each $`1\le p\le\min(a,R)`$ and OR the resulting answers. Its guard is required to pass when $`p=\min(r,a)`$ on the promise, and to imply $`r\le p+g`$. If $`p=a`$ or $`R\le p+g`$, use true. Otherwise require

```math
\nu\ge a-p .
```

These choices have both properties. To pay for the nontrivial guard, take a matrix $C$ whose rows are a basis of the space of column relations of the original matrix. Restrict row vectors of $C$ to $`Y=\overline X`$. The dimension lost is exactly $`\nu`$, by the relations supported on $X$. Hence the guard is the complement, on the complemented input, of

```math
\mathrm{rank}(C_Y)\ge n-R-(a-p)+1=b+g-(R-p)+1 .
```

A nonpositive threshold here is automatically true and the guard is false. Otherwise the threshold is at most $b$, since this branch has $`R-p\ge g+1`$. Use the rank construction on the complementary interval $`[b,b+g]`$ and dualize its entire binary circuit by exchanging AND with OR and the constants. This computes the guard with the original input bits and no NOTs. At $b=0$ this branch cannot require a positive threshold.

### Testing the target despite that surplus

For each $p$ choose $`O(n+1)`$ lists of $p$ linear forms $`f_1,\ldots,f_p`$ on $V$. Require at least one of the forms on each list to be one on $`\tau`$. They can be chosen so every $S$ arising on a true word with $`r\ge p`$ has one list independent on $S$. Indeed random forms are independent on any prescribed $p$-space in $S$ containing $`\tau`$ with probability at least $`c_*`$. This event already ensures the target requirement. Union bound over words and discard lists failing that requirement.

For each list test independence on $S$ of the original forms and of the following modified lists for a fixed family of forms $`\phi`$ vanishing on $`\tau`$.

```math
f_i^\phi=f_i+f_i(\tau)\phi,\qquad i=1,\ldots,p. \qquad (2)
```

Each test asks whether the rank is at least $p$ on the $`p\times n`$ matrix of evaluations on the **original** columns. Require all tests for this list, OR over lists, and AND with the guard.

On a true word any successful original list stays independent under every modification. A combination vanishing on $S$ after modification must vanish at $`\tau`$, where the evaluations did not change. Its modifier is therefore zero. Taking $`p=\min(r,a)`$ gives acceptance.

On a false word with passing guard and independent original list, the restriction of a uniform $`\phi`$ with $`\phi(\tau)=0`$ is uniform on $`S^*`$ since $`\tau\notin S`$. There are $`2^{p-1}`$ distinct restrictions of combinations of the original forms having value one at $`\tau`$. Whenever $`\phi`$ restricts to one of these, that combination in (2) vanishes on $S$. Thus one trial detects failure with probability

```math
2^{p-1-r}\ge 2^{-g-1}.
```

For each original list, $`O(2^g(n+1))`$ fixed trials suffice for **all** such false words by the union bound. When the original list is dependent its own test already rejects. This proves the reduction to full row rank with row count $a$ or $b$. It pays $`O(2^g(n+1)^4)`$ full row rank calls in all, including the rank threshold expansions. Distinct matrices can use the same input bits. There is no repetition of labels within a matrix.

## 2. Only bases versus hyperplanes

Fix one $`h\times n`$ full row rank problem on $`[h,h+g]`$ from step 1, with $`h\ge1`$. Give it $g$ additional zero columns, wired low in the final circuit, for an order $`N=n+g`$. Suppose we can separate bases of size $h$ from sets of size $`h+g`$ of rank **exactly** $`h-1`$ for every full row rank matrix of size $`h\times N`$. In this intermediate promise reject all such hyperplanes without a target condition.

The following construction accepts every original basis and rejects **every deficient set of size** $`h+g`$ on the padded inputs. This suffices. Each promised true input contains a basis. Each promised false input with padding off can be extended to size $`h+g`$ using only the spare zero columns, remaining deficient. Inputs at both endpoints are therefore compared in the required direction by monotonicity of the whole circuit. No assumption on a component's answers outside its own two sets is needed.

For each possible deficient rank $`0\le t\lt h`$ use $`O(N+1)`$ surjections from the original $h$-space onto a $`(t+1)`$-space so that every span of dimension $t$ arising on a top input is preserved injectively by at least one surjection. For each such span extend a basis by one vector. A random map is independent on the resulting space with probability at least $`c_*`$. Union bound over all inputs then discard nonsurjections. Every original basis maps to a set spanning the $`(t+1)`$-space under every retained map.

For each retained map append $`h-t-1`$ independent uniform rows of length $N$ to its projected matrix, restoring the row count to $h$. Use the given two-set separator on the result. If the new matrix lacks total row rank $h$, use the constant zero circuit, valid in that case.

* On a fixed original basis the completed rows are independent with probability at least $`c_*\gt9/32`$. Every such trial must accept.
* On a fixed top input of original rank $t$ preserved by this map, the enabled projected rows have rank $t$. The new rows modulo those rows are uniform in a space of dimension $`h+g-t`$. The chance that the $`h-t-1`$ new rows are dependent there is at most
  $`\sum_{j=0}^{h-t-2} 2^{j-(h+g-t)}\le 2^{-g-1}\le1/4`$.
  The empty sum is zero. In every other trial the resulting rank is exactly $`h-1`$, so the separator must reject.

Use $`O(N+1)`$ independent trials per retained map and threshold their answers at a fraction $`17/64`$. One deterministic table works for every input in both tests. For clarity, only the two rank events above need to concentrate. For a Bernoulli indicator $Z$ and $`|s|\le1`$, the exponential series gives $`\mathbb E e^{s(Z-\mathbb E Z)}\le 1+s^2\le e^{s^2}`$ by bounding terms of degree at least two in absolute value. Independence and Markov's inequality with $`s=\pm\epsilon/2`$ bound either deviation of the trial fraction of at least $`\epsilon`$ with probability at most $`\exp(-\epsilon^2\,\#\mathrm{trials}/4)`$. Choose $`\epsilon=1/128`$ and union bound over the $`2^N`$ inputs. The two resulting fractions are on the correct sides of $`17/64`$. This argument holds regardless of how a supplied circuit behaves on the unconstrained trials.

AND the answers over all retained maps for all $t$. Every basis passes throughout. Every deficient top input has at least one rejecting map for its own $t$. There are $`O((N+1)^3)`$ two-set calls per full row rank problem. Any threshold of $q$ answers costs $`O(q^2)`$ binary gates by keeping prefix thresholds, regardless of correlations. Random choices of rows are used only in the existence proof, with **all** selected circuits and their combinations charged.

## 3. Fixed matrix, fixed target, central weights

For each two-set call choose a full basis in the total matrix. Row operations and reordering the columns give $`[I_h\mid A]`$ without changing ranks or weights. Let $S$ index absent identity columns and $T$ enabled columns of $A$. The input is physically supplied as identity bits **one when present**, and the ordinary enable bits for $T$. No negative literal is needed. For these sets,

```math
|X|-h=|T|-|S|,\qquad h-\mathrm{rank}(X)=|S|-\mathrm{rank}(A_{S,T}).
```

Here the second identity follows by eliminating the present identity columns. There are at most $m$ rows and $m$ columns of $A$, so use the corresponding roots of the fixed directed graph, padding $A$ with zero entries. We describe the substitution into $`A_*`$.

* The identity bit of a used outgoing root equals its original identity bit, so the absent source rows are exactly $S$. All other root identity bits are one.
* The $U$ bit of a used incoming root equals its original enable bit, so the selected sink columns are exactly $T$. All other root $U$ bits are zero.
* Among internal vertices, including leaves, retain all except the outgoing leaf on pair $`i,j`$ when $`A_{ij}=0`$. Write $J$ for the retained vertices. For each retained vertex set its identity bit to zero and $U$ bit to one. For a deleted vertex do the reverse.

This is a literal or constant wiring with one occurrence per variable bit. Exactly $`M+|T|-|S|`$ bits are high. After eliminating present identities the remaining submatrix of $U$ has rows $`S\cup J`$ and columns $`J\cup T`$, interpreting $S,T$ at their corresponding roots. Its internal square block $`I+D_{J,J}`$ is invertible by acyclicity. Eliminating it leaves the matrix

```math
D_{S,T}+D_{S,J}(I+D_{J,J})^{-1}D_{J,T}=A_{S,T}.
```

Indeed the inverse is the finite sum of powers of the nilpotent adjacency. Each remaining entry counts paths with internal vertices in $J$ modulo two. There is exactly one possible path per pair of roots and its outgoing leaf was retained exactly for a one. Thus the new deficiency is again $`|S|-\mathrm{rank}(A_{S,T})`$. The two test weights become $M$ and $`M+g`$.

If a standard coordinate $`e_i`$ is outside the original enabled span, then $`i\in S`$ and its restriction to those rows lies outside the column space of $`A_{S,T}`$. In the larger matrix the target at the corresponding outgoing root has internal coordinates zero, so the same elimination leaves precisely that restricted coordinate. For each row $i$ use a copy of the substitution permuting the rows and associated identity bits to put $i$ first. AND all $h$ copies of the **same fixed-target problem**. Every basis is accepted by all copies. Every deficiency-one span misses some coordinate, since the coordinates jointly span the space. Its corresponding copy must reject. This proves the intermediate promise using at most $h$ calls to $`B(n,g)`$.

Composing the three steps proves (1). For example the number of calls to the fixed problem is $`O(2^g(n+1)^8)`$. The remaining gates, including the threshold tables, dualization and all combinations, are also bounded by $`2^g`$ times a fixed polynomial. No multiplication by a width-dependent power of the order occurs. The construction makes no demand for one universal random choice across all input matrices. For each fixed matrix and window every choice must work simultaneously for every promised word.

## Consequences at the original quantifiers

For $g=0$ the ordinary polynomial-size test for span on a single layer has an immediate positive simulation. Supply each negated input on weight $a$ by the threshold for at least $a$ ones among the other bits. Propagate both signs of the ordinary circuit using De Morgan. This case need not enter step 2.

Thus the following have identical fixed-width quantifiers, first at all orders, and also with “all orders” replaced in both by “one unbounded set of orders common to all fixed widths.”

1. Some absolute exponent $c$ works in $`H(n,d)\le C_d n^c`$ at all orders for every fixed $d$.
2. Some absolute exponent $b$ works in $`B(n,g)\le C'_g n^b`$ at all orders for every fixed $`g\ge1`$, for orders $`n\gt g`$.

The constants can pay for finitely many exceptional orders per width. For the subsequence conversion from the first to the second take $`n=\lfloor\sqrt{N/32}\rfloor`$ at supplied order $N$. Then $`2M\le N`$ and $`N=O(n^2)`$. Set extra zero columns low and use the first inequality of (1). In the other direction use the second inequality without rescaling. The factor $`2^g`$ affects only the width constant.

Apply the [pinned global-weight equivalence](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md) at its actual host cost. For any sufficiently large simple four-regular host of order $v$ with fixed positive expansion, one charge, $`P=16v`$ ports and both closed promises, size $s$ with $k$ negated global weight comparisons yields

```math
B(n,g)\le s\qquad
(2M\le c_\alpha v^{1/20},\ kg\lt v+1).
```

Conversely (1) and shared cuts give, on every sufficiently large such host,

```math
k=\lceil(P+1)/(g+1)\rceil-1,\qquad
s\le O(P^2)+(k+1)2^g(P+1)^c(B(P,g)+1).
```

Here $`B(P,g)`$ denotes the fixed problem indexed by $P$, on quadratically many inputs. These costs count each physical binary gate and unary NOT including the producers of the comparisons once. For one exponent in item 2 at all orders the pinned diagonal choice lets $g$ diverge sufficiently slowly and gives $`o(P)`$ cuts at fixed polynomial size. Existence on a polynomially dense expanding family conversely gives the all-orders assertion. Existence on some unbounded sequence of expanding orders is equivalent to the common-subsequence form. Ruling out every such sequence would follow if for every exponent some fixed $g$ forces larger minimum size in this two-set test at all sufficiently large orders.

This reduction narrows the open question to full bases against hyperplanes with $`g+1`$ dependencies on the negative side. It does not bound the necessary exponent on this family. The threshold-of-ranks obstruction concerns a restricted readout. In particular (2) uses conjunctions of tests on **incomparable** projections. The proof does not imply a separation for serial negations.
