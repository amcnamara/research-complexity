# A length-independent threshold for finite output alphabets

**Supervisor candidate, 27 December 2026.** The [independent verdict](../tickets/lift-check-certificates/review.md) at `5fadc5f8a2211f3c00047ced010d4f9becfa2e2b` covers the Boolean rectangle statement only. Here I use two copies of each symbol in small blocks, which allows a planted row and a second draw to coexist. A transposition bound handles requests for different symbols at different addresses. This extends the [balanced argument](balanced.md) and [SYNTH's ordered supports](../tickets/lift-synth/range.md) to arbitrary finite alphabets. It is a hand argument pending separate review.

## Statement

Write $`[q]=\{1,\ldots,q\}`$ with $`q\ge2`$. Let $S$ be any total search relation on $`[q]^n`$, $`n\ge1`$, with finite answer set. Let $w$ be its minimum subcube DAG width. These nodes are products fixing some letters, the width counts the most letters fixed at any node including sinks, and covers may have up to $q$ children. Alice has $`x\in[m]^n`$, Bob has tables $`y\in[q]^{nm}`$. Solve $S$ on the word $`(y_i[x_i])_i`$. A communication node is a triangle $`a(x)\lt c(y)`$ for two arbitrary real scores, with **binary** covers. Rectangles are special cases. In both models require a full root, children jointly covering their parent, and a single valid answer throughout each leaf. Overlap, enlargement, depth and reuse are unrestricted. Error is zero. Let $D$ count physical communication nodes once each, including sinks.

The first domain is the full product. A second domain, for $`2q\mid m`$, has all rows and any subset of Bob's tables of density at least $`2^{-b}`$ among the tables having each symbol exactly $`m/q`$ times per letter. Use integer $`b\ge0`$, taking $b=0$ for the full product. The two input encodings cost $`n\lceil\log_2 m\rceil`$ and $`nm\lceil\log_2 q\rceil`$ bits. For positive integers $`t,d`$, with $`\lambda=\lceil\log_2 q\rceil`$ and the absolute spread constant $`K\ge1`$ below, my claim is

```math
t\le w,\qquad m\ge4096Kq(t\lambda+d+b)2^{d/t}
\quad\Longrightarrow\quad D\gt2^d. \qquad (1)
```

Compare [de Rezende and Vinyals, full version, Theorem 2.1 (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6), which already allows every threshold through the actual width and has denominator $`Aqt\log(mn)`$ inside the power. [SYNTH's finite-alphabet argument](../tickets/lift-synth/range.md#finite-alphabets-and-the-author-version) uses a term for the length of a certificate excluding an answer. In (1) neither length enters. For fixed $q$, full tables and $`w\ge m`$ this permits $`d=t=\lfloor c_qm\rfloor`$ for small fixed $`c_q\gt0`$ and sufficiently large $m$. There is no growing exponent from this calculation at fixed $m$.

## The column law and the first matching rule

On full tables restrict to the first $`m'=2q\lfloor m/(2q)\rfloor`$ addresses per letter and pad the rest by fixed symbols. On the second domain use $`m'=m`$. In each letter partition these addresses into $`H=m'/(2q)`$ blocks of size $2q$. On each block take a uniform random ordering of two copies of every symbol, independently over all blocks. Write $\mu$ for this product law. For the second domain, averaging first over uniform partitions gives uniform balanced tables by permutation symmetry. Fix partitions retaining at least $`2^{-b}`$ column mass. Restrict every node by the same two local restrictions. Neither its scores nor its physical cost need increase.

For any ordered list of cylinders specifying at most $t$ cells each, write $`F_i`$ for the event that cylinder $i$ is first to match, $`p_i=\mu(F_i)`$. I claim

```math
\sum_i\sqrt{p_i}\le (8q^2)^t . \qquad (2)
```

Sample a table and reveal each individual cell with independent probability $`\theta=1/(4q)`$. The chance that this partial assignment admits some completion in $`F_i`$ is at least $`\sqrt{p_i}`$. Indeed reveal even the **whole** of every touched block. This reveals independent blocks with probability at most one half each and only reduces that chance. For any event of probability $p$ on independent blocks, induct on the number of blocks. For the next block let its section masses be $`p_j`$ and their maximum $M$. When hidden the union of sections has mass at least $M$. When shown, the average of $`\sqrt{p_j}`$ is at least $`p/\sqrt M`$, for $M\gt0$. Induction gives at least $`(\sqrt M+p/\sqrt M)/2\ge\sqrt p`$ overall. Zero mass and the empty product are immediate.

For a partial assignment admitting a completion first matching $i$, fix its still hidden tested cells to the required values. The new restriction forces this match, and no earlier rule is forced since that completion survives. Hence one can read off $i$ as the first forced rule. Given this image and the subset of its tested positions newly fixed, the input restriction is recovered by unfixing them. On fixing one additional feasible cell, the ratio of old to new restriction probabilities is at most $`(1-\theta)2q/\theta\le8q^2`$. Indeed each feasible symbol has conditional probability at least $`1/(2q)`$. Summing over subsets more precisely gives the factor $`(1+(1-\theta)2q/\theta)^t\le(8q^2)^t`$. This proves (2), including impossible rules by assigning mass zero.

Consequently the union of all tiny intersections $`Y_i\cap C_i`$ of mass at most $\eta$, with $`C_i`$ the listed cylinders and $`Y_i`$ decreasing nested domains, has mass at most $`(8q^2)^t\sqrt\eta`$. List only tiny intersections. Every point in the union is in its first matching intersection by nestedness. Its contribution at index $i$ is bounded by $`\min(p_i,\eta)\le\sqrt{p_i\eta}`$. The first-match method comes from [Lovett, Wu and Zhang](https://arxiv.org/pdf/1909.10658v2#page=8) via [GADGET](../tickets/lift-localize/checks.md). The restriction here preserves the block counts.

## Different requests at a branch

Consider an arbitrary set $B$ of distinct pairs (position, desired symbol) in one block. For a permutation of the $2q$ **tagged** entries let $Z$ count realized pairs, ignoring tags. Write $`P(z)=\mathbb E z^Z`$. For each requested pair swap one prescribed copy of its symbol into the requested position. Each permutation with this tagged copy there has exactly $2q$ preimages, including the identity swap. The swap increases the hit count by at most two. Thus for $`0\lt z\le1`$, summing the two disjoint tagged possibilities, the expectation of $`z^Z`$ on a hit of this particular pair, with its indicator included, is at least $`z^2P(z)/q`$. Sum over pairs and integrate the logarithmic derivative from zero to one, or take a limit if $P(0)=0$. This gives

```math
zP'(z)\ge |B|z^2P(z)/q,\qquad
\Pr[Z=0]\le e^{-|B|/(2q)}\le (1-1/(4q))^{|B|}. \qquad (3)
```

A demand is a conjunction of specified address-symbol pairs with at most one pair per letter. For a union of such demands, first sample all pairs as independent indicators of probability $`1/(4q)`$. Replace one block at a time by its actual permutation law. Given all other indicators, success is constant or the disjunction of some single pairs in this block. By (3) success cannot decrease. This comparison permits conflicting requests in distinct demands. A single demand requiring two distinct pairs in one block would invalidate the argument.


I use [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7) with its absolute constant enlarged to $`K\ge1`$ in base two. A list is $R$-spread when the proportion containing any $j$ specified distinct elements is at most $`R^{-j}`$. If its demands have size below $k$, independent inclusion at $`1/(4q)`$ hits some demand in full except with probability at most $`\epsilon`$ provided

```math
R\ge4Kq\log_2((k+1)/\epsilon).
```

For repeated demands use $`\lceil R\rceil`$ copies per entry and tag each copy with its own fresh element. The resulting family is spread. Indeed if $j$ ordinary elements co-occur, the reciprocal of the original list length is at most $`R^{-j}`$, and specifying a tag costs at least another factor $R$. Drop the tags after applying the lemma. The same bound holds for actual demands by (3).

## A prescribed word at a sink

On the free letters let $A$ be a row set of ambient density $`\alpha\gt0`$, uniform on its members and $R$-spread in the pairs (letter, address). Fix the desired symbol at each letter. I claim the mass of tables missing this word on $A$ is at most

```math
2^{1-k}/\alpha+\epsilon \qquad (4)
```

when $`H\ge4`$ and $R/2$ meets the preceding spread threshold. With no free letters the claim is immediate.

Choose one uniform position $W$ in every small block independently. Draw a uniform ambient row $X$ independently. Form $Q$ by replacing the chosen position in the block containing $`X_i`$ by $`X_i`$ for each letter $i$. Given $Q$, the row is uniform on the product of the $H$ chosen positions per letter. Indeed each planted block index is uniform even given $Q$, since the distribution of $Q$ is the same for each vector of these indices.

In that product call a row in $A$ bad if every member of $A$ in the product agrees with it on at least $k$ letters. The bad rows are pairwise $k$-agreeing and therefore have relative mass at most $`(H-1)^{-k}\le2^{-k}`$ by the [intersection estimate](balanced.md#hitting-one-prescribed-word). Briefly, compress each letter toward its first choice. The sets of first-choice positions then intersect in at least $k$ places. Left shifts preserve intersection and force a prefix with excess of members over nonmembers at least $k$, since otherwise moving members into earlier holes would violate intersection. Under inclusion probability $1/H$, the martingale $H-1$ raised to that excess gives the bound.

Average over $Q$ and condition on $`X\in A`$. The bad probability is at most $`2^{-k}/\alpha`$ and $W$ still has its original law. Thus outside $W$ of probability at most $`2^{1-k}/\alpha`$, at least half the rows in $A$ have a witness in $A$ supported on their $Q$ with fewer than $k$ coincidences. For each such row pick one witness. Its cells outside $W$ are a subset of the planted row and number fewer than $k$. Their list is $R/2$-spread by retaining at least half the rows.

In every block choose a second position uniformly among those different from the first, independently between blocks. This hits a remainder with probability at least $`1-\epsilon`$. To see this, replace the independent inclusion law one block at a time. The only nonconstant case is a disjunction over $j$ alternative positions, with miss probability $`1-j/(2q-1)\le(1-1/(4q))^j`$. Unconditionally the completed pairs have exactly the law of the positions of the prescribed symbols under $`\mu`$. A hit completes a witness. This proves (4) separately for each word, with no union over words.

## Simulating the shared graph

Put $`s=t\lambda+d+b`$ and set

```math
\begin{aligned}
r&=512Kqs,&\delta&=2^{-d-2},&\delta_B&=2^{-b-d-2},\\[0pt]
a&=2(d+b+2+(3+2\lambda)t),&\eta&=2^{-a},&\epsilon&=\eta/4,\qquad k=a+d+8 .
\end{aligned}
```

Then $`a\le12s`$, $`k\le17s`$ and $`\log_2((k+1)/\epsilon)\le a+2+k\le30s`$, so $r/4$ meets the spread threshold. By (1), $`m'\ge4r2^{d/t}`$ and $`H\ge4`$. We have $`(r/m')^t\le\delta`$, $`(8q^2)^t\sqrt\eta\le\delta_B`$ and $`2^{1-k}/\alpha\le\eta/4`$ for $`\alpha\ge\delta/2`$.

Suppose $`D\le2^d`$. Start with both legal sides live. Process all nonroot nodes once, children first. Always measure rows by ambient uniform mass and columns by $`\mu`$.

1. Start a node's residue at all currently live rows. While its mass exceeds $`\delta`$, choose a largest letter set $I$ with an address pattern of conditional mass at least $`r^{-|I|}`$ in the residue. The empty set qualifies. The fiber has mass above $`\delta r^{-|I|}`$ and at most $`(m')^{-|I|}`$, hence $`|I|\lt t`$. Maximality implies $r$-spread on the other letters. Sort by increasing row score. Assign the upper half, removing it from the residue. Use the lower half as support, rounding both halves up. It has spread $r/2$ on free letters and projected density above $`(\delta/2)(m'/r)^{|I|}\ge\delta/2`$. Delete globally only the final row residue.
2. For each assigned row and each symbol pattern on its $I$, intersect the live columns above its score with the pattern cylinder at its addresses on $I$. Delete globally the union of cells of mass at most $`\eta`$. The domains before intersection are nested even across different fibers. By (2) this costs at most $`\delta_B`$. For each larger cell store the cell **before deletion** crossed with its support, a rectangle in the triangle by score ordering. Its memory is the pattern on $I$.
3. Every pair in the triangle live just after the node selects a stored state, with $I$ determined by its row alone. Its support need not contain that row. Each stored rectangle uses only inputs live immediately before this node, hence live just after each of its children. This time ordering avoids a second charge on later entry to a shared node.

Total losses are at most $1/4$ of ambient rows and $`2^{-b}/4`$ of ambient columns. Take the final live product at the root with empty memory. Its row spread is at least $r/2$ and its column mass exceeds $`\eta`$.

At a sink project to free letters. Column mass cannot decrease under projection. By (4) every individual prescribed word has miss mass at most $`\eta/2`$. Thus every completion is realized, and the answer is valid throughout the memory subcube.

At an internal state with memory on $J$, one child contains a subrectangle retaining at least half of each side. If half the rows see at least half the columns in the first child, take the smallest of those nested neighborhoods. Otherwise retain the remaining rows and their common complementary columns, covered by the second child. The retained rows have spread $r/4$ off $J$ and the columns have mass above $`\eta/2`$.

For each retained row consider its assigned child set $I$ and request $`I\setminus J`$. If each row lacks some pattern there among the retained columns, choose one such missing pattern per row. As a list of demands this has spread $r/4$ since the specified address-symbol pairs require the corresponding addresses on the row, with at most one per free letter. The list has lengths below $t$. By (3) and the spread bound its avoidance has mass at most $`\epsilon`$, impossible. Some row therefore realizes all its requested patterns.

Forget down to $`I\cap J`$ and query $`I\setminus J`$ one letter at a time with $q$ branches. Each branch has a stored child state, with old and new symbols agreeing on the intersection. Its entire memory subcube is available by induction. Forgetting is a unary cover by enlargement. Between transitions height strictly decreases. This constructs a finite subcube DAG of width below $t$, contradicting $`t\le w`$ even at equality.

**Checks.** [hour-four.py](hour-four.py) tests first matches, block avoidance with conflicting symbols, the planted conditional law and parameter arithmetic on finite instances. These checks leave the uniform proofs and the external spread input for review. The cost in (1) is for the stated communication model only.
