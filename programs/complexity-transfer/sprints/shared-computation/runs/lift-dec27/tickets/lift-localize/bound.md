# A linear exponent in the number of Index addresses

**Candidate for the gadget obligation.** Let $S$ be any total search relation on $n$ Boolean letters and let $w$ be its minimum subcube DAG width. Write $D$ for the number of distinct vertices of any exact binary rectangle DAG solving the full $m$-address Index lift. For a universal constant $C$, and any positive integers $t,d$,

```math
t\le w,\qquad m\ge C\bigl(\log_2(2n)+t+d\bigr)2^{d/t}
\quad\Longrightarrow\quad D\gt 2^d. \qquad (1)
```

In particular, at $`m=\lceil(\log_2 n)^3\rceil`$ and $`w=\Omega(n)`$, taking $d=t$ a small constant times $m$ gives $`D\ge2^{\Omega(m)}`$. At this range the same holds already when $`w=\Omega(m)`$, with a constant depending on the width guarantee. No certificate bound, algebraic degree, change of source or restriction of the inputs is needed.

The key is to order the exceptional column patterns at one vertex as a decision list **on the entire table cube**. A bound on the first satisfied term controls the union of all their intersections with the surviving columns. It costs exponentially little even when the number of row groups exceeds any fixed exponential in $t$.

## Model and costs

Alice holds $`x\in X=[m]^n`$, Bob holds $`y\in Y=(\{0,1\}^m)^n`$, and $`z_i=y_i[x_i]`$. Input costs are $`n\lceil\log_2 m\rceil`$ and $nm$ bits. All pairs are legal. The root is the full product, each internal rectangle is contained in the union of its two children and each leaf carries one answer valid for all its pairs. Children may overlap or enlarge the parent. There is no depth bound. Count every physical node, including all sinks, once.

The source DAG has the same covering and answer rules on the Boolean cube with subcubes in place of rectangles. Width is the maximum number of fixed letters, including at leaves. A query splits one subcube into its two halves. Forgetting letters enlarges a subcube and so is a valid cover. A single-child enlargement before a split can use the enlarged cube's two children directly. Before a terminal it can just use that terminal's answer.

## The column estimate

Write $`\mu`$ for ambient uniform measure on a Boolean cube. A cylinder specifies values of at most $t$ distinct bits. Suppose $`C_1,\ldots,C_s`$ are such cylinders and $`Y_1\supseteq\cdots\supseteq Y_s`$ are any nested sets, with

```math
\mu(Y_i\cap C_i)\le\eta\quad(1\le i\le s).
```

Then

```math
\mu\left(\bigcup_{i=1}^s(Y_i\cap C_i)\right)
\le 8^t\eta^{1/3}. \qquad (2)
```

Only equal domains are needed for rectangles. The nested formulation explains exactly which order is sufficient.

**External input.** Lovett, Wu and Zhang, [Decision List Compression by Mild Random Restrictions, JACM 68(6), 2021](https://doi.org/10.1145/3485007), **EXTERNAL-PUBLISHED**. Locators below refer to [arXiv v2, February 18, 2020](https://arxiv.org/pdf/1909.10658v2#page=8). For a list of width $t$ with distinct rule indices including the default, let $`p_i`$ be the probability that rule $i$ is first to match a uniform input. Let $`q_i`$ be the probability that $i$ can still be first on some completion after independently leaving each variable free with probability one half and fixing the others to independent fair bits. [Claim 2.9 and Lemma 2.12](https://arxiv.org/pdf/1909.10658v2#page=10) and [Corollary 2.18](https://arxiv.org/pdf/1909.10658v2#page=12), at $`\alpha=\beta=1/2`$, give

```math
\sum_i q_i\le 8^t,\qquad p_i^2\le q_i^3. \qquad (3)
```

Use the cylinders **alone**, in the displayed order, with a final always-true default. If a cylinder is already always true one may truncate there. Unreachable later indices have zero first-hit probability. Empty lists of exceptional cells have zero cost. Let $`F_i`$ be the region where cylinder $i$ is first. A point of $`Y_j\cap C_j`$ has first match $`i\le j`$ and therefore lies in $`Y_i\cap F_i`$. Conversely every such point belongs to the union. Thus (2) follows by summing the disjoint masses $`a_i=\mu(Y_i\cap F_i)`$ over nondefault rules. Indeed

```math
a_i^3\le \eta p_i^2\le\eta q_i^3,\qquad
\sum_i a_i\le\eta^{1/3}\sum_i q_i .
```

No distributional assumption is made on the sets $`Y_i`$. Applying (3) under the conditional law on those sets would be unjustified. For equal domains one can also use [Theorem 2.2](https://arxiv.org/pdf/1909.10658v2#page=7) directly. A sublist approximating the union of cylinders to ambient error $`2^{-d-2}`$ retains at most $`2^{O(t+d)}`$ of the original cylinders. Intersection with the common domain preserves that error bound.

## A full-range row

A nonempty row set $A$ is $R$-spread outside $J$ if specifying addresses on any $i$ distinct letters outside $J$ has probability at most $`R^{-i}`$ on a uniform row of $A$. Suppose the addresses on $J$ are fixed throughout $A$. Let $B$ be a set of tables. If

```math
\mu(B)\gt\epsilon,\qquad 0\lt\epsilon\le1/2,\qquad
R\ge 2K\log_2(\max(2,n)/\epsilon),
```

some row $`x\in A`$ realizes **every** Boolean pattern outside $J$ as $y$ varies in $B$.

Here $`K\ge1`$ is the absolute constant, enlarged for binary logarithms, in [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), **EXTERNAL-PUBLISHED**. To recall the argument, if every row missed some pattern, choose one missing pattern for each row. The union of the corresponding table cylinders avoids $B$. Changing the requirements on one cell to demand one everywhere can only decrease the size of the union. With other cells fixed, either both values work independently of this cell, or the viable demands on it coalesce to at most one value. Repeat for every cell.

The resulting all-one cylinders use the sets $`\{(i,x_i):i\notin J\}`$ for $`x\in A`$. They are distinct since the addresses on $J$ are fixed. A specified subset $P$ of cells is contained with probability at most $`R^{-|P|}`$ by row spread, with probability zero for inconsistent requirements. The cited lemma with inclusion probability $1/2$ gives union mass at least $`1-\epsilon`$, a contradiction. When all letters are fixed, the only free pattern is empty and the claim is immediate.

## Process the graph once

Take $`n\ge1`$ and put

```math
\delta=2^{-d-2},\qquad \eta=(\delta/8^t)^3,\qquad
r=4K\bigl(\log_2(2n)+9t+3d+8\bigr).
```

It suffices to prove (1) under $`m\ge4r\,2^{d/t}`$, which follows for instance with $C=192K$. Then $`(r/m)^t\le\delta`$ and $`r/2\ge2K\log_2(4\max(2,n)/\eta)`$. Assume $`D\le 2^d`$. Begin with all rows and columns live. Process nonroot nodes in any order with children before their parents. At a node $v$ first intersect its two sides with the corresponding live sets. Denote the two resulting sides by $U,V$.

**Rows.** While the residue of $U$ has ambient density greater than $`\delta`$, choose a largest set $I$ of letters with an address pattern of conditional probability at least $`r^{-|I|}`$ in the residue. The empty set qualifies. Extract all rows of the residue with this pattern as a group $A$. Its density is greater than $`\delta r^{-|I|}`$ and at most $`m^{-|I|}`$. Thus $`|I|\lt t`$. The group is $r$-spread outside $I$, since any violation would give a strictly larger eligible set in the same residue. Remove this group from the residue and continue. Delete only the final residue from the globally live rows.

**Columns.** For each group the addresses $`\alpha_i`$ on $I$ are common. For every bit pattern $`b\in\{0,1\}^I`$ form the cylinder $`C=\{y:y_i[\alpha_i]=b_i\ (i\in I)\}`$. It fixes fewer than $t$ individual table bits. If $`\mu(V\cap C)\lt\eta`$ mark that entire cell as exceptional. Otherwise store $`A\times(V\cap C)`$ with memory $`(I,b)`$. Evaluate **all** groups against the same $V$ before deleting anything at this step. Delete the union of the marked cells from the globally live columns. By (2) that deletion costs at most $`8^t\eta^{1/3}=\delta`$, regardless of the number of groups.

A stored rectangle remains as formed. It uses rows and columns live immediately before $v$. These may be marked later, including in another group at $v$. For any pair in the original rectangle of $v$ still live immediately **after** $v$, the row has a group determined independently of the column and the corresponding decoded cell is stored. This is the only guarantee required on entering $v$.

## Carry the memory through any merge

The total loss on each side is at most $`D\delta\le1/4`$. At the root take the product of the final live sets with no fixed letters. Its rows are $r$-spread, as any nonempty specified pattern on $i$ coordinates has probability at most $`(4/3)m^{-i}\le r^{-i}`$. Its column density is at least $`3/4\ge\eta`$.

At a current vertex let $`A\times B`$ be its stored rectangle or the root product. It fixes decoded letters $J$ to the remembered values and has fixed addresses on $J$. Its rows are $r$-spread outside $J$, and $`\mu(B)\ge\eta`$. The intended source state is the **whole** subcube specified by the memory. At a leaf, the full-range row argument with $`\epsilon=\eta/4`$ realizes every extension of this memory inside the rectangle. Hence its one label works on the whole subcube.

At an internal node, one original child contains $`A'\times B'`$ retaining at least half of each current side. If the first child fails this on rows, the rows it misses crossed with all of $B$ belong to the second child. The same argument works for columns. Otherwise take the intersections with the first child. This only uses the two-child cover. Every pair in the chosen subrectangle was live immediately after that child, since the current state was formed from inputs live before processing the current vertex, or from the final live sets at the root.

The rows of $`A'`$ are $(r/2)$-spread outside $J$ by the factor-two loss on nonempty patterns. The density of $`B'`$ is at least $`\eta/2`$. Choose a full-range row $x$ there, using $`\epsilon=\eta/4`$. Its child group has a fixed set $I$ of size less than $t$. Forget $`J\setminus I`$ and query $`I\setminus J`$. Every resulting assignment on $I$ agreeing on the overlap is attained at this same $x$ with some $`y\in B'`$. The corresponding child cell is stored. Enter it with exactly the new memory on $I$. Its continuation covers all completions, even ones inconsistent with forgotten values.

This gives a finite source derivation by induction from the leaves. The maximum width is at most $`\max(|I|,|J|)\le t-1`$ on each transition. One may duplicate the source derivation since only its width matters. All error bounds were applied once per original communication vertex, independently of the number of incoming edges or histories. This contradicts $`w\ge t`$, proving (1).

## Parameter check

Write $`L=\log_2 n`$, $`m=\lceil L^3\rceil`$. The two inputs cost $`3n\log_2 L+O(n)`$ and $`nL^3+O(n)`$ bits.

* For linear $w$, take $`t=d=\lfloor m/(8C)\rfloor`$. The right side of the address condition is at most $`2C(1+L)+m/2\le m`$ eventually. The exponent is $`\Omega((\log n)^3)`$.
* For $`w=\Theta(L)`$, take $t=w$ and $`d=\lfloor t\log_2 L\rfloor`$. The required address count is $`O(L^2\log L)=o(m)`$. Thus the $`\Omega(L\log L)`$ exponent survives. More precisely, taking $`d=\lfloor t(2\log_2 L-\log_2\log_2 L-a)\rfloor`$ also works for a sufficiently large fixed $a$ depending on $C$ and the upper constant in $`w=O(L)`$. The product in (1) is then $`O(2^{-a}L^3)`$.
* For fixed $m$ the condition fails as $n$ grows. The result gives no upper bound in that regime. Nor does it show that the new exponent is optimal.

## Dependencies and status

This argument uses the [stopped row partition](../lift-gadget/rectangle.md) at `c526cdd30b22cc79a0b7b541b6606d36d121f0f9` and the [single-child transition of SYNTH](../lift-synth/range.md) at `412e90d8004438097c85b921a4df031c72dffaf4`. Both build on [Lovett et al., full version, Sections 6–7](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=19). Their earlier count paid for a separate error allowance for every row group, leading here to an exponent of order $`m/\log m`$. The new step for this ticket is the use of (3) on ambient cylinder tests to obtain (2) before any conditioning. The proof uses neither direction of the graduated lifting equalities nor a polynomial calculus premise.

This is a hand proof conditional only on the cited published ingredients. The communication lower bound concerns rectangles. No independent review or priority claim.
