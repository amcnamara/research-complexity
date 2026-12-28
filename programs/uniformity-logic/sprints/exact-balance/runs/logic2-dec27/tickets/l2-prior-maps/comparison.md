# One good partition for each support

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Pair reports (9)–(12)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) · [Common positions](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md) · [Budget proof](budget.md) · [Error comparison](errors.md)

**I found no published explicit family in the checked sources that certifies the two strict charges.** The closest polynomial evaluation theorems miss a specific inequality even if the alphabet and degree are retuned. They bound average image loss, which is stronger than the needed guarantee in one direction. A better analysis of one seed per support is still possible. The random existence bound already fits the powers. This comparison gives neither a new decision algorithm nor an impossibility result for unrestricted tests.

## The numerical test

All maps are fixed before the answers. On $N$ labels write $`d=N^{\kappa+o(1)}`$, $`D=N^{u+o(1)}`$ maps, $`B=N^{b+o(1)}`$ bins per map and permitted number of labels with a peer $`s+1=N^{\kappa-r+o(1)}`$. The range is $`0\lt\gamma\lt1/2`$, $`1-2\gamma\lt\sigma\lt1-\gamma`$ and $`\kappa\gt(1+\sigma)/2`$. From [the two charges (4)](budget.md#consequences-for-the-two-charges) one must have

```math
 b+u\lt \sigma+\gamma,\qquad
 r\gt\frac{u+2\kappa-1-\sigma}{2}\gt\frac u2 . \qquad (1)
```

For the question's $`D=h=N^a`$, $`B=O(dh)`$ and $`s=O(d/h)`$ up to logarithms the target is $`b=\kappa+a`$, $`r=u=a`$. This gives $`\kappa+2a\lt\sigma+\gamma`$, $`2\kappa-a\lt1+\sigma`$. Even allowing different $`B_i,s_i`$ for different maps gives the same supremum $`(2+3\sigma+\gamma)/5`$ for these two prices by [the mixed family inequality](budget.md#a-mixed-family-inequality). That bound concerns the price of a residual sweep for each map, with the price of signatures paid separately.

| Test at $`(\gamma,\sigma,\kappa,a)=(2/5,12/25,3/4,1/20)`$ | Exponent |
|---|---|
| Bin and map charge $`b+u`$ | $`17/20\lt22/25`$ |
| Target residual charge $`2\kappa-a`$ | $`29/20\lt37/25`$ |
| Required lower endpoint for $r$ with this $u$ | $`7/200`$, strict |
| GUV with 16 field elements per bin name | $`1/320`$ |
| Kalev–Ta-Shma with 16 field elements per bin name | $`1/340`$ |

[prices.py](prices.py) checks the arithmetic. Here one may take $`N=q^{20}`$, $`d=q^{15}`$, $`B=q^{16}`$, $`h=q`$, along prime powers for GUV and large primes for the derivative construction. These points test the parameters of the printed bounds. No assumption about tightness of a particular graph is needed.

## A sufficient lossless condenser

Let $`g_y`$ be the map for index $y$. For a support $S$ put $`L_y=|S|-|g_y(S)|`$ and let $`Y_y`$ count labels in $S$ with a peer. The tagged output $`(y,g_y(i))`$ has neighborhood size $`D|S|-\sum_y L_y`$. Near-degree expansion gives

```math
 \sum_y L_y\le\epsilon D|S|
 \quad\Longrightarrow\quad \min_y Y_y\le 2\epsilon |S| . \qquad (2)
```

Indeed $`L_y\le Y_y\le2L_y`$. For a uniform label in a $K$-set and independent uniform seed, a distribution within total variation $`\epsilon`$ of the tagged output and with maximum atom $`1/(KD)`$ must place mass at least $`1-\epsilon`$ on the support of the tagged output. This gives (2) at size $K$. See [Ta-Shma, Umans and Zuckerman, Theorem 8.1, pp. 20–21](https://users.cms.caltech.edu/~umans/papers/TUZ01-final.pdf#page=20) for the tagged equivalence simultaneously up to an entropy cap and [Guruswami, Umans and Vadhan, Lemma 4.1, p. 12](https://users.cms.caltech.edu/~umans/papers/GUV-final.pdf#page=12) for the fixed-size equivalence. At a single dyadic cap take $`K=2^{\lceil\log_2 d\rceil}`$, pad the universe if needed and extend each smaller support to $K$. Deletion only removes conflicts. This gives the required absolute cap at a cost of less than a factor two more.

The seed costs $`\lceil\log_2 D\rceil`$ bits. For a **strong** condenser one can drop the attached seed when naming bins within a map. For an untagged condenser of range $M$, tagging externally still gives (2) because tagging cannot decrease the number of images. The safe bin count is then $M$. Dividing by $D$ needs additional structure such as disjoint equally sized slices with a known indexing rule.

[Cheraghchi, arXiv:1002.2244v3, Definition 1 and Proposition 2, p. 5](https://arxiv.org/pdf/1002.2244v3#page=5) give the strong convention and an almost-injectivity argument. Interpret uniqueness **on the flat support**. For instance, take $`\Omega=\{0,1,2,3\}`$, uniform on $`\{0,1\}`$, $`f(x)=x\bmod2`$ with codomain $`\{0,1\}`$. Error is zero, but no value has a unique preimage on all of $`\Omega`$. The proof's counts over the ambient set would be wrong here. The support-restricted use on p. 15 and the simple counting implication (2) avoid the problem.

Average pair count is another, potentially much stronger, sufficient premise. If every pair agrees on at most a $`C/B`$ fraction of seeds, the expected pair count on a fixed $d$-set is at most $`C\binom d2/B`$. Already one equal pair forces $`D\ge B/C`$ by integrality, and every map has a pair for $`B\lt N`$. Thus this per-pair route at polylogarithmic $C$ exceeds the degree allowance by a power. [The adversarial two-row support](occupancy.md#distinguish-three-kinds-of-collisions) shows why one agreement per pair is insufficient even with nearly equal bucket loads. That note also separates average pairs, average losses and a single good seed by explicit examples.

## Polynomial evaluation sources

Write $q$ for field size, $`n_0`$ for the number of input coefficients, $j$ for the number of output evaluations **besides the seed**. Use $`q^{n_0}\ge N`$ and $`B=q^j`$. The standard degree is $q$. Denote the bound on the **sum** of losses divided by support size by $C$. Passing to a specified $`D\le q`$ seeds and retaining the aggregate proof certifies loss fraction at most $`C/D`$. To certify (1) this way requires $`C=o(\sqrt D)`$ with power slack. The two printed bounds have $`C\ge\sqrt q/2`$ whenever $`B\lt d^2`$, as necessarily holds since $`b+u\lt1\lt2\kappa`$.

**Guruswami, Umans and Vadhan.** In the [13 June 2008 author version, equation (1), Theorem 3.3 and Remark 3.4, pp. 9–10](https://users.cms.caltech.edu/~umans/papers/GUV-final.pdf#page=9), each seed evaluates successive polynomial powers reduced by an irreducible polynomial. For an integer base $H$ their statement gives

```math
 K_{\max}=H^j,\qquad C=(n_0-1)(H-1)j .
```

The remark expressly allows any subset of seeds with this same deduction from its degree. We need $`H^j\ge d`$. Also $`n_0\ge2`$ since $`q\le B\lt N`$. Then $`q^j\lt d^2\le H^{2j}`$ forces $`H\gt\sqrt q`$, and $`H-1\ge H/2`$. See [Budget.lean](Budget.lean), `MapBudget.alphabet`. With $`q=N^u`$ and fixed $j$, the best exponent from this certificate is at most $`u-\kappa/j\lt u/2`$. Rounding $H$ up and using a constant $`n_0`$ suffice to realize this estimate when positive.

[Theorem 3.5, pp. 10–11](https://users.cms.caltech.edu/~umans/papers/GUV-final.pdf#page=10) gives degree $`O(x^{1+1/\alpha})`$ and total tagged size at most $`D^2 d^{1+\alpha}`$ for $`x=(\log N)(\log d)/\epsilon`$, $`0\lt\alpha\lt\log x/\log\log x`$. The raw test above avoids treating this upper bound as an actual alphabet lower bound. Theorem 3.7 reduces the degree to at most $`2(\log N)(\log d)/\epsilon`$, but uses $`j=\lceil\log_2 d\rceil`$. Its $`q^j`$ bins are superpolynomial for inverse power error. The field of characteristic two and the irreducible polynomial can be constructed in $`\mathrm{poly}(\log N,\log q)`$ time by the explicitness argument on p. 11. Repeated squaring and evaluation in (1) of that paper cost polynomial time in the bit lengths here.

**Kalev and Ta-Shma.** [RANDOM 2022, Theorem 3 and equations (1)–(2), p. 12:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol245-approx-random2022/LIPIcs.APPROX-RANDOM.2022.12/LIPIcs.APPROX-RANDOM.2022.12.pdf#page=3) use the polynomial and its first $`j-1`$ iterated derivatives. The hypotheses are $`15\le j+1\le n_0\le\mathrm{char}(\mathbb F_q)`$. At support size $d$ the deduction from the degree and the relative loss allowance are

```math
 C=\frac{n_0(j+1)}2(qd)^{1/(j+1)},\qquad
 \frac Cq=\frac{n_0(j+1)}2(d/B)^{1/(j+1)} .
```

Since $`d\gt q^{j/2}`$, even the root factor in $C$ exceeds $`\sqrt q`$. At full degree and fixed dimensions this gives $`r=(ju-\kappa)/(j+1)\lt u/2`$ when positive. The numerical test uses Theorem 3 directly with $`17\le20\le q`$. It requires no two-sided expansion.

[Chattopadhyay, Gurumukhani, Ringach and Zhao, RANDOM 2026, formal Theorem 23, p. 34:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.34/LIPIcs.APPROX-RANDOM.2026.34.pdf#page=9) retain this loss on the left. [The literal informal rate fails a counting test](occupancy.md#which-theorem-can-be-used). The right-to-left guarantee starts with $`q^{j+1}`$ labels and degree $`q^{n_0-j}`$. Even a decomposition of its $`q^{n_0}`$ outputs into equal seed slices would cost $`DB=q^{n_0}\ge q^{j+1}`$ in the full parameter range $`j+1\le n_0`$. This misses the sublinear signature budget. Theorem 30 on p. 34:11 has fixed loss $`0.01`$ and only infinitely many lengths. [Claim 47, pp. 34:18–19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/LIPIcs.APPROX-RANDOM.2026.34/LIPIcs.APPROX-RANDOM.2026.34.pdf#page=18) gives polynomial time in $`n_0,\log q`$ for neighborhoods. Its Definition 20 includes $`j-1\le n_0/2`$. Even outside that extra restriction the forward derivative evaluations in the 2022 formula take polynomial time directly given a prime field. One can find a prime of the requested order by a deterministic search and trial division in $`O(q^{3/2}\mathrm{polylog} N)`$ time, sublinear for the requested $`q=N^{a+o(1)}`$ since $`a\lt1/2`$. This charge concerns the seed field. The potentially larger sweep prime uses the [separate sequential computation](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/clock.md#why-these-pools-are-eligible-clock-tests).

## What other parameter statements buy

* [Cheraghchi, proof of Theorem 18, p. 16](https://arxiv.org/pdf/1002.2244v3#page=16) records the nonconstructive parameters $`D=O((\log N)/\epsilon)`$ and $`B=O(d/\epsilon)`$ for a strong lossless condenser. Taking $`\epsilon`$ of order $`(\log N)/h`$ gives the right powers in (2). Increasing the constant in the error absorbs the degree constant. Additional maps can be duplicates. This is a sufficient existence comparison with [the direct random bound (10)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family).
* [Capalbo, Reingold, Vadhan and Wigderson, preliminary version of 15 November 2001, Theorems 7.1 and 7.3, pp. 21–22](https://www.cs.princeton.edu/~zdvir/expanders/crvw01.pdf#page=21) give two different trades. With input length $n$, shrinkage $t$ and error $`\epsilon`$, the first seed uses $`O(\log(t+1)+\log(1/\epsilon))`$ bits. The cap in bits is output length minus seed length minus $`\log(1/\epsilon)+O(1)`$. Fast evaluation assumes two auxiliary conductors of size $`S=\mathrm{poly}(2^t,1/\epsilon)`$, obtainable probabilistically in polynomial time in $S$, or deterministically within $`2^{\mathrm{poly}(S)}`$. The coefficient on $`\log(1/\epsilon)`$ and the deterministic preparation cost both matter here. The second theorem evaluates in $`\mathrm{poly}(n,\log(1/\epsilon))`$ time with a seed bound $`O(\log^3(t/\epsilon))`$. Even granting the **strong** output length $`\log_2 d+\log_2(1/\epsilon)+O(1)`$ as used in [Cheraghchi, Theorem 16, p. 15](https://arxiv.org/pdf/1002.2244v3#page=15), this seed bound does not guarantee $`a\log_2 N+O(\log\log N)`$ bits for inverse power error. Theorem 17 there gives the GUV trade.
* [Ta-Shma and Umans, curve samplers, Theorems 5–6](https://users.cms.caltech.edu/~umans/papers/TU06.pdf) use an inverse polynomial in the **input bit length** $`n=\lceil\log_2 N\rceil`$ as the error scale. Their [later Parvaresh–Vardy variant, Theorem 4.1](https://users.cms.caltech.edu/~umans/papers/TU11.pdf) allows entropy loss, including a term $`k\log(8/\epsilon)/\log n`$ at entropy $k$. It does not give (2). [Bauwens and Zimand, arXiv:2609.14587v2, Theorem 1.1, p. 2](https://arxiv.org/pdf/2609.14587v2#page=2) get nearly $K$ right vertices and expansion factor **one** up to size $K$. Covering $K$ neighbors collectively supplies no seed achieving almost $K$ distinct images. [Hsieh et al., arXiv:2504.15087v1, Theorems 1 and 2.2](https://arxiv.org/pdf/2504.15087v1) treat fixed error and constant imbalance. A fixed imbalance already leaves a linear total right size.
* For the **weaker** requirement of just one good map there is a [direct zero-error list criterion](lists.md#exact-translation). For example, the necessary widths are $`d-s-1`$ on input and $`d-1`$ on output, counting labels with multiplicity. The sufficient input width is $`d-\lfloor s/2\rfloor-1`$. [The primary list comparisons](lists.md#primary-comparisons) include an explicit length deficit for random puncturing and an exception to reading a folded-code inequality outside the dimension bound in its proof.

## Selectors and splitters

[Cicalese and Vaccaro, arXiv:1010.1024v1, Lemma 3 and Theorems 3–4, pp. 10–11](https://arxiv.org/pdf/1010.1024v1#page=10) provide the tempting selector count. At $`p=d`$ and $`k=d-s`$, a selector can have $`O(d^2\log(N/d)/(s+1))`$ rows. It realizes distinct rows of the identity on the selected columns. The superselector construction time bound is $`O(p^3N^{p+1}\log N)`$. Even ignoring preparation and accepting a full matrix, isolation in different rows need not occur in one partition.

For a test with **actual partitions**, on labels zero through seven isolate the first four individually and merge the remaining four, then reverse their roles in the second partition. Stack all ten bin indicators. Every label is isolated somewhere on every support. On a set with three labels from each half only three are isolated in either map. A selector guarantee of five out of six on the stack therefore cannot be transferred to a single layer. Conversely any successful family for (9) gives a selector by stacking. This is a strict direction for the given stack.

[Alon and Gutner, arXiv:0805.4300v1, Theorems 2 and 5, pp. 5 and 7](https://arxiv.org/pdf/0805.4300v1#page=7) ask for injective restrictions when the alphabet exceeds the support size. Their explicit balanced splitter of Theorem 5 uses $`\lceil2d^2/(\delta-1)\rceil`$ symbols for $`1\lt\delta\le2`$. Here that already exceeds $N$. Shrinking to $`B\asymp dh`$ and retaining full injectivity would force $`\log D=\Omega(d/h)`$ by [the occupancy count (2)](occupancy.md#a-finite-necessary-condition). The permitted lost labels are essential.

## Reports and unknown positions

Write $`F(S)`$ for the report cells that are one. [Pair report (11)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#two-sets-of-fixed-reports) tests for **some** label in a pool with a distinct occupied partner in the same bin. Its partner may lie outside the pool. With two disjoint doubletons and all four labels in the pool the row is $`(x_1\land x_2)\lor(x_3\land x_4)`$. A single cardinality threshold on a subset cannot implement it. All singletons fail and each named pair passes, forcing threshold two and inclusion of all four. A cross pair would then pass as well.

* [Cheraghchi, Definition 4, p. 7](https://arxiv.org/pdf/1002.2244v3#page=7) requires input weights at least the threshold and counts Hamming distance in scalar tests. The positive gap in [Definition 19, p. 17](https://arxiv.org/pdf/1002.2244v3#page=17) allows free responses for intermediate **pool counts** and changes which input pairs must be distinguished. It differs from a coordinatewise interval between two support vectors. [Corollary 13, p. 12](https://arxiv.org/pdf/1002.2244v3#page=12) gives $`\Omega_u(d^2\log_d N+de)`$ for threshold $u$ and scalar distance greater than $e$, for each $d$ and then sufficiently large $`N\ge N_0(d)`$. No onset for the dense sequence follows from those quantifiers alone.
* [Bui, Chee and Vu, arXiv:2405.05827v1, Theorem 2, p. 3](https://arxiv.org/pdf/2405.05827v1#page=3) treat exactly $d$ defectives and threshold two without a gap. Their nonadaptive test bound is $`O(d^3\log(N/d)\min\{\log N,(\log_d N)^2\})`$. Even the two-stage $`O(d^2\log^2(N/d))`$ bound exceeds the available powers, and the second stage can depend on replies. These are construction bounds.
* [Tran, McMorrow and Scarlett, arXiv:2607.14448v1, model on pp. 2–3 and Theorem 4](https://arxiv.org/pdf/2607.14448v1#page=2) allow selectable thresholds and bound error probability over a uniform support of prescribed size and design randomness. [Coja-Oghlan et al., arXiv:2606.27127v2, Theorem 1.1, p. 3](https://arxiv.org/pdf/2606.27127v2#page=3) likewise use a random support and randomized pooling. High success probability leaves open failure on one support after the design is fixed.

For a common **exact** support the singleton signatures and the pair rows refer to the same set at every map. In the [free interval model](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies), every cell between $`F(H)`$ and $`F(S)`$ is free before corruption. In one bucket take three names `00`, `11`, `01`. Use the two complementary signatures at each bit and the three individual peer indicators. These distinguish all seven exact supports of size at most two. But $`F(\{01\})\subseteq F(\{00,11\})`$. The mandatory singleton and an empty mandatory set with optional `00` and `11` can therefore yield the same reply without any errors. Repeating the rows cannot repair it. [models.py](models.py) checks this, the 247 selector supports and all 96 four-label subset threshold choices including constant rows.

With $W$ positions, $m$ tables per position and up to $E$ corrupted positions, first take the **cell difference**, then count distinct positions. The exact distance needed is $`2E+1`$. The same number of scalar differences can occupy only $`\lceil(2E+1)/m\rceil`$ positions. [The chain and scalar comparison](errors.md) includes the finite exception to Ngo–Porat–Rudra's monotone error claim, the Alon–Hod unrestricted exact control and the earlier Ngo–Rudra scalar separating bound. Projected distance implies scalar distance, so the scalar converse remains applicable once the pinned singleton reduction applies. The free interval premise then excludes this $`2\kappa\gt1+\sigma`$ range regardless of map quality. Exact supports, or another justified coupling of intermediate replies, would require a separate premise.

## What evaluating one sample costs

A map seed and a description of the whole family are different data.

1. A globally fixed seed costs constant syntax if its map is a fixed algorithm. One map cannot cover all supports for $`B=o(N)`$ and $`d=o(N)`$ with $`s=o(d)`$. More generally assign $`\lfloor d/(2D)\rfloor`$ fresh pairs to each of $D$ fixed maps, possible since $`N-d\gt B`$. The same support has at least twice that many colliding labels in each. Guessing a favorable seed for an unknown support gives no fixed report schedule.
2. In a growing explicit family, the index takes $`u\log_2 N+o(\log N)`$ bits and the within-map bin takes $`b\log_2 N+o(\log N)`$. For unequal alphabet sizes, the enumeration $`\sum_{j\lt i}B_j+y`$ for $`0\le y\lt B_i`$ takes $`\lceil\log_2\sum_i B_i\rceil`$ bits. The prefix sums and inverse indexing have to be computable. Unequal **loads** do not require a roster if membership is evaluated by a formula. Even labels in the same bin must be compared for distinctness in the pair test. A branch can name two labels with $`2\lceil\log_2 N\rceil`$ work bits, evaluate the map twice, check that the labels differ and the bins agree, and check pool membership of the first label. This only prices the structural part of a certificate.
3. At the numerical example with $`N=q^{20}`$, a seed and bin together have $`q^{17}`$ possibilities. For $q$ a power of two a separate seed field costs $`(\log_2 N)/20`$ bits and the bin $`4(\log_2 N)/5`$. A literal full table of arbitrary maps takes $`N\sum_i\lceil\log_2 B_i\rceil`$ bits with fixed-width entries. Being able to look up a short index in an uncharged random table is insufficient.
4. In the [pinned width prescription (17)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/width.md#what-fits), the source rank and column already use payload coefficient $`\lambda\beta+\sigma`$. If $`(z,c)`$, the position and column, together with the block size determine the map, bucket and row by a uniform rule, the map index adds no **payload**. It is computed during the sample. An extra independently loaded seed field would instead require $`\lambda\beta+\sigma+u\lt\nu\eta`$ for the same strict packing argument. The [machine convention (18)–(20)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/clock.md#machine-quantifiers) still requires one procedure with common onset, common bad lengths, the target deadline slack $`\xi\lt\eta`$ and a justified probability guarantee. These are conditional accounting comparisons. They supply no identification of the true support or coherence of intermediate replies.

## Search and verification record

I followed the pinned parent statements above, the program evidence and the local academic graph, with external checks of primary PDFs and later versions. I searched lossless condensers and expanders, unbalanced expansion, almost injective and perfect hashing, splitters, selectors and superselectors, list recovery, threshold testing, common bad positions and block errors. The local search reported stale local and DOI vectors, so those matches were lexical. Public artifact and paper vectors were supplementary. The offline graph reported S2AG CS v2 of 10 November 2026 with citing CS papers from 2020 and abstracts from 2018, arXiv snapshot 316 with updates through 25 December 2026, and Crossref to arXiv through July 2026.

The following are selected local S2AG hits in both directions, in the order citing works then references. They are coverage checks, without deduplication across editions.

| Identifier or matched pair | Incoming | Outgoing |
|---|---:|---:|
| GUV, `10.1145/1538902.1538904` | 166 | 0 |
| Kalev–Ta-Shma, `10.4230/LIPIcs.APPROX/RANDOM.2022.12` | 21 | 16 |
| Two-sided graphs, `2409.04549` | 4 | 22 |
| Cicalese–Vaccaro, `1010.1024` and `10.1007/978-3-642-15775-2_18` | 0 | 0 |
| Alon–Gutner, `0805.4300` and `10.1145/1798596.1798607` | 19 | 0 |
| Cheraghchi, `1002.2244` and `10.1007/s00453-013-9754-7` | 14 | 0 |
| Ngo–Porat–Rudra, `10.1007/978-3-642-22006-7_47` | 30 | 0 |
| Lund–Potukuchi, `2005.02478` | 19 | 10 |
| Li–Shagrithaya, `2502.13877` | 12 | 45 |
| Jeronimo–Shagrithaya, `2510.06185` and `10.1145/3798129.3800795` | 13 | 69 |
| Brakensiek et al., `2510.13775` and `10.1145/3798129.3800756` | 14 | 54 |

The three RANDOM identifiers for 2020 paper 30, 2025 paper 53 and 2026 paper 34 did not resolve locally by DOI. I used the primary proceedings versions and separately followed their arXiv records. In particular, the 2020 citation trail led to the growing-list comparisons. The threshold trail led to Bui et al. and Tran et al. No exhaustive correction record was available. The claims about printed exceptions refer only to the linked versions. **Priority remains open.**

All source interpretations and uniformity comparisons here are hand deductions. The individual notes record the exact scope and commands of the [occupancy](occupancy.md#reproduction-and-scope), [chain](errors.md#verification), [mixed budget](budget.md#verification) and [list](lists.md#evidence) checks. This is evidence under decision, with no independent review verdict or change to the standing of the decision obligation.
