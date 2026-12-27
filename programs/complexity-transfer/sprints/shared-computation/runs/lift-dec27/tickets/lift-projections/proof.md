# Uniform projections through linear order hide an exponential size gap

**MERGE · reuse · candidate.** There is a constant $`\delta\gt0`$ and an infinite family of unsatisfiable formulas $F$ on $N$ variables with the following properties. Every clause has three distinct variables, each variable occurs exactly four times, and deleting **any** one clause leaves a satisfiable formula. For each $F$ there are two binary linear row spaces $E,H$ related by disjoint coordinate swaps, each of size at least $`2^{189N/190}`$. On each set of at most $`\lfloor\delta N\rfloor`$ variables both row multisets project to the same uniform multiset. Yet

```math
\begin{aligned}
\mathrm{cover}(F,E)&=\mathrm{cover}(F,H)=32N/3,\\[0pt]
D(F,H)/D(F,E)&=2^{\Omega(N)}.
\end{aligned}
```

**Fixed order.** For every fixed nonnegative integer $t$, the formulas can be chosen so that a second pair of row spaces on those same formulas matches uniformly through at least $t$ variables, has the same terminal price, and satisfies $`D(F,E_0)=\Theta(N)`$ and $`D(F,H_0)=2^{\Omega(N)}`$. We give an upper bound with a small positive exponent for the easy side at linear order. Optimal size there remains open.

**Model.** Alice has a row $x$ in the stated set in $`\{0,1\}^N`$. Bob has all $2N$ table bits and the decoded word is $`z_i=b_i[x_i]`$. Any falsified input clause is a legal output. Both parties have their inputs from the start. All tests are exact and local computation is free. The minimum $D$ counts all physical vertices, including sinks, in a binary rectangle DAG. The root is the entire product. Children cover the whole parent and may overlap and enlarge it. An answer must work everywhere in its sink. The flat cover counts rectangles with common legal answers without routing them. This is the rectangle model of [Garg, Göös, Kamath and Sokolov, §§2.1–2.2](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3). Uniformity concerns the row sets alone. There is no distributional error or runtime randomness.

## A quantitative construction

Take the [two-address source](source.md) $S$ on $r$ used variables with $h$ clauses, where $`n=4^k\ge384`$, $`n\le r,h\le Bn`$ and $B$ is absolute. The full product needs more than $`2^{8n}`$ nodes by the external Walsh theorem and the separate one-sided transfer there. All remaining steps work with any such source and its corresponding lower bound.

Fix an odd integer $`d\ge1`$. Give each source variable a block of $d$ distinct variables with the original as center. In addition to $S$ on the centers, require equality between each center and each of its other positions by both binary implications. Call this formula $T$. Its $u=dr$ variables occur in $m=h+2(d-1)r$ clauses with $`\ell`$ occurrences. At fixed $d$ incidence is bounded. Apply [the indispensable triple construction and its graph bound](transfer.md) to $T$. The new size satisfies

```math
190dr\le N=435m+60\ell-15dr\le 1095Bdn . \qquad (1)
```

Indeed the initial occurrence count is at most $3h$, and each new equality contributes four occurrences. The upper expression before simplification is at most $615h-15r+1095(d-1)r$.

Let $C$ be a binary linear subspace on $r$ bits, uniform on every projection of at most $s$ coordinates. For $s=0$ there is no condition. Define the two domains on the **same** $F$.

* In $E$ constrain only the addresses on the $dr$ representatives of $T$. Their vector of $r$ block parities must lie in $C$. All other addresses are free.
* Swap these $dr$ positions bijectively with distinct coordinates that take constant **values** in the simultaneous filling, available from the Test groups in [the construction](transfer.md). Call the resulting row space $H$. Only addresses move. The formula, variable names and Bob tables stay fixed.

Both spaces have exactly $`2^{N-r}|C|`$ rows by choosing the parity vector, $d-1$ free bits per block and the remaining free coordinates. This proves the size assertion by (1).

### All small projections, with multiplicity

On a uniform row of either space, condition on the entire parity vector. Blocks are then independent and uniform subject to their own parity. In a partially exposed block with $`j\lt d`$ fixed addresses there are exactly $`2^{d-j-1}`$ completions for either parity. Only fully exposed blocks reveal their parity. A projection onto $I$ with

```math
|I|\le d(s+1)-1 \qquad (2)
```

contains at most $s$ such blocks. Their parities are jointly uniform. Thus every binary pattern on $I$ has multiplicity $`2^{N-r-|I|}|C|`$, including when $I$ also meets the free coordinates. The argument works for **each named subset** in both spaces.

### Every hard answer pulls back

Use the unrestricted binary lift of $S$. Copy its values around each equality block, then apply the simultaneous signed filling of $F$. Every final coordinate is a constant or a signed bit of $S$. For a signed bit Alice copies its source address and Bob copies the source table, complementing both entries for a negative sign. For constants use address zero and constant tables. Every constrained position in $H$ now has address zero, so its parity vector lies in $C$. This requires no condition on the values of the constants themselves.

A final clause violation on the image equals a particular violation of $T$. It cannot be a broken equality because of the repeated values. Thus each possible label gives one fixed violated clause of $S$. Applying the inverse images to **all** nodes as in [the source proof](source.md) gives

```math
D(F,H)\ge D(S,\{0,1\}^r)\gt2^{8n}. \qquad (3)
```

### The easy graph pays once for each parity vector

On the representative coordinates of $T$, split Alice's rows by the vector $`\lambda\in C`$ of block parities. For fixed $`\lambda`$, Bob predicts a bit for each block $i$ from its tables and $`\lambda_i`$ alone.

* If a table is constant, predict the value of the first such table.
* Otherwise every table is a bijection. There are two address words giving constant decoded bits, one for each bit. They are complements, so exactly one has parity $`\lambda_i`$ because $d$ is odd. Predict its decoded bit.

In particular, a block that decodes consistently is always predicted correctly. For each $`\lambda`$, Bob can split columns by a violated clause of $S$ on the predicted word, using at most $h$ leaves. Query the at most three actual centers of that clause by splitting on their addresses and selected cells. If they match, output the clause. Otherwise pass to a state for a mismatching center.

Keep only the block index, its parity, the actual center address and bit $z$, and the column condition that the prediction differs from $z$. This defines a rectangle containing every pair passed to it. All histories with those data use the same continuation. We give the $O(d)$ cost per block explicitly.

1. If there is a constant table with value different from $z$, Bob picks one such position by a binary tree with at most $d$ leaves. It cannot be the center. Return the corresponding failed implication.
2. In the remaining case there are no constant tables. Otherwise the prediction would be $z$. Bob forms the word of addresses giving $z$ everywhere. Its parity is opposite to the actual one. On a fixed binary subdivision of the block maintain an interval on which the two parities differ, retaining the two parities separately. Query both parties' left subinterval parities. If they disagree, descend left. Otherwise the parent disagreement implies a right disagreement, with each right parity given by its parent's and left child's parities. At a singleton the actual bit differs from $z$ by bijectivity. This position also cannot be the center.

In step 2 retain the known center and the column condition of bijectivity throughout. Each interval uses only constantly many rectangles and splits. Forgetting ancestor parities is legal since the new disagreement certifies the whole child rectangle. The subdivision has $2d-1$ intervals. Thus even the mismatch checks cost $O(dr)$ in total. This includes arbitrary constant, mixed and nonconstant tables.

A tree on $p$ possible local labels uses at most $2p-1$ nodes. The parity split and the per-vector clause splits with their center tests cost $`O(h|C|)`$. Apply [the graph transfer](transfer.md#graph-on-arbitrary-rows-and-tables) to handle all switches, guards, copies and helpers, which yields

```math
D(F,E)=O(N+h|C|). \qquad (4)
```

### Exact terminal price

Assume (2) reaches three. Each of the $4N/3$ clauses admits all eight address patterns on its scope. For each such pair, the rows of the indicated pattern times the columns making its selected bits falsify the clause give one valid rectangle. These rectangles cover.

For the converse pick one such row per pattern and a private word for the clause. Make the selected entries equal that word and the other entries opposite on its scope. Only this clause can label a rectangle containing the pair. If two patterns of the same clause shared a rectangle, crossing the first column with the second row would make some literal true, which invalidates that label. This proves the exact flat price by the [private witness argument of TRACE](https://github.com/amcnamara/research-complexity/blob/ad2b57d72e7610a4f86de9af0b47f1400e004328/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-trace/proof.md#model-and-a-general-terminal-bound). It also gives the minimum number of sinks when total size is unrestricted. Split to individual pairs, then redirect each to a containing canonical rectangle. A reachable binary graph with $L$ sinks has at least $2L-1$ vertices by edge counting.

## Parameters and conclusions

For fixed order $t$ choose an odd constant $`d\gt\max(t,3)`$. With $`C=\{0\}`$, (2) reaches $d-1$ and (4) is linear. The terminal bound matches this order. Equations (1) and (3) give the exponential lower bound. The same $d$ and formulas work in the next comparison.

For linear order choose $`0\lt\sigma\lt1/2`$ so small that $`B H_2(\sigma)\le1`$, where $`H_2`$ is binary entropy in bits. Take $`s=\lfloor\sigma r\rfloor`$. There exists a subspace $C$ as above of size at most $`2^{n+1}`$. Indeed take the image of a uniform binary matrix with $r$ rows and

```math
a=\left\lceil\log_2\left(\sum_{i=0}^s\binom ri\right)\right\rceil
```

columns. Each nonempty sum of at most $s$ distinct rows vanishes with probability $`2^{-a}`$. The union bound is strictly below one. Full rank on every such projection gives equal fiber sizes, including if the whole matrix has a kernel. This is the standard [linear subspace observation in Yehudayoff, §2.5, p. 27](https://yehudayoff.net.technion.ac.il/files/2015/10/AMclass1.pdf#page=27). For $`i\le s`$ each weight $`\sigma^i(1-\sigma)^{r-i}`$ is at least $`2^{-rH_2(\sigma)}`$. The binomial theorem gives $`a\le rH_2(\sigma)+1\le n+1`$. The random choice is solely an existence argument.

Set $`\delta=\sigma/(1095B)`$. Then $`\delta N\le d\sigma r\lt d(s+1)`$, so (2) suffices. At fixed $d$, the logarithm of (4) is at most $`n+O(\log n)`$, while (3) exceeds $`2^{8n}`$. The ratio therefore exceeds $`2^{6n}`$ for sufficiently large $n$, which is exponential in $N$ by (1). Conversely splitting rows then columns by clause gives at most $`2^{N+1}(4N/3)-1`$ nodes on either domain.

The same proof gives intermediate orders by choosing $`s=\lfloor t/d\rfloor`$ for $`t\le N`$ with $`s\le r`$. At fixed $d$, $t=o(N)$ gives a subexponential easy upper bound. For linear $t$, enumerating parity vectors cannot itself give a subexponential estimate when $s$ is linear, since projection alone requires $`|C|\ge2^s`$. This leaves open a different graph or construction at that scale.

**Scope.** This is a hand proof using the external theorem in [the source calculation](source.md) and the earlier pinned construction. The supervisor suggested combining a signed filling with uniform projections and a swap. The contribution here is the quantitative comparison on a single indispensable formula, including the common terminal optimum and the fixed-order linear case. The [earlier pairwise example](https://github.com/amcnamara/research-complexity/blob/59fd26b3012cd07db27e7f03712f737f50fe763d/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-merge/scopes.md) and TRACE comparison already show limitations of projections. We leave independent review, priority and a general fixed-gadget theorem open.
