# The cost of separating singleton witnesses along one transcript

**SYNTH · candidate · no direct probes.** At side and alphabet $`r=Q\to\infty`$, fixed band span and growing local cap $k$, the expected total extension dimension on the empty-witness transcript is $`Q^{\Omega(d)}`$, where $`d=r^2`$. This covers adaptive binary observations of arbitrary functions of the witness set. Each reply needs a low-degree implementation correct only where asked, with the band identity below. Products shared through binary-linear output maps can be charged just once. The finite bound (7) uses the joint settings constructed by GRID.

## Exact model

The input to the ordinary square grid has one Boolean table per site, with a bit for each tuple of labels on its incident edges. A witness is a labeling of all edges that selects an enabled tuple at every site. A legal mask enables at most $`k\ge1`$ tuples at each site, allowing zero. The answer is whether the witness set is nonempty. The witness uses $`2r(r-1)\lceil\log_2 Q\rceil`$ bits. One can check label ranges and each selected bit, and also check the cap in polynomial time if illegal inputs are to be rejected. The lower bound only uses legal inputs.

Fix all randomness, drawn independently of the mask, including coins for stopping and decoding. Questions, stopping and output depend only on the tape and preceding replies. A reply is one deterministic bit of the witness set given that history. There is no other input access. Assume almost sure termination and per-mask error at most $`\epsilon\lt1/2`$. There are finitely many masks at a fixed size, so exceptional nontermination tapes can be discarded simultaneously.

At each reached question $j$, a binary arithmetic DAG with free affine leaves and reuse gives that bit on **every legal mask reaching it**. Take a uniform bound $D$ on its formal output degree after cancellations, enlarging the bound to $d$ if necessary. Boolean reduction alone to degree at most $D$ also suffices. The [mixed band model (1)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#model) requires that the actual DAG function on the **whole Boolean cube** be

```math
 P_j(X)=\bigoplus_\nu\lambda_{j\nu}\left(\prod_i f_{\nu i}(X)\right).
 \qquad (1)
```

Each product uses a finite extension $`F_\nu/\mathbb F_2`$ and a binary-linear map to the base field. Each arbitrary factor sees tables within $`L+1`$ consecutive rows or $`L+1`$ consecutive columns, $`L\ge1`$. Orientations and overlaps are unrestricted within this rule. We can list the union of the products along the empty-witness transcript, with zero maps where unused. Charge $`R_*=\sum_\nu [F_\nu:\mathbb F_2]`$ for that list. With separate lists the sum $`\sum_j R_j`$ counts every occurrence and is at least $`R_*`$. Choices of the lists and the DAGs may depend on the tape and transcript.

## One family of test inputs

Use [GRID's separated paths](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#one-test-for-all-band-positions). For $`r\ge4(L+1)`$ put

```math
 m=(L+1)\left\lfloor\frac r{4(L+1)}\right\rfloor^2,\qquad M=Q^m.
```

In every complete tile of side $`4(L+1)`$, for $`0\le i\le L`$ go from $`(0,i)`$ down to $`(3L-i,i)`$ and then right to $`(3L-i,3L)`$. The leftmost paths turn lower so the paths are vertex-disjoint. In both coordinates the start and end ranges are separated by at least $`2L`$ within a period and by at least $`4(L+1)-3L`$ across a period boundary. No allowed factor sees both a start and an end, even of different paths.

Index rows and columns by $`a,c\in[Q]^m`$. Starts and ends have one prescribed tuple carrying their respective labels, controlled by separate bits. At each of the $p$ interior vertices of these paths retain the $Q$ equal-label tuples on its two path edges, with independently varying bits. All other vertices have one prescribed tuple controlled by one bit each. Every unused edge has a single fixed label in these tuples. All unspecified bits are zero. Write $`s,t`$ for the $m$ start and $m$ end bits and $x$ for the rest, grouped in $`d-2m`$ tables.

Off the diagonal there is never a witness. On $`a=c`$ the only possible witness is the fixed labeling $`\alpha_c`$ constant along each path. It occurs exactly when all terminals are enabled and $`K_c\subseteq x`$, identifying a bit mask with its support. Here $`K_c`$ contains the one bit selected by $`\alpha_c`$ in every nonterminal table. In particular it gives a legal singleton example. The same witness is present whenever this condition holds, regardless of the other enabled rows.

## Selecting a different question in each column

On a fixed tape let $`z_j`$ be the bit on the empty-witness transcript at step $j$. Let $`\Delta_j`$ consist of labels $c$ whose singleton execution first departs from this transcript at $j$. A tape can also fail to separate some labels. For $`c\in\Delta_j`$, **every** legal test mask in column $c$ reaches $j$. Its witness set is either empty or $`\{\alpha_c\}`$. Thus the reply equals

```math
 z_j+[a=c]\left(\prod_i (s_i t_i)\right)[K_c\subseteq x]
 \qquad (2)
```

on these masks over the binary field. This includes the cases $`z_j=1`$ and a nonlinear dependence on sets with many witnesses. The diagonal entries for labels separated earlier can be arbitrary in the DAG at $j$. We never use those entries.

Sum the DAG values over all $`s,t`$ and denote the resulting matrix by $`B_j(x)`$. On the indicated legal inputs (2) becomes $`[a=c][K_c\subseteq x]`$. The constant cancels. In the squarefree polynomial of each entry only monomials using **all** terminal bits survive the sum, so the degree in $x$ is at most $`D'=D-2m`$. Indeed a missing bit duplicates the contribution, while the full terminal monomial sums to one. This uses the output degree before expanding any band products.

## Exactly which moments suffice?

Fix a pool $`\mathcal X`$ of $H$ nonterminal settings and a set $A$ of tested labels, both independent of the tape. Settings can be dense. For a support $S$ write $`v_S=([S\subseteq x])_{x\in\mathcal X}`$. Call $S$ forbidden if some table has more than $k$ bits in $S$. Suppose

```math
 v_{K_c}\notin
 \mathop{\mathrm{span}}\nolimits_{\mathbb F_2}
 \{v_S:S\text{ forbidden},\ |S|\le D'\}
 \qquad(c\in A).
 \qquad (3)
```

For each $c$ choose weights $`w_c`$ on this same pool annihilating that span and giving one on its signal vector, by extending a basis. Equivalently, (3) is necessary and sufficient for this **individual linear recovery** against all forbidden residuals. Indeed each forbidden monomial through degree $`D'`$ vanishes on the legal down-set, and is possible as a residual there. It can even be multiplied by the terminal bits to fit the original degree bound and arise from a product of individual input bits. This criterion concerns this recovery step only. No moments are required on other legal supports. One common functional recovering all targets is stronger. For one three-bit table at cap two, settings $`110`$ and $`011`$ preserve each singleton under a suitable individual selection. Their two response rows and their XOR all have even weight, so no single selection preserves all three.

To apply (3), subtract $`[a=c][K_c\subseteq x]`$ from $`B_j(x)_{ac}`$ for $`c\in\Delta_j`$. For a legal support $S$ the squarefree coefficient of the residual is the XOR of its values on subsets of $S$. Every smaller support occurs evenly many times, and all the evaluated masks are legal, including blanks. Hence all legal coefficients vanish separately. Only forbidden monomials through degree $`D'`$ remain. We have proved the column identity

```math
 \sum_{x\in\mathcal X} w_c(x) B_j(x)_{\bullet c}=e_c
 \qquad (c\in A\cap\Delta_j).
 \qquad (4)
```

## Price of sharing

At each fixed $x$ a product in (1) has the form $`U_\nu(a,s)V_\nu(c,t)`$. Keep the same grouping for every use. Its contribution to $`B_j(x)`$ is

```math
 \lambda_{j\nu}\left(
   \left(\sum_s U_\nu(a,s)\right)
   \left(\sum_t V_\nu(c,t)\right)\right).
```

Expand the summed left factor in a binary basis of $`F_\nu`$. Each coordinate, viewed as a vector indexed by $a$, is independent of both $c$ and $j$. The basis element itself can be absorbed into the projected right coefficient. Thus **all** columns of all $`B_j(x)`$ together lie in the span of at most $`R_*`$ left vectors for this setting. Even different maps at different uses do not change these left vectors. The terminal blanking sums cost no further dimension.

Across the pool these spaces have joint dimension at most $`H R_*`$. Equation (4) places distinct coordinate vectors in this space, one per separated label under test. In particular

```math
 |A\cap\Delta_j|\le H R_j,\qquad
 \sum_j |A\cap\Delta_j|
 =\left|A\cap\bigcup_j\Delta_j\right|\le H R_* .
 \qquad (5)
```

Repeating an unchanged question along this transcript separates no additional labels. Repeated use of a product inside different questions is covered by the joint bound. More generally it suffices to have a common left span of the stated dimension at each pool setting. Sharing arbitrary gates or permitting a nonlinear readout of shared features alone gives no such span.

Couple the empty run and each singleton run with the same tape. Different decisions require a first differing reply because there is no other input access. For each $c$ the probability of separation is at least $`1-2\epsilon`$ by the two error guarantees. Taking expectations in (5) gives

```math
 \boxed{\displaystyle
 \mathbb E\sum_j R_j\ \ge\ \mathbb E R_*
 \ \ge\ (1-2\epsilon)|A|/H .}
 \qquad (6)
```

The factor is $`1/3`$ at error $`1/3`$, or $`2/3`$ for one-sided error with no false positives. The two-sided coupling constant alone is tight. Mix unconditional acceptance and rejection with probabilities $`\epsilon`$ each, and an exact decision with the remaining probability. The latter can always ask for the full witness indicator vector one bit at a time, each a product of site bits of degree $d$. This separates with probability exactly $`1-2\epsilon`$ on each singleton. No simultaneous good tape for all singleton inputs was assumed.

## Instantiation on the square

Take $`A=[Q]^m`$. If $`k\ge Q`$ all retained bits can be enabled simultaneously, so $`H=1`$ works without a degree bound by (2) and the terminal sums directly. Otherwise take $`h=D-d\ge0`$. Use the following sufficient hypothesis on the $p$ independent interior tables, a weakening of [GRID's individual moment problem](https://github.com/amcnamara/research-complexity/blob/08c513c8656851de0c866691e45f2b7e2cb7fb7f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/interpolation.md#moment-problem).

* There are $T$ joint settings of those tables. For each path labeling $c$ there are binary weights on the settings giving moment one on the tuple of singleton supports matching $c$ along its paths.
* For the same weights the moment vanishes on tuples of **nonempty** supports $`S_v`$ with some $`|S_v|\gt k`$ and $`\sum_v(|S_v|-1)\le h`$. Intermediate moments are arbitrary.

Extend each setting by enabling the single prescribed tuple at every remaining nonterminal site outside the paths. Sum over independent blanking of all $`d-2m`$ nonterminal sites, including the interiors. Repetitions can be collected modulo two. A missing site now gives zero moment. For a support using every site the exterior bits cost $`d-2m-p`$ and the interiors cost at least $p$, leaving excess at most $`D'-(d-2m)=h`$. Blanking preserves each such monomial's original moment. This proves (3) with

```math
 H\le 2^{d-2m}T,\qquad
 \mathbb E R_*\ge \frac{Q^m}{3\cdot 2^{d-2m}T}
 \quad(\epsilon=1/3).
 \qquad (7)
```

A signal family of smaller size still gives (6). For the exponential conclusion it suffices that $`\log_Q(|A|/H)=\Omega(d)`$. The $p$ interior tables are independent even on the same path. Replacing them by one per path without adjusting the excess can miscount a pair of different singleton labels.

**Separate input from GRID.** Use the [finite branching estimate (14) and choice (15)](https://github.com/amcnamara/research-complexity/blob/3dc88bebffddad73484fcc57d508e21bcc1ebff5/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.md#exponent) with $p$ in place of its number of seams, and $`b=t=\max\{j\ge1:j^j\le k\}`$. This gives even a common functional with

```math
 \log_Q T\le
 \left\lfloor h/b\right\rfloor
 \left(2+\log_Q(2pb)+3b\log_Q2\right).
 \qquad (8)
```

Here $`Q=r`$, $`p\le d=r^2`$ and $`b\le k\lt Q`$, so the logarithm involving $p$ is bounded. Also $`b\log b\le\log Q`$, so the last term is $`o(1)`$ as $`k\to\infty`$. With $`D=O(d)`$ this gives $`\log_Q T=o(d)`$. There is no use of the larger alphabet premise of GRID's (16). The [later estimate (24)](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/grid.md#removing-the-large-alphabet-hypothesis-in-the-lower-bound) is also sufficient. Its generality in the alphabet is unnecessary here.

The blanking cost is $`Q^{o(d)}`$, so (7) gives $`\mathbb E R_*\ge Q^{m-o(d)}`$. For fixed span $`m=d/(16(L+1))+O_L(r)`$. With $`r\ge8(L+1)`$ one also has $`m\ge d/(64(L+1))`$. These estimates count extension dimensions. They do not bound the size of an arbitrary arithmetic DAG after redesign.

## Verification and attribution

The supervisor proposed the first-difference test and the common-coordinate charge. The test combines DECISION's [empty transcript comparison](https://github.com/amcnamara/research-complexity/blob/f93fa022e9116c6b7d104d0dca7f43dc9ce8f155/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-interleaved/README.md#threshold-and-cost) with GRID's sparse path and moment arguments. The new step is to select entire columns across different reached questions. This allows individual weights on one pool and absorbs both terminal sums at no dimension cost. The application does not use a projection from fixed random weights.

[check.py](check.py) tests two short paths and one extra site. All 207,345 reached legal comparisons pass, nine deliberately wrong answers occur after departure and 15 old diagonal entries survive filtering. All nine selected columns are correct. Omitting blanking leaves a forbidden residual. The code also checks the three-bit pool and 1,024 terminal sums with all binary-linear maps from $\mathbb F_4$. For contrast, testing whether an extension product equals one gives a permutation matrix on the three nonzero elements, of rank three despite extension dimension two.

[Charge.lean](Charge.lean) proves vanishing on a down-set by induction, weighted cancellation of all forbidden residual terms under the moment assumption, the terminal factor identity and the joint dimension bound. For `ReplyCharge.shared` take the type of labels to be the separated labels in $A$, use the first differing question in each selected column, take zero baseline after terminal summation, and index the coordinates by the shared binary expansion. The matrix product in the proof is exactly the identity on these labels. Lean assumes the reached equalities, residual expansion with degree bound, pool conditions and common factors. The grid geometry, actual protocol, probability, degree reduction, construction of settings and identification of the factors are hand arguments or separately cited inputs.
