# Balanced tables and one deletion charge per triangle

**Supervisor hand argument, 27 December 2026.** This is a candidate for [gadget and reuse](../../../../../OBLIGATIONS.md). The new test here concerns *ambient balanced measure*. The entries of a table are dependent. Even if a particular conditioning on pairs gives large mass to a rare cylinder intersection, its contribution can be bounded under the original balanced law. I also record the fixed-word argument developed during staffing. No independent verdict covers this note.

## Claim

Let $S$ be any total search relation on $n\ge1$ Boolean letters, with finite answer set. Let $w$ be its minimum binary subcube DAG width, counting fixed letters at every node including sinks. Alice has all $`[m]^n`$ rows for even $m$. Each Bob block is a length-$m$ string with exactly $m/2$ ones. Use independent uniform balanced blocks as ambient measure $\mu$. Allow **any** subset of tables of measure at least $`2^{-b}`$ as Bob's input domain, with integer $`b\ge0`$. The legal pairs form a product. Output any answer to $S$ on the selected bits $`y_i[x_i]`$.

Each communication node has a triangle $`a(x)\lt c(y)`$ for two real scores specific to that node. In both DAGs the root is full, each nonsink is covered by two children, overlaps, enlargement and sharing are unrestricted, and a sink has one answer valid everywhere in its set. There is no error, depth or distributional qualification. Count all physical communication vertices once, including sinks. Write $D$ for that count. For positive integers $t,d$ and a universal constant $K\ge1$ specified below, I get

```math
t\le w,\qquad m\ge16384K(t+d+b)2^{d/t}
\quad\Longrightarrow\quad D\gt 2^d . \qquad (1)
```

In particular at $b=0$ the implication holds for full binary tables by restriction, also for odd alphabet size on replacing $m$ in the hypothesis by the preceding even integer. Each party uses at most $`n\lceil\log_2 m\rceil`$ and $nm$ bits respectively. Rectangles are special triangles. No bound tending to infinity with $n$ alone at fixed $m$ follows.

**Attribution.** Use [SYNTH's ranked supports](../tickets/lift-synth/range.md), [GADGET's decision list deletion](../tickets/lift-localize/bound.md) and [TRACE's short requests](../tickets/lift-sparse/spread.md). The supervisor and GADGET converged on bounding a family of large intersections after planting. [GADGET's paired proof](https://github.com/amcnamara/research-complexity/blob/9d2a042ca014227960b6ca9a2b84ef120a6c7afb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-certificates/proof.md) uses fixed opposite pairs and compression. Its ingredients also give a shorter route to the size estimate by first choosing pairings on which Bob's set retains its density and then using the nested triangle argument. The separate estimate below controls the **original** balanced measure of every nested deletion, without changing to a favorable pairing. Count the lifting scale once.

## First matches on balanced blocks

Order any finite list of cylinders of width at most $t$ in individual table cells, with a final default. Let $F_i$ be the region where rule $i$ is first, with $`p_i=\mu(F_i)`$. I claim

```math
\sum_i p_i^{44/45}\le 8^t.
\qquad (2)
```

This implies a useful deletion rule. Suppose the domains $`Y_i`$ are nested in decreasing order and $`\mu(Y_i\cap C_i)\le\eta`$ for the listed cylinders $`C_i`$, excluding the default. The union is the disjoint union of $`Y_i\cap F_i`$ by choosing the first hit. Therefore it costs at most $`8^t\eta^{1/45}`$ by (2), since each summand is bounded by both $\eta$ and $`p_i`$. The domains may already incorporate every earlier deletion.

### A single block

Put $m=2H$. A uniform balanced block $X$ is a uniform $H$-subset. Equivalently draw a uniform perfect matching $P$ of the cells and independently select one endpoint per pair. Write $`Tf(P)=\mathbb E[f(X)\mid P]`$ for real $f$. All norms use probability measures. I claim $`\lVert Tf\rVert_2\le\lVert f\rVert_p`$ for $`p=15/8`$.

Take two independent orientations $X,Z$ of the same matching. Against independent uniform $H$-subsets the joint density depends on $`j=|X\cap Z|`$ and is

```math
A(X,Z)=\frac{c}{u_j},\qquad
u_j=2^{-H}\binom Hj,\qquad
c=\sum_j u_j^2=4^{-H}\binom{2H}{H}.
```

Indeed the intersection laws are $`u_j`$ and $`u_j^2/c`$ and both are uniform conditional on the intersection size. Each row and column of $A$ has mean one. For $`c_i=4^{-i}\binom{2i}{i}`$, the maximum $`u_j`$ equals $`c_{\lceil H/2\rceil}`$. The product for $`c_H/c_{\lceil H/2\rceil}`$ has factors $`1-1/(2i)`$ whose squares exceed $`1-1/i`$, giving $`A\ge1/\sqrt2`$. Thus in any row or column $`\lVert A-1\rVert_1\le2(1-1/\sqrt2)\lt3/5`$.

Also $`c\le1/\sqrt{H+1}`$ by induction using $`(1-1/(2i))^2\le i/(i+1)`$. Set $`w_j=1+(j-H/2)^2/H`$. We have $`\sum_j u_jw_j=5/4`$ and $`\sum_j1/w_j\le1+\pi\sqrt H`$ by integrating the unimodal function on both sides of its maximum, allowing one extra peak. Hence in any row or column

```math
\mathbb E A^{3/2}
=\sqrt c\sum_j\sqrt{u_j}
\le\sqrt{5c(1+\pi\sqrt H)/4}\lt 5/2 .
```

Consequently $`\lVert A-1\rVert_{3/2}\lt3`$. Interpolating the two norms gives a row and column bound for $`q=15/14`$ of
$`B=(3/5)^{4/5}3^{1/5}\lt7/8=p-1`$.
For independent uniform $X,Z$ and any real $g$, write $`U=|A-1|`$. Apply Hölder to

```math
\left(U^q|g(X)|^p\right)^{1/(2q)}
\left(U^q|g(Z)|^p\right)^{1/(2q)}
\left(|g(X)g(Z)|^p\right)^{1-1/q}.
```

The product is $`U|g(X)g(Z)|`$ and the expectation is at most $`B\lVert g\rVert_p^2`$. Set $`a=\mathbb E f`$ and $g=f-a$. The constant and centered terms separate, so

```math
\lVert Tf\rVert_2^2
\le a^2+B\lVert g\rVert_p^2
\le \lVert f\rVert_p^2 .
```

For the last inequality, $`F(z)=\lVert a+zg\rVert_p^2`$ has $`F'(0)=0`$. With $`v=a+zg`$, differentiation away from zeros and Hölder give

```math
F''(z)\ge 2(p-1)(\mathbb E |v|^p)^{2/p-1}
\mathbb E |v|^{p-2}g^2
\ge 2(p-1)\lVert g\rVert_p^2 .
```

For the second inequality split $`|g|^p`$ into the product of $`(|v|^{p-2}g^2)^{p/2}`$ and $`|v|^{p(2-p)/2}`$. Integrate on the finitely many intervals using continuity of the first derivative. The case $a=0$ follows by homogeneity.

### Products and cylinders

The same norm inequality holds for the product of the independent matching operators by Minkowski. In two blocks apply the first bound with the second matching fixed, interchange the outer $2$-norm and inner $p$-norm at an upper cost of the outer $p$-norm and inner $2$-norm since $p\le2$, then apply the second bound. Iterate. With $`p_i(P)=\Pr(F_i\mid P)`$ for all block matchings, this gives $`\mathbb E_P p_i(P)^2\le p_i^{16/15}`$.

For each fixed pairing the list becomes an ordinary decision list on independent orientations, with width at most $t$. Remove impossible terms, give useless indices mass zero and keep the first-hit regions. [Lovett, Wu and Zhang, Claim 2.9, Lemma 2.12 and Corollary 2.18](https://arxiv.org/pdf/1909.10658v2#page=12) at half-free probability give $`\sum_i p_i(P)^{2/3}\le8^t`$. Interpolate directly,

```math
p_i\le\left(\mathbb E_P p_i(P)^{2/3}\right)^{3/4}
       \left(\mathbb E_P p_i(P)^2\right)^{1/4}.
```

For positive $`p_i`$ this gives $`p_i^{44/45}\le\mathbb E_P p_i(P)^{2/3}`$. Sum to prove (2). Merely averaging the conditional first-hit bound would give the wrong Jensen direction.

## Hitting one prescribed word

Use [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7) with $K\ge1$ adjusted for binary logs. A uniform list of sets of size below $L$, $L\ge2$, is $R$-spread if the probability of containing any prescribed $j$ elements is at most $`R^{-j}`$. A sample retaining each element independently with probability $u$ misses every member with probability at most $\epsilon$ for $`0\lt u,\epsilon\le1/2`$ and $`R\ge(K/u)\log_2(L/\epsilon)`$. To handle repetitions make $`\lceil R\rceil`$ copies of each list entry with a fresh private element per copy. If a private element and $j$ real ones co-occur, a list of length $s$ has $`1/s\le R^{-j}`$, so their joint probability is at most $`R^{-j-1}`$. The distinct-set lemma applies. Dropping private elements only helps.

Write $`h=\lfloor m/4\rfloor\ge4`$. Consider the free letters only. A set of rows $A$ has density $\alpha$ in the corresponding product and is $R$-spread in its address cells. Fix any target word. All that matters in each balanced table is the uniform set of $m/2$ cells yielding its prescribed bit. For integer $k\ge2$ suppose

```math
(h-1)^{-k}\le\alpha\epsilon/2,\qquad
R/2\ge4K\log_2((k+1)/\epsilon).
```

I claim the chance that **no** row in $A$ realizes this word is at most $`2\epsilon`$. A row need not work simultaneously for all words.

Draw independent uniform $h$-subsets $`W_i`$ in the blocks, independently of an initially unrestricted uniform row $x$. Plant $`x_i`$ in a set $`Q_i`$ by adjoining it to $h-1$ uniform distinct members of $`W_i\setminus\{x_i\}`$. By permutation symmetry conditional on $Q$ the row is uniform in $`\prod_i Q_i`$. In that product call a member of $A$ bad if every member of $A$ there, including itself, agrees with it in at least $k$ letters.

**Intersection estimate.** The bad family has relative size at most $`(h-1)^{-k}`$. Identify each block with $[h]$. In one position move a symbol different from one to one whenever the new word is absent. This preserves pairwise agreement in at least $k$ places. A newly failing pair would include an unmoved word using the old symbol, whose mate using one had to be present. That mate and the pre-move first word would have failed before the move. Iterate to stability. Any shared non-one symbols can now be changed to one in just one of two words. Hence their sets of one-positions meet in at least $k$ places. The product measure of this set family at density $1/h$ bounds the original relative size from above.

Shift these subsets to the left, exchanging a later member for an earlier nonmember whenever the replacement is absent. Size and intersection are preserved by the same mate argument. Every resulting set has a prefix with at least $k$ more members than nonmembers. Otherwise, match each member greedily to an available earlier nonmember. The unmatched count is the maximum prefix excess including the empty prefix. Moving matched members to their partners gives a set still in the family meeting the original in fewer than $k$ places. For independent membership at $1/h$, $`(h-1)`$ raised to the running excess is a nonnegative martingale starting at one. Stop at excess $k$ or the last letter to obtain the claimed bound.

**Completion.** Average over $Q$ and condition the planted row on membership in $A$. Badness costs at most $`(h-1)^{-k}/\alpha\le\epsilon/2`$. The independent law of $W$ is unchanged. Except on $W$ of probability at most $\epsilon$, at least half the rows of $A$ admit some $Q$ and a witness $x'$ in $A$ in that product with fewer than $k$ coincidences. Choose one witness per such row. The cells of $x'$ outside $W$ are among the corresponding cells of $x$. These remainders have size below $k$ and are $`R/2`$-spread. An independent quarter sample hits a remainder with probability at least $`1-\epsilon`$.

Instead complete $`W_i`$ uniformly to size $m/2$ in each block. Conditional on the other blocks, hitting a remainder is constant or the disjunction of membership in some $s$ remaining cells, since each remainder uses at most one cell per block. The miss probability in the latter case is at most

```math
\left(1-\frac{m/2-h}{m-h}\right)^s\le(3/4)^s.
```

Replace the block laws one by one. This cannot lower the success probability. The unconditional completed law is exactly the balanced product. Each hit realizes the desired word, giving the claim.

## Triangle simulation and budget

Set $`s=t+d+b`$ and choose

```math
\delta=2^{-d-2},\qquad
\delta_B=2^{-d-b-2},\qquad
\eta=(\delta_B/8^t)^{45}=2^{-a},\qquad
k=a+d+8,\qquad r=4096Ks,\qquad \epsilon=\eta/4.
```

Here $`a=45(3t+d+b+2)\le135s`$, $`k\le140s`$ and $`\log_2((k+1)/\epsilon)\le150s`$. Thus $`r/8\ge2K\log_2((k+1)/\epsilon)`$. At $\alpha\ge\delta/2$ we have $`(h-1)^{-k}\le2^{-k}\le\alpha\epsilon/2`$. The address hypothesis gives $`(r/m)^t\le\delta`$.

Suppose $`D\le2^d`$. Start with the legal input sides. Visit each nonroot vertex once, children first. Use the live sets immediately before the vertex. Row masses are ambient uniform. Column masses always refer to the original balanced law.

* While residual rows have mass above $\delta$, choose a largest index set $I$ with some address pattern of conditional probability at least $`r^{-|I|}`$ in the residue. Its fiber has mass above $`\delta r^{-|I|}`$ and at most $`m^{-|I|}`$. Thus $`|I|\lt t`$. Maximality gives $r$-spread on other letters. Sort the fiber by increasing row score. As in SYNTH, assign and remove the upper half, retaining the lower half as its support, rounding both sizes up. The support has $`r/2`$ spread on free letters and projected density above $`(\delta/2)(m/r)^{|I|}\ge\delta/2`$ since these addresses on $I$ are fixed. Continue on the residue. Delete globally only the last residual rows.
* For each assigned row $x$ and each pattern on its $I$, take the live columns above the score of $x$ and intersect with the pattern cylinder at the fixed addresses. Mark intersections of mass at most $\eta$. All the underlying column domains at this vertex are nested **even across groups**, so (2) deletes their entire marked union for at most $`\delta_B`$. For every unmarked cell store the full intersection as it stood before deletion, crossed with that group's support. It is a rectangle in this triangle by score ordering. It may use rows other than $x$.
* Any pair live just after this vertex in its triangle gives a stored state with a memory set determined by its row alone. Every stored rectangle uses only inputs live before this vertex and hence live just after every child. Total losses are at most $1/4$ of the rows and $`2^{-b}/4`$ of the ambient column measure. At the full root take the final product with empty memory. Its rows are $`r/2`$-spread and its column mass exceeds $\eta$.

At a sink, project the state onto the free letters. Its row density is at least $`\delta/2`$ and spread at least $`r/2`$. Projection cannot decrease column density. Each prescribed free word is attained by some pair since the miss probability is at most $`2\epsilon\lt\eta`$. The answer works on the full memory subcube.

At an internal state with memory $J$, one child contains a subrectangle retaining at least half of each side. If at least half the rows see at least half the columns in the first triangle use the smallest of these nested neighborhoods. Otherwise take the remaining rows and their common complementary columns in the second child. The retained rows are $`r/4`$-spread outside $J$, and the columns have mass above $`\eta/2`$.

For each retained row take its child's assigned $I$ and request $`I\setminus J`$. Some row realizes every pattern on its own request with the retained columns. Otherwise select a missing pattern for each row. Condition the **ambient** table law on any perfect pairing in every block. Each demand now specifies fewer than $t$ independent orientation bits. Aligning their requested signs to one only shrinks the union, by fixing all other bits and counting the two possible values. The unsigned supports are $`r/8`$-spread, as each specified pair allows two addresses. Use the spread estimate at $`u=1/2`$, $`L=k+1`$. Averaging over matchings, at most $\epsilon$ mass avoids every demand. This contradicts the retained column mass.

At that one row forget down to $`I\cap J`$, then query $`I\setminus J`$. Each branch has a stored child state and can use its whole memory cube. A unary enlargement is a cover, or may be removed by using its children or sink answer directly. Physical rank decreases between transitions. The resulting finite subcube DAG has width below $t$, contradicting the premise even at $t=w$. This proves (1).

**Verification limit.** Run `python3 -B hour-three.py` in this directory. It checks planting, hypergeometric avoidance, greedy shifts, exact matching counts, conditional second moments on small events and the budget arithmetic. The norm estimate, product argument and uniform simulation are hand proofs. The current CHECK assignment addresses a different, rectangle-only statement.
