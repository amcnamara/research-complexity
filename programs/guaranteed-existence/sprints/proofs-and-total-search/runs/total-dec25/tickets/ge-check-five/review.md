# Ordering coefficient size with arbitrary edge refinements

**Confirmed for both domains.** Fix $`0\lt\epsilon\lt1`$. For all sufficiently large $n$, every identity in the question satisfies

```math
\sum_W \lvert c_W\rvert \ \ge\ n^{(1-\epsilon)\log_2\log_2 n}.
```

This holds for star and directed triangle columns on all tournaments, and for triangle columns alone with equality required only on tournaments without a winner. The identity is pointwise equality to one. The coefficients can be arbitrary reals. There is no degree, support size or bit length restriction beyond a finite sum. Each column fixes the indicated star or directed cycle and any further edge literals of either polarity. There is one independent bit per unordered pair and no auxiliary variables.

The reviewed parent is `ge-order-growth` at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145`. The default pin contains [the bound](https://github.com/amcnamara/research-complexity/blob/121e1d8c9e3aa4d51ec03bffa0349758e22ef145/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-growth/growth.md), [the rank argument](https://github.com/amcnamara/research-complexity/blob/121e1d8c9e3aa4d51ec03bffa0349758e22ef145/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-growth/ranks.md) and [the rank code](https://github.com/amcnamara/research-complexity/blob/121e1d8c9e3aa4d51ec03bffa0349758e22ef145/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-growth/ranks.py). All three hashes matched. This review covers the two assigned statements at that revision. It does not assess later additions to the directory.

**Exposure and test.** Before freezing I had checked the historical ordering dual, a signed recursion, a unary degree boundary and a communication separation in this run. I knew the earlier sprint materials, related literature, shared ticket history and the earlier communication argument for ordering. I had not seen this proof. I froze tests for short identities from dominant components, losses when extending past the winner-free domain, unrestricted fixed comparisons and the leading constant in the exponent.

## First attempts to defeat the bound

A winner beats every other vertex. Let $`S_i`$ be its indicator at $i$. A triangle above a transitive remainder suggests counting a directed triangle that beats the entire remainder. Its indicator is a legal refinement, and two distinct such triangles cannot coexist. But on four vertices orient a cycle $`0\to1\to2\to3\to0`$, with diagonals $`0\to2`$ and $`1\to3`$. Every vertex has an incoming edge and no triangle beats the fourth vertex. The count misses 24 of the winner-free tournaments on four labels.

If $F$ is a triangle identity of mass $B$ on the restricted domain, use its same formula everywhere. Since the stars are disjoint, we obtain a full identity.

```math
1=F+\sum_i S_i(1-F).
```

For each term of $F$ the three vertices of its specified cycle cannot be winners. Each other star either kills the term or gives a legal refinement. The resulting mass is at most $`n+(n-2)B`$ even before merging equal columns. Conversely, restricting a full identity drops all star terms. I will keep enough precision to pay the extension cost. This argument avoids any assumption on how $F$ behaves at an assignment with a winner.

## An independent derivation

I use the parent's idea of consistent signed weights on orders observed through sets of vertices. I construct the weights by correcting one coordinate at a time, change the first interpolation grid, extend in the ordinary monomial basis, and analyze the entire fixed graph with one sampling estimate. This gives an independent check of the losses at each step.

### 1. Construct the rank weights

Take $`m=2^d`$, $`J=\{0,\ldots,m-1\}`$, $`b_t=2^{d-t}`$ and $`w_0(\varnothing)=1`$. At step $`1\le t\le d`$ write $`b=b_t`$. We need an array $`w_t`$ on increasing rank tuples, zero unless every rank is at least $b$. For a retained increasing tuple $u$ of length $t-1$, let $I$ be any of its gaps, including both exterior gaps in $J$. Inserting $y$ in that gap, require for every polynomial $p$ of degree below $b$

```math
\sum_{y\in I} p(y) w_t(u\cup\{y\})
 = w_{t-1}(u)\sum_{y\in I} p(y). \qquad (1)
```

Regard arrays as zero off strictly increasing tuples. For each coordinate the target line is $`w_{t-1}(u)1[y\in I]`$ on all of $J$, including the omitted low ranks. Its moments are prescribed. We first verify compatibility of any two such prescriptions.

Fix the other $t-2$ ranks $R$. Distinct gaps give independent ranges. Applying (1) at level $t-1$ in either order gives $`w_{t-2}(R)`$ times the two unweighted sums multiplied together. For two positions in one gap $I$, let $`x\lt y`$ and take tests $p,q$ of degree at most $b-1$. Contracting the earlier target against the later test gives

```math
\sum_{y\in I} w_{t-1}(R\cup\{y\})q(y)
 \sum_{\substack{x\in I\\x\lt y}}p(x).
```

The inner sum on the gap is a polynomial of degree at most $b$ in $y$, by summing the binomial polynomial basis. The other order uses the strict suffix sum of $q$, with the same degree bound. The products have degree at most $`2b-1=b_{t-1}-1`$. Applying (1) in both orders gives $`w_{t-2}(R)\sum_{x,y\in I,\ x\lt y}p(x)q(y)`$. Empty gaps give zero. Nonincreasing retained data give zero on both sides. At level one there is no pair to test.

Start the new array at zero. Process coordinates from first to last. For each line subtract its current entries from the target line, obtaining a residual $r$ on $J$. Apply the following operation to all lines of the current coordinate. On a set $D$ of $b$ consecutive nodes add the correction

```math
\Delta(x)=\sum_{y\in J}r(y)\ell_x(y),
\qquad
\ell_x(Y)=\prod_{z\in D\setminus\{x\}}\frac{Y-z}{x-z}
\quad (x\in D).
```

Use zero outside $D$. Polynomial interpolation gives $`\sum_x\Delta(x)p(x)=\sum_y r(y)p(y)`$ for all required tests.

* At the **first** coordinate take $`D=\{b,\ldots,2b-1\}`$. A nonzero line has next rank at least $2b$ by the previous support condition, with $m$ serving for a missing next rank. Every node is allowed.
* At each **later** coordinate take the last $b$ ranks before the next rank $h$, again using $m$ at the end. A nonzero residual occurs only in the legal gap above a retained rank at least $b$. A point in the grid contributes only at itself. A point below the grid moves only to larger ranks still below $h$. Thus there is no leakage to forbidden ranks even in gaps shorter than $b$. Lines with an excluded retained rank have zero target and zero current array.

Why do the earlier moments survive? For fixed insertion node $x$, the later grid depends only on the next rank. It is constant when an earlier rank $z$ varies. Contract the correction in $z$ against an earlier test. The target part gives a double contraction with $`\ell_x`$ as the new test. The current array part gives the opposite order by the earlier moments already fitted. They coincide by compatibility. Zero extension permits the sums over all ranks, including when the two positions are adjacent. This proves (1) by induction.

For a previous maximum $K$ and current maximum $T$, each correction has magnitude at most $`m^b(K+T)`$. There are at most $m$ summands and the cardinal polynomials have magnitude at most $`m^{b-1}`$ on $J$. The new maximum plus $K$ is at most $`(1+m^b)(K+T)`$. Starting with $T=0$ and iterating over the coordinates and levels gives a uniform bound

```math
\prod_{t=1}^{d}(1+m^{b_t})^t
 \le (2m)^{\sum_{t=1}^{d}t b_t}
 \le (2m)^{2m}=M .
```

Rational weights suffice. The argument also checks the original terminal grid for the first coordinate. When $h$ is at least $2b$, those last $b$ nodes are legal, and when $h$ is smaller the first target is zero. In the parent's recursive formulation a truncated grid on a short interval contains every allowed node. The cardinal evaluations there reproduce the residual directly.

### 2. Check joint observations under different covers

Choose $`s\le d`$ with $`b_s\ge2s+1`$ and $`s\lt m-1`$. For a set $A$ of at most $s$ labels assign a permutation $\pi$ weight $`\lambda_A(\pi)=w_{\lvert A\rvert}(\pi(A))/m!`$, sorting the ranks in $`\pi(A)`$. The permutation assigns a rank in $J$ to each label. Read lower rank as beating higher rank. The total variation is at most $M$ and no member of $A$ has rank zero on a permutation of nonzero weight.

Let $E(A)$ be all pairs touching $A$. For two covers $A,B$ put $`C=A\cap B`$ and $`H=A\cup B`$. Test a stronger observation than the pair values in $`E(A)\cap E(B)`$. Fix the order of **all** of $H$, the exact ranks of $C$, and the gap of the ranks of $C$ containing each label outside $H$. This determines every shared comparison, including those across the two differences.

For any compatible placement of $H$, the number of remaining permutations is the product of the factorials of the prescribed outside counts in the gaps of $C$. This factor is independent of the other ranks in $H$. It remains to sum weights on increasing placements of $H$.

Delete one mark $v$ at a time from $A$ down to $C$, keeping $H$ and the observation unchanged. Fix the ranks of the marks still retained after this deletion. In the gap $`[a,h)`$ of those ranks containing $v$, suppose there are $u$ other labels of $H$ before $v$ and $q$ after it. The number of placements for rank $x$ of $v$ is a constant from the other gaps times

```math
\binom{x-a}{u}\binom{h-1-x}{q}.
```

This polynomial has degree at most $`\lvert H\rvert-1\le 2s-1`$. By (1) we may drop the mark while still summing over its position. Applying this at every deletion and repeating from $B$ gives the same value under both laws. Taking one cover empty also proves unit mass.

**Boundary test.** At $m=4$ and $s=2$ the required degree hypothesis fails. Two disjoint pairs $A,B$ each cover the comparisons between them. The event that all of $A$ beats all of $B$ has weight zero under $`\lambda_A`$ and one under $`\lambda_B`$. Indeed $`w_2(0,1)=0`$ and $`w_2(2,3)=6`$, with six equally frequent rank pairs before weighting. Agreement on just the common rows would miss this event.

### 3. Extend without a positivity assumption

Fix one Boolean coordinate per pair in the block of $m$ labels. The squarefree products of these coordinates are a basis for functions on the Boolean cube, by inclusion-exclusion. Define a linear functional $L$ on each product indexed by a graph $G$. If its edges admit a vertex cover $A$ with at most $s$ labels, take the expectation under $`\lambda_A`$. Otherwise set its value to zero. Section 2 gives well-definedness and $L(1)=1$.

For any conjunction on pairs covered by $A$, expanding the negative literals gives exactly its evaluation under $`\lambda_A`$, since each monomial has the same available cover. In particular any specified directed triangle evaluates to zero when the entire test has such a cover. A complete outgoing star there also evaluates to zero. A cover omitting its center would need $m-1$ vertices, so the center is marked and cannot be first.

For **any** consistent conjunction, even without a small cover, expansion after removing repetitions gives coefficients of magnitude one on distinct products. Only graphs covered by at most $s$ labels can contribute. There are at most $`2^m`$ choices of cover and each meets at most $sm$ edges. Hence the absolute value on every conjunction is at most

```math
K=2^{m(s+1)} M .
```

This counts products inside the functional. It puts no restriction on the signs or sizes of the coefficients of the proposed identity.

### 4. Price a whole refinement at once

Suppose $`n\ge8m`$. Choose a uniform set $U$ of $m$ labels. Identify it with the block by any fixed bijection for that set. Make $U$ beat the rest, which are ordered by a uniform random permutation. Apply $L$ to the internal bits. For a fixed column $W$ let $f(U)$ be the average of this signed value over the remaining order. Write $`Y(W)=\mathbb E_U f(U)`$. All these maps are linear and $Y(1)=1$.

Take any maximal matching of the graph of **all** comparisons fixed by $W$, including its star or triangle. Let $q$ be the number of matched pairs, $P$ their endpoint set, and $`h=\lvert P\cap U\rvert`$. The endpoints cover the graph by maximality.

* If $`h\le s`$, each surviving internal test has a cover of size at most $s$. A directed triangle can occur only inside the block. A winner must be in it and its full internal star is required. Thus either the test is impossible or Section 3 makes its signed value zero.
* At most $h$ matched pairs meet $U$. Conditional on the block, prescribed orientations on the remaining disjoint pairs have probability $`2^{-j}`$ when $j$ such pairs remain. Swapping the two labels of any one pair reverses only that pair among the chosen comparisons. Further requirements can only reduce this probability. Bound the absolute internal value by $K$ after fixing the entire outside order. It follows that $`2^q\lvert f(U)\rvert\le K2^h`$, also when $`h\gt q`$.

Set $`\rho=m/n`$ and $`\beta=1/(8\rho)\ge1`$. For any $`D\subseteq P`$, the probability that all its labels are selected is at most $`\rho^{\lvert D\rvert}`$. It is zero for more than $m$ labels and otherwise the successive fractions are $`(m-i)/(n-i)\le\rho`$. For $`x\ge0`$, expanding over subsets gives

```math
\mathbb E[(1+x)^h]
 = \sum_{D\subseteq P} x^{\lvert D\rvert}\Pr[D\subseteq U]
 \le (1+x\rho)^{2q}.
```

Whenever $`f(U)\ne0`$, $`h\ge s+1`$. The two bounds therefore give simultaneously for every column

```math
\begin{aligned}
\beta^{s+1}2^q\lvert Y(W)\rvert
 &\le K\mathbb E[(2\beta)^h]
 \le K(1+2\beta\rho)^{2q},\\[0pt]
\lvert Y(W)\rvert
 &\le K(8m/n)^{s+1}(25/32)^q
 \le K(8m/n)^{s+1}.
\end{aligned}
```

The argument conditions on the block before counting tail pairs. It needs no independent membership assumption. A different matching may be used for each $W$ since $Y$ itself is fixed.

### 5. Check the leading constant

Evaluating any full identity by $Y$ and using the triangle inequality gives mass at least $`A=(n/(8m))^{s+1}/K`$. Set $`N=\log_2 n`$ and $`u=\log_2 N`$. Choose

```math
d=\left\lfloor\log_2(N/u^2)\right\rfloor,\qquad
m=2^d,\qquad s=d-\lceil\log_2(2d+1)\rceil .
```

For all large $n$, $`b_s\ge2d+1`$, $`s\ge4`$, $`s\lt m-1`$ and $`8m\le n`$. We have $`s\ge u-3\log_2 u-O(1)`$ and $`m\le N/u^2`$. Therefore

```math
\log_2 A=(s+1)N-O(N/u+u^2)=(s+1)N-o(N).
```

Eventually $`A\ge 2n`$. The extension test gives $`B\ge (A-n)/(n-2)\ge A/(2n)`$, so even its logarithm is at least $`sN-o(N)`$. Dividing by $Nu$ gives a lower limit at least one on both domains. This yields the stated quantifiers on the entire sequence of sizes.

## Audit of the pinned steps

The parent's character extension gives a sharper bound of $M$ on all block conjunctions. Each fixed literal has character coefficients of absolute sum one, and every product supported on covered edges has the assigned moment. A star has zero signed mass, which by itself says nothing about each refinement. Deleting all winner tournaments preserves the total because distinct stars are disjoint. Each intersection with a star adds at most one cover vertex. This leaves cancellation for cycle tests of cover size at most $s-1$ and the universal bound $`(m+1)M`$ by subtraction.

The row loss is real for the extension argument. On five labels take the product of edge signs on the union of a triangle and a star centered outside it, using counting measure. Any test covered by two vertices leaves a sign free and sums to zero. On a specified orientation of the triangle the sum changes from zero to magnitude eight after winner tournaments are deleted. Only the selected star center can contribute to the change. This is a zero-mass perturbation testing the inference about deletion.

I also checked the parent's separate conditioning on the three cycle labels. They all land in the block with probability $`\binom m3/\binom n3`$. For a maximal matching of $q$ edges among the other labels, at least $`r=s-3`$ endpoints must enter to avoid the preceding cancellation. The union bound gives $`\binom{2q}{r}((m-3)/(n-3))^r`$. For every selected block the outside constraints have probability at most $`2^{m-q}`$ by disjoint pairs. Multiplying is valid since the latter is a uniform conditional bound. For $`q=0`$ the contribution vanishes. Maximizing $`q^r 2^{-q}`$ gives at most $`(2r)^r`$. Thus the exponents contributed by placement are $3$ and $s-3$, totaling $s$ as claimed in the pin.

## Verification and limits

**Finite replay.** [The independent check](verify.py) uses Newton differences and the first-coordinate grid above. It verifies each gap using binomial moments, including retained tuples of weight zero. At depth five the new arrays pass 225,960 equations and have 56,207 nonzero entries in the last array, compared with 41,842 in the pinned generator. At level one the polynomial $`\prod_{j=m/2}^{m-1}(X-j)`$ vanishes at all permitted nodes and has a constant strict sign below them. Thus adding even that next degree would make the required first moments impossible.

The code checks the joint observation directly for both generators by counting all placements of the union with the common ranks fixed, bypassing the deletion argument. These are exact integer sums.

| Block size | Maximum cover size | Membership patterns | Rank tests per generator |
| --- | --- | --- | --- |
| 32 | 2 | 31 | 867 |
| 64 | 3 | 160 | 84,581 |

It checks all partial orientations through five labels, including 31,259 permitted columns at five labels. It also counts blocks by the numbers of matching edges with two, one and zero endpoints selected. The bound in Section 4 passes for every matching size at $`(n,m,s+1)=(96,8,3),(384,32,3),(768,64,4)`$. These last tests isolate the sampling inequality. They do not require the rank hypotheses.

**Formal coverage.** [Sweep.lean](Sweep.lean) proves `RankSweep.support`, `fit`, `preserve` and `sameGap`. These cover a terminal grid even on a short line, interpolation of the missing moments, preservation given compatibility and the same-gap compatibility calculation. It uses Mathlib's sum of powers formula to check the degree increase. [Tail.lean](Tail.lean) proves `FixedComparisons.blockJoint`, `moment`, `matchingBound` and `uniform`. The last theorem assumes the local vanishing and the conditional bound from Section 4 and proves the signed estimate for uniform blocks. Each printed axiom list contains only `propext`, `Classical.choice` and `Quot.sound`. The full rank induction, the distinct-gap case, coefficient estimates, observation argument, graph reductions and asymptotics remain hand proofs.

Run in the checkout with Python 3.12 or later, Lean 4.19.0 and the sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The replay checks the pinned generator's SHA-256 before loading it.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-five
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d/review.md"
(
  work="$PWD/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/Sweep.lean"
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/Tail.lean"
)
```

## External comparison and decision

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, use one bit per unordered pair, twin literals and the two cycle orientations. Expand each axiom multiplier in any allowed decomposition. Boolean and twin equations vanish on evaluation, repetitions collapse and inconsistent terms are zero. Combining equal columns cannot increase mass. The bound thus survives minimization over decompositions and over proofs, including integer proofs. It answers the superpolynomial lower-bound part of [§4 question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) for this encoding.

Theorem 32 gives the published $`2^n-n`$ construction. The [authors' 2022 preprint, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports the six-label real value 52. The [earlier checked construction](https://github.com/amcnamara/research-complexity/blob/bd69bae5f5b897701484e3b7e60b639450b4a55f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/proof.md) gives $`2^{(\log_2 n)^2/2+O(\log n)}`$. Its triangle part also works on the restricted domain. There is still a gap between these growth rates. [Fleming, Gal, Imrek and Marciot, v2, Theorem 4.1](https://arxiv.org/pdf/2602.16810v2#page=6) measures degree in a second-level Sherali–Adams system. Its uniform total orders put weight $1/n$ on each winner event and alone cannot give this coefficient bound.

Local searches included the program records, mixed semantic and lexical search, the citation ledger and the published and preprint identifiers. Local S2AG CS coverage is dated 2026-11-10, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Some local vectors were stale and the published DOI lacked a linked S2AG record. I checked the primary texts and searched externally for subsequent ordering and coefficient bounds. Priority remains unresolved.

**Decision for the order obligation.** Accept the two mass lower bounds on the pinned statement. They give no lower bound of this magnitude on the number of distinct terms or the length of binary coefficients. A separation between unary and binary systems would still need an appropriate small binary upper bound. No claim about ordinary complexity classes follows.
