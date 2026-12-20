# Pooled quadratic measurements can check one assignment cheaply

**VALUE · j20-value-quadratic · 20 December 2026 · starting `c16d0ac5c`.** On the separated assignment experiment with two bits per block, one supplied candidate can be verified at constant cost. For an unknown assignment the following bounds hold with worst-parameter error at most $`1/4`$. Write $`H=\log_2 J=\Theta(n\log n)`$ for $J$ assignments, and $B$ for the total number of binary quadratic replies.

```math
\begin{aligned}
\text{one arbitrarily large finite pool, unrestricted reuse}
&\qquad B=\Omega(H\sqrt{n/\log n}),\\[0pt]
\text{one pool of }O(H)\text{ words, unrestricted reuse}
&\qquad B=\Omega(H\sqrt n),\\[0pt]
\text{independent pools, at most }c n\text{ replies per pool}
&\qquad B=2^{\Theta(n)} .
\end{aligned}\qquad (1)
```

Here $c$ is a sufficiently small positive constant. The last upper bound needs only one reply per pool, with sufficiently many pools. In contrast $`2n`$ replies per pool allow the forwarding cost $`O(nH)`$ with $`O(H)`$ words overall. Whether this forwarding order is necessary for unrestricted quadratic reuse remains open.

## Task and evidence

In each word $`(X,Y)`$ of $`2n`$ bits let $U$ be uniform. For an assignment $i$ put

```math
Q_i=X^\top D_i Y,\quad f_i=(-1)^{Q_i},\qquad
p_i=1+(f_i-g_i)/2,
```

where $`D_i`$ is a permutation matrix. Binary polynomials and matrices use arithmetic modulo two. The known collection differs on at least $`n/2`$ positions between assignments. The density $`p_i`$ relative to $U$ is that of [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement), with the exact low-order correction $`\|g_i\|_\infty\le 2^{-\Omega(n)}`$. We use $`1/4\le p_i\le 2`$ and $`|\mathbb E_U f_i f_j|\le2^{-\Omega(n)}`$ for distinct indices. The count histogram is common. No count reading accompanies a word.

All words in all pools are independent conditional on the same unknown $i$. A referee without samples requests a polynomial of degree at most two in **all bits of one pool** per reply, including terms between words. Its choice may depend arbitrarily on previous answers and independent coins. Each answer is one bit and the pool can be revisited in any order. Independent random tapes and questions are free. All signaling, including stopping, costs reply bits. The bounds are for worst-case total length. The proofs also give the lower orders on expected length under the uniform prior by truncation. A fit within TV $`1/16`$ at this confidence identifies by separation. Reporting the index specifies the fitted law, admitting the representation and sampling bounds of `1779787cb`. We restrict the observations, with no runtime restriction.

The original prediction after [`c16d0ac5c`](j20-value-overlap-affine.md) was that the full affine lower bound would persist. The affine fiber estimate itself fails. For the event $`Q_i=0`$ the true probability at $i$ tends to $`3/4`$, compared to a base probability tending to $`1/2`$. The following argument uses a different invariant, ranks of polar forms after adding candidate scores on subsets of records. These ranks are unchanged by simultaneous invertible affine changes of the input coordinates. The proofs also use the product structure across records.

## Rank decay and reduction of the pool

For a quadratic polynomial $q$ let $`r(q)`$ be the rank of its polar form $`q(x+y)+q(x)+q(y)+q(0)`$. Under uniform input the absolute mean of $`(-1)^q`$ is at most $`2^{-r(q)/2}`$ by [Gowers and Wolf, Lemma 3.1](https://arxiv.org/pdf/1002.2208#page=12). Indeed squaring and averaging over the difference restricts the difference to the radical. This does not directly compare the true product input with the base input.

### Density floor

For any product on words whose densities are at least $`1/4`$ relative to uniform, including products mixing true and base records, there is an absolute $`a\gt0`$ such that

```math
|\mathbb E (-1)^q|\le3\exp(-a r(q)/n). \qquad (2)
```

Choose independent row and column masks on words, keeping each word with probability $`1/8`$ in each mask independently. Make the union uniform. Its inclusion probability $`15/64`$ is at most the floor, so the remaining density can be chosen by subtraction and normalization to realize the given product. Given the masks and the other words, the restricted polar matrix is the principal matrix on the union.

Take an invertible minor of order $`r=r(q)`$. In the row mask its retained rows number at least $`r/16`$ except with probability $`\exp(-\Omega(r/n))`$. Indeed the sum has weights at most $`2n`$ with total $r$, so Hoeffding gives this bound. The surviving rows of the minor are independent. Choose the same number of independent columns on them and apply the independent column mask. Except for another such error, at least $`r/256`$ columns survive. The principal matrix contains the resulting rectangular submatrix, and the uniform estimate proves (2).

### Reducing any path event to polynomially many true records

Take a fixed event $E$ defined by at most $B$ prescribed quadratic answers, with $`1\le B\le n^3`$. Below $`P_i`$ denotes the true pool law. There is a set of $`O(B^2)`$ words depending only on $E$ and the prescribed tests such that, with $`R_i`$ true on that set and uniform elsewhere,

```math
P_i(E)\le 2R_i(E)+3\cdot 2^{-8B}. \qquad (3)
```

In fact the factor two can be replaced by $`1+2^{-\Omega(n)}`$, with an adjusted absolute error constant.

Write the indicator as the average of the phases of all binary combinations of the answer equations with their prescribed constants moved to the left. Denote the coefficient space by $F$. If the number of equations is $b$, there are $`2^b`$ terms with multiplicities. Let $`F_0`$ be the subspace spanned by coefficients giving rank at most $`C nB`$, with $C$ large enough in (2). The omitted terms have combined absolute mean at most $`2^{-8B}`$ under either product. The retained average is $`2^{\dim F_0-b}`$ times the indicator of the event imposing the equations of a basis of $`F_0`$. This coarser indicator is nonnegative even if the equations are dependent. Choose the basis from the low-rank generators.

A polynomial of rank $r$ is a function of at most $`r+1`$ linear bits. On its polar radical the polynomial minus its constant is linear. Extend this linear function to the ambient space and subtract it. The result is constant on cosets of the radical. Thus all basis equations together depend on $`O(n B^2)`$ linear bits.

Apply the removal argument [`c16d0ac5c` (2)–(4)](j20-value-overlap-affine.md#a-bound-on-every-affine-fiber) to their span with $`L=\lfloor a_0 n/2\rfloor`$, where every nonconstant character of one true word has mean bounded in magnitude by $`2^{-a_0 n}`$ as proved there. Retain the removed $`O(B^2)`$ words with their true law. Conditional on any values of these words, the remaining linear measurements have row span satisfying (3) of that record. On each attainable fiber, the ratio of the true probability to uniform differs from one by at most

```math
(1+2^{-a_0 n/2})^{O(nB^2)}-1=2^{-\Omega(n)}.
```

This follows by omitting the constant character from the enumerator upper bound. All other terms have either sign. Integrate the coarser nonnegative indicator and restore the two omitted tails to give (3). This uses a separate reduction for each path event, with no protocol-level choice of a smaller common pool.

## One test versus repeated measurements

A fixed binary quadratic measurement on any finite pool has mean within $`2^{-\Omega(n)}`$ of its uniform mean **except at most one assignment**. For rank above $`n^2`$ use (2) directly. Otherwise the affine measurement argument just given retains $`O(n)`$ true words since there are at most $`n^2+1`$ linear bits. It changes the answer probability by at most $`2^{-\Omega(n)}`$. On those retained words replace $`p_i`$ by $`1+f_i/2`$. This unnormalized product has pointwise ratio to the true one $`1+2^{-\Omega(n)}`$, since each factor is bounded below by a positive constant and the correction is exponentially small.

For a subset $S$ of retained words let $`Q_{i,S}`$ sum the indicated word polynomials $`Q_i`$. Expanding the product, the change from the base phase mean is the sum over nonempty $S$ of

```math
2^{-|S|}\mathbb E_U (-1)^{q+Q_{i,S}}. \qquad (4)
```

Two supports at the same assignment have polar distance $`2n|S\triangle T|`$, the rank of the sum of their forms. For distinct assignments and nonempty supports their polar distance is at least $`n/2`$. Indeed the rank of $`D_i+D_j`$ equals $n$ minus the number of cycles of the relative permutation, at least $`n/4`$. The polar matrix of a bilinear form has twice the matrix rank. Therefore only one assignment can have any nonempty support with translated rank below $`n/4`$.

For any fixed assignment the supports with translated rank at most $u$ all lie, if nonempty as a collection, in one Hamming ball of radius $`\lfloor u/n\rfloor`$. On $m$ retained words the count is at most $`(m+1)^{\lfloor u/n\rfloor}`$. Consequently the sum of magnitudes of (4) over supports with rank at least $R$ is at most

```math
\sum_{u\ge R}(m+1)^{u/n}2^{-u/2}\le 5\cdot2^{-u_0/3},\qquad u_0=\lceil R\rceil, \qquad (5)
```

for large $n$ and any polynomially bounded $m$. Taking $`R=n/4`$ proves the measurement statement. In the opposite direction the supplied candidate's sign $`f_i`$ has mean $`1/2+o(1)`$ at $i$ and exponentially small mean elsewhere. A constant number of independent measurements therefore checks a supplied candidate.

For a list of $`k\le2^{c_3 n}`$ supplied candidates, testing membership using **one reply per fresh pool** costs $`\Theta(k)`$ bits for a sufficiently small $`c_3\gt0`$. The positive answer can also name the candidate.

For the upper bound, pad to a power of two with byes and run a knockout tournament. At round $j$ starting at one, compare the two scores in each match with $`Cj`$ fresh measurements per candidate, using a sufficiently large absolute $C$. Conditional on a true candidate remaining, the probability it loses that round is at most $`2^{-j-4}`$ by the constant gap and Hoeffding. The total cost is $`O(k\sum_{j\ge1}j2^{-j})`$. Test the winner to error at most $`1/8`$ with fresh words, also covering the case of no true candidate.

For the lower bound compare the uniform prior on the list with the uniform prior on $k$ other assignments. Couple either transcript to a base transcript until a mismatch. At each base node the chosen fresh measurement has at most one exceptional index. The base path is independent of the index, so the cost of ever seeing such an exception is at most $`B/k`$ for either prior. Before an exception each step costs at most $`2^{-\Omega(n)}`$ in mismatch probability. Thus the two transcript laws have TV at most $`2B/k+2B\,2^{-\Omega(n)}`$, whereas the required success implies TV at least $`1/2`$. This proves the lower bound. A single pooled quadratic cannot give constant mean separation of two lists each containing at least two indices, by the same one-exception bound.

Two individually uninformative replies can already check a supplied candidate together. Use an independent fair bit $Z$ in a different word and ask for $Z$ and $`Z+Q_i`$. Both are marginally fair and their sum is the test. The correction ensures the single bit used as $Z$ is exactly fair.

### A cap on replies per independent pool

For a fixed list of $b$ answer restrictions on one pool the phase expansion has at most $`2^b`$ exceptions and gives probability within $`2^{-a_1 n}`$ of base elsewhere, for a fixed $`a_1\gt0`$. If nonempty the event has base probability at least $`2^{-2b}`$. Its indicator over the binary field is a product of $b$ factors of degree at most two. A nonzero multilinear polynomial is one on at least a fraction $`2^{-k}`$ of inputs for degree $k$, by fixing variables outside a highest monomial and noting that the coefficient of that monomial remains one. Thus for $`b\le cn`$ with $`2c\lt a_1`$ the likelihood ratio is at most $`1+2^{-a_2 n}`$ outside the exceptions for some $`a_2\gt0`$.

Use [`03654920b`'s first-exception argument](j20-value-total-interleaved.md#charge-the-first-violation-to-the-parent-transcript). Fix tapes. Each transcript prefix is a rectangle over independent pools. Up to the first violation its probability ratio is at most $`(1+2^{-a_2 n})^B`$. Only one pool restriction changes per answer, so the parent of a possible first violation has at most $`2\cdot2^{cn}`$ such indices. The reference probabilities sum to one per depth. With at most one correct index at each leaf, uniform-prior success is at most

```math
J^{-1}(1+2B\,2^{cn})(1+2^{-a_2 n})^B.
```

This vanishes for $`B\le2^{a_2 n/2}`$. For the upper bound estimate each of the $`2^{2n}`$ one-word character means to accuracy $`2^{-2n}/32`$ with joint confidence $`3/4`$, using independent fresh one-bit parity replies and Hoeffding. Walsh inversion gives point-mass errors at most this accuracy, so the nearest law identifies by separation. This uses $`2^{O(n)}`$ replies. With $`2n`$ replies per pool, forwarding one word each from $`O(H)`$ independent pools suffices by `1779787cb`.

## Reusing one pool throughout a transcript

For any fixed prefix $E$ in a tree of depth $B$, we show outside at most $`2^t`$ indices that

```math
P_i(E)\le 4\cdot 2^{H/8}U(E)+O(2^{-6B}). \qquad (6)
```

Here $t$ is specified below. We can assume $`H\le B\le n^3`$ by padding at small budgets and only testing a polynomial range. Use (3) with this $B$, or keep all true records for an $`O(H)`$ pool. Thus we work with the original event and $m$ true records, uniform elsewhere, where $`m=O(B^2)`$ in general. Use the same pointwise unnormalized replacement as in (4), with relative error exponentially small even for this $m$.

Write $V$ for the binary span of the polar matrices of the prescribed equations. For each assignment form the collection

```math
\mathcal S_i=\{S\subseteq[m]:\ \exists v\in V,\ \mathrm{rank}(v+\mathrm{polar}(Q_{i,S}))\le R\},
\qquad R=24B .
```

When $`|\mathcal S_i|\le2^{H/8}`$, each such term in the expansion against the event indicator contributes at most $`U(E)`$. For the rest expand that indicator in its answer phases. For every one of those phases use (5) with the same threshold, then average, giving total error at most $`5\cdot2^{-8B}`$. This proves (6) unless the support collection is large. Rank is measured before fixing any of the uniform records, so terms mixing those and the retained words are included.

### Packing translated phases

Choose an integer $k$ such that every ball of radius $k$ among subsets of the retained $m$ words has size at most $`2^{H/16}`$. We can use

```math
\begin{aligned}
k&=\lfloor c_1 H/\log_2 n\rfloor &&\text{for }m=O(B^2),\\[0pt]
k&=\lfloor c_2 H\rfloor &&\text{for }m\le C_2 H
\end{aligned}
```

with sufficiently small positive constants. The first uses $`(m+1)^k`$ and $`B\le n^3`$, the second the binary entropy bound after padding the universe to $`\lceil C_2 H\rceil`$. Take $`t=\lfloor\sqrt{nk/H}\rfloor`$ and suppose

```math
B\le t H/512 .
```

Then $`8tR\lt nk`$ and $`B\lt tH/16`$.

If more than $`2^t`$ assignments have large collections, select $t$ of them with the property that every nonempty sum of their single-word polar matrices has rank at least $`n/4`$. Indeed at each step each sum of earlier choices forbids at most one candidate of distance less than $`n/4`$ from that sum. This uses the pairwise polar distance $`n/2`$. Previously chosen indices are among the excluded candidates.

For each chosen assignment separately, greedily pack more than $`2^{H/16}`$ supports from its collection at mutual distance greater than $k$. For each packed support choose one witnessing matrix $v$ from $V$. A tuple choosing one support for each of the $t$ assignments maps to the sum of the $t$ witnesses.

This map is injective. If two tuples differ, at least one assignment changes membership at more than $k$ records. At each such record the difference of the **unperturbed** phase sums has rank at least $`n/4`$, even if other assignments change there. Different records give disjoint diagonal blocks, so the total rank exceeds $`nk/4`$. Replacing both tuples by their witnesses can change the difference by rank at most $`2tR`$, strictly smaller. This proves injectivity into a space of size at most $`2^B`$, impossible because the tuple count exceeds $`2^{tH/16}`$. Thus (6) holds as claimed.

### First exceptional prefix

Fix the tapes. Charge a first violation of (6) to its regular parent under the same parameter. At each depth at most $`2^{t+1}`$ indices per parent can violate on the next edge. The regular leaf itself can succeed for at most one index. The base prefix probabilities sum to one at each depth and there are at most $`2^B`$ prefixes at that depth. Hence success under a uniform parameter is bounded by

```math
\frac{1+B\,2^{t+1}}{J}
\left(4\cdot2^{H/8}+O(2^{-5B})\right)=o(1).
```

The reduction to a smaller pool was only an estimate for a fixed event. None of these summations changes the reference measure or assumes different visits use independent words. This proves the first two lines of (1).

## Evidence and open point

[Python](j20-value-quadratic.py) tests 25,600 restricted phase sums, 17,388 two-assignment shifts, 512 distinct tuple sums and a masking example with both individual sign means zero but joint product means $`23/32`$ and $`15/32`$. [Lean](j20-value-quadratic.lean) checks the support radius, separation budget, finite packing injection step and comparison of coarse events at trust zero. The rank, probability, induction on adaptive prefixes and asymptotic arguments are by hand. Independent review and priority are open.

The proof allows rank error proportional to $B$ per chosen support, then pays that error $t$ times in the tuple comparison. The log loss for a large pool comes from the size of a Hamming ball. To reach the forwarding order, an argument must control many near coincidences more strongly than this individual rank threshold, or find a way to use such coincidences for a cheaper statistical measurement. There is no new conclusion about arbitrary nonlinear replies on sharing graphs.
