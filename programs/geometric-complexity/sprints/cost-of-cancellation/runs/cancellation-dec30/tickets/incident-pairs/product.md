# Independent origins preserve the correction ranks

**Author theorem, signed scalar cost.** Requiring the individual within-side pair inequalities on every incident gradient has a cost equivalent, for beating the counting scale, to the exact scalar circuit cost of a dense directed minimum cut. The two added groups can use the same circuit blocks on every price. They need contribute **no change at all** to the optimized internal correction ranks of the parent matched differences.

## The contract

Use the [parent matching experiments](../permutation-masks/local.md#1-a-tractable-binary-reference) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` on $b$ selectors, $b$ left labels and $b$ right labels, $`b\ge2`$, $`D=3b(3b+1)/2`$. All weights vary independently in $`[1,1+1/1024]`$, with penalty $`4b^2`$, over **all** partial permutations. The real support is computed for **all** prices by one signed affine and binary maximum graph. The following tests constrain the support polytope.

1. It contains every original word, gives the original support value on every test, and retains every original winning word as an exposed vertex there. Hence all individual cross-price slacks are correct. Each such vertex can be approached by an actual open execution.
2. Every incident full-dimensional gradient obeys [the four inequalities (1)](cuts.md#costs) between each within-left pair and its singles, and likewise on the right. The two groups may be fractional. Extra gradients can win.
3. We first allow independent origins. For example, the true left singleton need not agree on an **extra** gradient with the sum of its selector-left entries. The second condition applies even to the extra gradients. The first condition still includes the actual words with all coordinates consistent.

Let $`P(b)`$ be the minimum gate budget under these tests. Let $`R(b)`$ be the minimum for the following projected experiment. Delete both sets of payload singles and both sets of within-side pairs. The remaining **core** coordinates are selector singles, selector pairs, selector-left, selector-right and left-right. Retain property 1 on the projection. In a stronger variant $`P^*(b)`$ impose also that the projection of the whole proposed polytope to the core satisfies that projected experiment. In particular the required projected winners must still be vertices. No such extra projection premise is needed in the main comparison.

Write $`J(b)`$ for the minimum cost between the binary and McCormick hulls and $`M(b)`$ for directed cut value cost on $b$ nonterminal nodes as in [the single-face comparison](cuts.md). Then

```math
b^2+J(b)\le P(b)\le P^*(b)\le R(b)+2J(b),\qquad R(b)\le P^*(b),\qquad R(b)=O(D\log D).                      \qquad (1)
```

In particular the independent sum costs within a factor three of optimum in the stronger variant. Without the projection premise it costs at most twice optimum plus the counting-scale term. These are size comparisons, with the components independently optimized. The explicit tractable fractional alternative uses $`B_b`$ itself, giving

```math
b^2+M(b)\ \le\ P(b)\ \le\ O(D\log D)+2M(2b).                           \qquad (2)
```

Thus $`P(b)=\omega(D\log D)`$ **if and only if** $`M(b)=\omega(b^2\log b)`$. The same equivalence holds for a lower bound of order $`b^3/\log^k b`$ for any fixed $`k\ge0`$. To transfer from $P$ to $M$ use (2) at $`b=\lfloor n/2\rfloor`$ and pad the cut graph to $n$ internal nodes by zero capacities. The converse uses the left inequality directly. The upper-bound question at $`O(D\log D)`$ transfers both ways too. These equivalences do not assume a dichotomy between big-O and little-omega.

## Proof of the cost comparison

All deleted prices are zero on every test. For the last bound on $R$ use the [guarded support](../permutation-masks/local.md#5-one-global-support-retaining-the-tested-binary-vertices) from the parent. Restrict the remaining payload singleton prices to zero as well. This projects its exposed face to the hull of the projected winning words. They are distinct binary vertices because the one selected selector and its selector-left and selector-right entries recover every bit. The full core polytope contains every projected word. Restriction introduces no gates. More generally, projecting any graph eligible for $`P^*`$ by zero prices proves $`R\le P^*`$.

Take **any** admissible core $U$, and any two supplied bodies $`K_L,K_R`$ between $`C_b`$ and $`B_b`$. Take the Cartesian product

```math
U\times K_L\times K_R
```

in exactly these three disjoint sets of the original coordinates. Add the three all-real supports. There is no multiplication of gate counts. Every original word is in the product. At every tested price the exposed face is the exposed core face times the two entire side bodies. Each required binary side word is extreme because the body lies in a unit box and contains the word. Thus every required winner is an exposed vertex and **every** incident gradient satisfies both sets of pair inequalities, for every choice of incident executions. All original individual slacks are unchanged, even off the row on which a word wins. This proves the upper bounds by [the single-face comparison (2)](cuts.md#costs). Its [strict and tied gate count](cuts.md#a-compulsory-subproblem) supplies the lower bounds.

The upper comparison with $J$ is a statement about composing any already supplied components. The explicit control uses only the parent union of cubes, sorting and the standard fractional relaxation equivalent to cuts. The cut size estimate in (2) includes the $`2\binom b2+2b`$ sign gates. Exact comparison-based running times for flows do not supply that signed circuit bound at the counting scale.

**An adverse gradient.** At an empty left and right winning core word, take an independent binary right singleton. Its selector-right column is zero while its right single is one. It obeys every within-side test. Taking the fractional triangle of [the cut comparison](cuts.md#the-established-fractional-control) gives another extra vertex, now violating a joint inequality even on the right alone. Requiring the old projected joint face including the singles, or requiring all cross-group products at these extra vertices, would be a stronger contract.

## Optimization of corrections

Here the claim concerns the **displayed disjoint composition** of any core graph with any two side graphs. The lower cost comparison above allowed arbitrary redesign. An internal representation of a scalar function can change under redesign.

Use the normalized positive parts of [Sections 1–2 of the parent](../permutation-masks/sections.md#1-fixed-coefficients-and-varying-executions). Make each support graph homogeneous by taking its recession graph. This keeps its support and does not increase cost. Use this choice of graph for the entire internal comparison. In one block write $A$ for the transpose of its raw row matrix. For a vertex difference $p$, the difference of its two execution coefficient columns $u$ satisfies $Au=p$. The discrepancy against a section $S$ of $A$ is $u-Sp$. The direct output terms cancel. Full dimension of each body gives surjectivity of the raw map by the kernel argument in [the strict count](cuts.md#a-compulsory-subproblem). In the product write $A$ for the core map and $B$ for the two side maps together. The raw map is block diagonal with blocks $A,B$.

Take all matched addresses from [the pivot bound](../permutation-masks/trim.md#the-space-of-tables). At selector $i$ matched to left label $k$, compare the word with just that left label and no right label to the same word through right label $j$. Its core difference $p$ is one unit each on selector-right $ij$ and left-right $kj$. The remaining difference is just the right singleton $`e_j`$. This holds also for the corresponding unmatched pair with no left-right increment. In particular the entire difference is $`(p,Fp)`$ for **one fixed linear map** $F$ summing the selector-right entries down each column into the corresponding right single and zero elsewhere.

* Given **any** full linear section $S$, even mixing the blocks, set $`S_0x=\mathrm{pr}_0 S(x,Fx)`$ where projection takes the core coefficients. Then $`A S_0=I`$. Every execution of the product projects to executions of the core. Indeed an open full price region has open coordinate projection, and all core gates depend only on those coordinates. The correction column of the core is exactly the projection of the full correction. Rank on any sublist can only decrease.
* Conversely take **any** core section and choices of actual core continuations. In each independent side graph choose once a full-dimensional execution for each required side vertex. Every such region approaches zero because the graph is homogeneous. The left continuation can be the same on both words. On the right, the differences of the executions from the zero word to each singleton lift the independent coordinate vectors $`e_j`$. Prescribe them on these coordinates and extend to a linear section $T$ of $B$ by choosing arbitrary preimages on the other coordinate vectors. All product choices are simultaneous. Each product of the relevant open regions is open and approaches the tested price. For the section $`S_0\oplus T`$ the correction is exactly the core correction with zeros appended.

Consequently the lower envelopes of the attainable lists of ranks agree, even measuring **all sublists at once**. Equivalently any collection of upper bounds on these ranks is feasible in one graph if and only if it is feasible in the other. This includes the rank of one concatenation across overlapping slices. The choices of section precede the tested list. This is an existence statement for choices of continuations, and the projection inequality holds for every choice.

There is also an exact statement about the $c,d$ ranks in [the parent's refined theorem](../permutation-masks/trim.md). At zero price all gates of either homogeneous side graph tie, so **none** of their slots are active, on any realizing weight patch. The triangular backward map is block diagonal. For arbitrary fixed address lifts the active tables are therefore precisely the core tables from projecting the lifts, and every core list extends by choosing the required side preimages. For linear lifts use the section restriction and extension just proved. The full attainable families of these active tables, with the same labels on every patch, coincide. The same is true of both ranks. This remains valid regardless of tie choices in the two side graphs.

Thus forcing the individual endpoint inequalities cannot by itself limit correction reuse in these matched comparisons beyond the cost of the common side bodies. The previous conditional power bound on the core still applies when its ranks are bounded. No assertion is made that every control has small rank.

## Evidence

[Product.lean](Product.lean) checks restriction of a mixed section, exact zero extension and the span rank inequality for arbitrary column sets. All three results report `propext`, `Classical.choice` and `Quot.sound`. The execution, projection and cost arguments are hand proofs. [product.py](product.py) uses three labels, all 34 partial permutations, and the eight binary and four fractional vertices of each three-bit McCormick body. The test counts 1,341 distinct required incidences, checks all 193,104 product incidences and 45,594 cross-price evaluations, and verifies the common map on the endpoint increments. The fractional vertex characterization is also proved in the accompanying analysis of affine sections.
