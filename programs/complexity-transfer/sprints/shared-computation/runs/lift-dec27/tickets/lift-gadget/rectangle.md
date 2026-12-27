# A rectangle bound from stopping the row partition early

**Decision on the SYNTH lead.** The lower direction in [Lovett, Meka, Mertz, Pitassi and Zhang, full version, October 14, 2021, Theorem 7.3(2) and footnote 21](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=27) applies to clause search on each face. For linear Boolean width at $`m=\lceil(\log_2 n)^3\rceil`$ addresses, the quantitative argument below gives

```math
\log_2 D=\Omega\left(\frac{(\log n)^3}{\log\log n}\right)
```

for **every** total relation in the [full product model](width.md), counting distinct rectangle nodes. This is stronger than optimizing the bound in [de Rezende and Vinyals, full version, Theorem 2.1, equation (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6), where the width parameter is already tunable as noted by SYNTH. It does not cover triangles. The proof follows the row partition and upward error removal of LMMPZ Sections 6–7. We give the count explicitly because [Claim 6.4, footnote 18](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=24) measures a heavy pattern in the residual rows, whose size can decrease. We do not rely on a common lower bound on the original mass of each part, or on the upper direction of Theorem 7.3(2).

## Parameters

Use binary logs except for $`\ln`$. Let $h$ bound the following exclusion cost. On any face where a given output is possible but not always valid, some subface fixes at most $h$ more letters and rules out that output everywhere. Always $h=n$ suffices. For a clause still possible to falsify, setting any free literal true rules out its label, so $h=1$ suffices, including after arbitrary restrictions.

Let $K$ be a sufficiently large constant for the spread-set estimate in [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), **EXTERNAL-PUBLISHED**. In the form used here, if a uniformly sampled member of a family of distinct sets of size at most $`s\ge2`$ contains each fixed subset $P$ with probability at most $`r^{-|P|}`$, and $`r\ge2K\log(s/\epsilon)`$, a fair independent subset of the ground set contains some member except with probability at most $`\epsilon`$, for $`0\lt\epsilon\le1/2`$.

For an integer $`k\ge1`$ and a real $r$, suppose

```math
s=1+\max(2k,h),\qquad 2\le r\le m/4,\qquad
r\ge 2K\log(s m^{5k}).
```

Then the minimum subcube width $w$ of the relation and the size $D$ of any binary rectangle DAG for its lift satisfy

```math
w\gt 3(k-1)\quad\Longrightarrow\quad D\ge(m/r)^{k/2}. \qquad (2)
```

## Realizing a request that depends on the row

Let $X$ be a nonempty row set fixed on letters $J$. On the free letters $U$ suppose any specified address pattern on $`I\subseteq U`$ occurs with probability at most $`r^{-|I|}`$ on a uniform row. Let the Bob set $Y$ have density at least $`m^{-4k}`$ in the entire table space. Assign each row $x$ any request $`I_x\subseteq U`$ of at most $s-1$ letters. Then for some $x$ **every** bit pattern on $`I_x`$ occurs on that row as Bob ranges over $Y$.

Indeed, otherwise choose one absent pattern per row. Each pattern is a requirement on the table cells $`S_x=\{(i,x_i):i\in I_x\}`$. The number of tables avoiding all requirements can only increase if every required bit is changed to one. To see this, orient one cell at a time. Fix the other cells. If a requirement avoiding this cell is met, neither choice avoids all requirements. Otherwise the requirements still possible at this cell forbid zero, one or two of its values. Orienting them alike never increases the number forbidden.

For each $x$ take $`\lceil r\rceil`$ copies of $`S_x`$, appending one new, globally unique tag per copy. This keeps repeated projections with their correct row weights. These sets have size at most $s$ and are $r$-spread. Without a tag, containment prescribes addresses on distinct free letters or is impossible. With a tag, at most one set qualifies, and the probability is at most

```math
\frac{1}{|X|\lceil r\rceil}\le r^{-(|U|+1)},
```

since fixing all free addresses identifies one row. Subsets larger than $`|U|+1`$ are impossible. Apply the stated lemma with $`\epsilon=m^{-5k}`$. If the table misses every all-one requirement then the random set of its one-cells, even after adjoining random tags, contains no tagged set. Thus the original avoidance probability is at most $`m^{-5k}\lt m^{-4k}`$, contradicting the density of $Y$. This is the varying-request argument of LMMPZ Lemma 7.4 with an explicit conversion to distinct sets.

## One error allowance per physical node

Assume $`D\lt(m/r)^{k/2}`$ and put $`\tau=(r/m)^k`$. Process all nonroot nodes once, children before parents. At each step remove from the node's original rectangle all rows and columns marked as errors at earlier steps. All densities below are relative to the full respective spaces.

**Rows.** While the residual row set has density greater than $`\tau`$, choose a largest coordinate set $I$ having a pattern of relative frequency at least $`r^{-|I|}`$ in that residual set. The empty set is eligible. Extract the entire pattern class as a block. Maximality gives the free-letter spread property in that block, since an additional heavier pattern would give a larger eligible set. Its absolute density is greater than $`\tau r^{-|I|}`$ and at most $`m^{-|I|}`$, hence $`|I|\lt k`$. Mark the final residue as row error.

Each step removes at least the fraction $`r^{-(k-1)}`$ of the current residue. If there are $`p\ge1`$ steps, the density just before the last exceeds $`\tau`$ and is at most $`\exp(-(p-1)r^{-(k-1)})`$. Therefore

```math
p\le 1+r^{k-1}\ln(1/\tau)
\le r^{k-1}(1+k\ln(m/r)).
```

**Columns.** For each row block, partition the previously cleaned Bob set by the decoded pattern on $I$. This partition is independent of the row inside that block. Keep the cells of density at least $`m^{-4k}`$ and mark the union of smaller cells from all blocks as column error. The number of cells considered is at most

```math
2^{k-1} r^{k-1}(1+k\ln(m/r))
\le 2^{k-1} r^{k-1}(m/r)^k\le m^{2k}.
```

So column error costs at most $`m^{-2k}\le\tau`$. Each retained block times one of its kept cells is a stored rectangle with fewer than $k$ fixed letters. **Keep those rectangles as formed.** They avoid errors from earlier steps, even if they intersect errors marked later or in another block at the same step.

At the full root, remove all marked rows and columns. The loss on either side is at most $`D\tau\lt(r/m)^{k/2}\le1/2`$. The surviving root has no fixed letters and satisfies both conditions of the request argument, since a nonempty address pattern on $I$ has probability at most $`2m^{-|I|}\le r^{-|I|}`$.

## Simulation and arbitrary merges

Start with the cleaned root. At a stored rectangle keep its fixed decoded letters $J$ and their values. For any current row $x$, in each child whose original rectangle contains that row, look up its unique extracted row block. Such a block exists because all child errors and all earlier errors were removed before storing the parent. A child not containing $x$ is skipped. Request the union of the child blocks' fixed sets outside $J$, at most $2(k-1)$ letters.

Choose the row supplied by the request argument. Branch on its requested letters. For every branch pick a current column realizing those bits. The resulting pair is covered by at least one original child, and that child's corresponding column cell was kept, since the pair avoids its errors. Its stored rectangle fixes exactly the child's recorded letters, all now known. Forget the others and continue there. The new subcube may enlarge the just-queried face. The branch lies inside that subcube, which suffices for a covering DAG. A zero-query transition can be bypassed, or its cover realized with duplicate child copies. The maximum width is at most $`3(k-1)`$.

At a sink, its answer is possible on the current face because the stored rectangle is nonempty. If not valid throughout, request the at most $h$ further letters of an excluding subface on every row. The request argument realizes a pair contradicting sink validity. Hence all leaves are valid. At any branch that forgets letters, the target covers the entire queried subcube. Thus grafting its continuation needs no history predicate. The finite simulation proves (2) by contraposition. Only the subcube construction may unfold histories. The error sum was charged once per original node, irrespective of overlap, fan-in or depth.

## Consequences and comparison

* For $`L=\log n`$, $`m=\lceil L^3\rceil`$ and linear width, take $`r=m/4`$ and $`k=\lfloor c m/\log m\rfloor`$ for sufficiently small absolute $`c\gt0`$. Even with $h=n$ the condition holds since $`\log s=O(L)`$ and $`5k\log m\le5cm`$. This proves the opening bound. Inputs remain $`n\lceil\log m\rceil`$ and $nm$ bits.
* At $`w=\Theta(L)`$ take $`k=\lceil w/3\rceil`$ and $`r=\Theta(L\log L)`$ with the constant large enough. This gives $`\log D=\Omega(L\log L)`$, like the [Theorem 11 calculation](width.md).
* For nice relations in the sense of Theorem 7.3 with $`\log(2+h)=O(w\log(2+w))`$ and $`m\ge w^{1+\eta}`$ for fixed $`\eta\gt0`$, take $`k=\lceil w/3\rceil`$ and $`r=Cw\log m`$. For sufficiently large $m$, a suitable fixed $C$ meets the hypotheses and $`\log(m/r)=\Omega_\eta(\log m)`$. This recovers the lower direction. On a clause face of exact width $t$ one could also use the printed lower side with $`t=\lfloor m^{1/(1+\eta)}\rfloor\le w`$. No depth premise from Theorem 7.2(2) is substituted. At fixed $m$ the conditions on $r$ still preclude a growing $k$.
* The **upper** direction of the printed $`\Theta`$ in Theorem 7.3(2) needs a qualification. Consider $p$ bits with clauses $`x_1`$, $`\neg x_i\lor x_{i+1}`$ for $`i\lt p`$, and $`\neg x_p`$. Each has a private word of initial ones followed by zeros. Width two suffices by retaining only the current true bit, testing the next and forgetting the previous. To make the width grow, replace each clause by all its extensions by $j$ new shared bits in all sign patterns. For every setting exactly one extension per clause can fail. Querying the extra bits first gives width at most $j+2$. A private word for an interior clause forces a sink fixing all $j+2$ bits, giving equality. All $`(p+1)2^j`$ labels are necessary even after lifting, as Bob can supply constant tables. With $`p=2^{j^2}`$ and $`m=(j+2)^2`$, the problem remains nice but $`\log D\ge j^2`$ exceeds $`O((j+2)\log m)`$. This counterexample concerns the two-sided wording in the full version. It leaves the lower direction intact.

**Status.** Hand proof using the published spread lemma. The [full manuscript](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=19) supplies the model and proof method. The explicit residual count, parameter choices and upper-side check are deductions here. No independent review, formal verification of (2), or priority claim.
