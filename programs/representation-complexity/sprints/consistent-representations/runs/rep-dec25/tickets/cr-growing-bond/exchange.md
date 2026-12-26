# Cheap exact squares that defeat mixtures of unambiguous estimates

**COINS · cr-growing-bond · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** The [local direction test](estimate.md) gives one unambiguous weighted tree estimating the whole weight to a constant factor. Could a collection of such estimates be necessary for efficient conversion? Here even a polynomial mixture fails, **allowing a different binary tree for each term**. The same positive function has polynomial exact compatible real squares. A lower bound on the number of active computations survives arbitrary cancellations inside an amplitude.

## Claims

Divide $n$ input bits into $`N=\lfloor n/k\rfloor`$ disjoint blocks of $k$ bits each. Leave the remaining bits unused, with singleton tables of ones to maintain scope. The parameters below are for sufficiently large $n$, with $`\epsilon=2^{-a}`$.

| Family | $k$ | $a$ | Obstruction at polynomial size |
|---|---|---|---|
| Small blocks | $`12\lceil(\ln n)^2/12\rceil`$ | $`\lceil(\log_2 n)/4\rceil`$ | Even a positive source with table ratios at most $`1+\exp(-(\ln n)/(40\ln\ln n))`$ can defeat polynomial mixtures of unambiguous estimates. |
| Large blocks | $`12\lfloor n/(12(\ln n)^4)\rfloor`$ | $`\lceil\log_2(n/(\ln n)^2)\rceil`$ | Some amplitude in any efficient list must have $`\Omega(n/(\ln n)^5)`$ active computations on some input. |

Use the same simple graph in each block with maximum degree at most 48 and an edge between any disjoint two sets of $`k/4`$ vertices. Write $m$ for its edge count, at most $24k$. With $`\sigma_i=(-1)^{x_i}`$, put

```math
S_b=\sum_{ij\in E_b}\sigma_i\sigma_j,\qquad
P=\prod_{b=1}^N(1+\epsilon S_b). \qquad (13)
```

Both choices have $`m\epsilon=o(1)`$, $`n\epsilon/\ln n\to\infty`$ and $`N^4(m\epsilon)^{32}=o(1)`$. In particular $P$ has full support. All the conclusions are invariant under a known positive global rescaling, with the same rescaling of estimates and its square root for amplitudes.

**Sources.** A zero and unit network of polynomial bond suffices in both cases. Small blocks also have an everywhere positive realization of bond $`O((\ln n)^2)`$ with the table ratio in the first row. These are $`B=0`$ and $`B=1`$ cases respectively in the [reviewed convention](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`.

**Restricted lower bound.** Give each scalar $`F_j`$ its own tree with at most $D$ states per edge. This includes smooth structured-decomposable real circuits with at most $`D-1`$ edges per scalar. A computation is a complete hidden assignment or a parse choosing one child per sum and both per product. Count a computation as active if its contribution at the word is nonzero. Allow at most $A$ active computations per scalar per word. Unambiguous means $`A=1`$. Set $`\rho=10^{-6}`$ and $`d=\rho n\epsilon/8`$. For $`\nu=1`$ or $`\nu=1/2`$, suppose

```math
e^{-d}P^\nu\le\max_{1\le j\le J}|F_j|\le e^d P^\nu
\quad\text{on every word},\qquad \ln J\le d/2. \qquad (14)
```

Then with $`t=2^a`$,

```math
A\ln(1+tD^N)=\Omega(n). \qquad (15)
```

In particular unambiguous scalars require $`D=\exp(\Omega(k))`$. Polynomial $D$ requires $`A=\Omega(k/\ln n)`$. Regardless of $A$, for **one** scalar $`F_j`$ and one edge of its chosen tree the matrix rank of its pointwise power $`F_j^t`$ is $`\exp(\Omega(k))`$ or larger. The conclusion holds for every choice of the list and trees satisfying (14).

**Applications.** For an estimate $`Q=\sum_j F_j`$ with nonnegative summands and $`e^{-d/2}P\le Q\le e^{d/2}P`$, use $`\nu=1`$ and the largest summand. Internal weights can have either sign. Even signed summands work provided $`|F_j|\le e^d P`$ individually, since some absolute contribution is at least $`Q/J`$. For $`Q=\sum_j F_j^2`$ with the same guarantee, take $`\nu=1/2`$. These include factor two for large $n$ and pointwise equality. No bound on cancellation **within** any scalar is used in (15).

**Exact upper bound.** With no limit on active computations, (13) admits polynomially many real amplitudes on **one** tree, with polynomial total edges for the compiled squares and sum. The conversion below uses the [product rule](../cr-multiply/product.md) at `776178a1a49ddb858ffdd5b81be26f39777dfe18`. Thus an implication from small exact squares to small mixtures of unambiguous estimates would be false, even allowing redesign of all the estimates.

## Cuts for separately redesigned terms

Use the [bounded degree construction](../cr-switch/gap.md) at `b83b72bda1ed9b3e36eb3ee03a75dbde9d2e0f6c`. Take the union of the undirected edges of 24 independent random permutations, deleting loops and repetitions. For fixed disjoint quarter sets, the probability of no image from the first to the second in any permutation is at most $`(3/4)^{6k}`$, by sampling without replacement. There are at most $`3^k`$ pairs. The product is less than one. One can specify the first valid graph in lexicographic order for this size question.

Fix a proposed scalar tree. For each block descend from the root always taking the child with more leaves of that block, breaking ties arbitrarily. Stop when the count first drops to at most $`2k/3`$. At least $`k/3`$ remain. A maximal graph matching across this edge has at least $`k/12`$ pairs, as otherwise both unmatched sides have at least $`k/4`$ vertices.

Remove all the chosen tree edges, at most $N$ in total. Duplicates count once. Each matched pair has its endpoints in different components. Color components independently with two equiprobable colors and fix a coloring that separates at least half the pairs. The resulting leaf partition $`X\mid Y`$ has at least $`Nk/24\ge n/48`$ crossing graph edges. Nested removed edges and scattered blocks are allowed.

Write a word as $`(x,y)`$ according to this partition. Fixing the states on the removed tree edges gives at most $`D^N`$ terms,

```math
F(x,y)=\sum_{\ell=1}^{L}u_\ell(x)v_\ell(y),\qquad L\le D^N. \qquad (16)
```

Sum within each component and multiply the results by color. Every nonzero term on a word requires at least one active computation with its specified tuple. Hence at most $A$ products are nonzero at that entry.

For a structured circuit use the first gate reached at each removed child scope as state. In a full parse the common splits force exactly one entry from its parent, including when sums are nested. After specifying those gates, the parse choices in a component run from its entry to its cut exits. Any such choices splice with any other components having the prescribed gates. Put a sum-edge weight with the sum making the choice. This partitions the parse expansion by tuples and proves (16), retaining the active-count bound even with cancellations and shared gates. A scalar circuit with $s$ reachable edges has at most $`s+1`$ gates. The [explicit product convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` ensures polynomial expanded cost bounds both the number of amplitudes and their individual circuit sizes.

## One input distribution before choosing a term

At each vertex number the incident edges injectively from one through 48. Give each graph edge a fair random sign, and each vertex a private fair sign and uniform random index in this range. Make all these seeds independent. A vertex uses the sign on its indexed edge if present and its private sign otherwise. Include the unused bits as isolated vertices. Each spin has mean zero and adjacent spins have correlation $`1/48^2`$ since they select their shared edge with exactly this probability. Call the resulting law $`\mu`$. It is independent of every choice of target.

Let $`w=(x,y)`$ and $`w'=(x',y')`$ be independent with law $`\mu`$. For any real function $f$ use

```math
\Delta f=f(x,y)+f(x',y')-f(x,y')-f(x',y).
```

For each fixed partition constructed above and $`S=\sum_b S_b`$, the same-side graph terms cancel. Each crossing graph edge contributes $`2/48^2`$ in expectation because the crossed expectations vanish by independence. Thus $`\mathbb E\Delta S\ge n/(24\cdot48^2)\gt18\rho n`$.

There are at most $52n$ independent seeds for the pair. Changing one affects at most two spins in a single word. A spin change affects at most 48 products by at most two each, in one original and one crossed score. Hence the bounded difference per seed is at most 384. The [bounded differences inequality, Theorem 7.1](https://www.stat.cmu.edu/~arinaldo/Teaching/36710/F18/Scribed_Lectures/Sep24.pdf#page=1) gives, for $`\eta=10^{-20}`$ and all sufficiently large $n$,

```math
\Pr[\Delta S\lt 8\rho n]\le
2\exp\left(-\frac{2(10\rho n)^2}{52n\cdot384^2}\right)\le e^{-10\eta n}.
```

For $`|z|\le1/2`$ we have $`|\ln(1+z)-z|\le2z^2`$ by integrating the derivative. Uniformly $`|\ln P-\epsilon S|\le2N\epsilon^2 m^2=o(n\epsilon)`$ since $`m\le24k`$ and $`\epsilon k=o(1)`$. Therefore

```math
\Pr[\Delta\ln P\lt4\rho n\epsilon]\le e^{-10\eta n}. \qquad (17)
```

For each scalar call a word heavy if $`|F_j|\ge e^{-d}P^\nu`$. By (14) there is one scalar $F$ whose heavy set has $`\mu`$-mass at least $`1/J`$. **Now** take the partition for its tree. There is no union bound over binary trees. Draw $`H=\lfloor e^{\eta n}\rfloor`$ independent words conditional on this heavy set. On any pair the bad probability in (17) grows by at most $`J^2=e^{o(n)}`$. A union bound over pairs gives a choice of words $`w_i=(x_i,y_i)`$ all heavy for this one scalar, with $`\Delta\ln P\ge4\rho n\epsilon`$ between every two distinct indices. No rows or columns repeat since a repeat would make the difference zero.

## Sparse powers and crossed products

Set $`F_{ij}=F(x_i,y_j)`$. The two off-diagonal upper bounds in (14) and two diagonal lower bounds give

```math
\left|\frac{F_{ij}F_{ji}}{F_{ii}F_{jj}}\right|
\le\exp(4d-4\nu\rho n\epsilon)\le e^{-\rho n\epsilon}
\quad (i\ne j).
```

Put $`U_{ij}=F_{ij}^t/F_{ii}^t`$. The matrix with entries $`U_{ij}U_{ji}`$ has unit diagonal and absolute off-diagonal entries at most $`e^{-\rho n}`$. Its rank is $H$ by strict diagonal dominance. If $U$ is a sum of $h$ rank-one products, multiplying its expansion by the transpose entrywise gives at most $`h^2`$ rank-one products. Hence $U$ has rank at least $`\sqrt H`$. This uses the entrywise power method of [Alon, Section 2, especially Lemma 2.3](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=2). Only the **product** of opposite orientations has to be small.

In the multinomial expansion of the $t$-th power of (16), any monomial involving more than $A$ distinct tuples vanishes at every entry. Each remaining exponent vector can be encoded in $A$ slots, each empty or recording a tuple and a multiplicity from one through $t$. Every monomial still separates into a row and column factor, including after row normalization. Thus

```math
\sqrt H\le (1+tL)^A\le (1+tD^N)^A.
```

This proves (15). For polynomial $D$ we have $`\ln(1+tD^N)=O(N\ln n)`$ in both examples. For $`A=1`$, use $`\ln(2t)=O(\ln n)`$ and divide the remaining lower bound by $N$.

**Intrinsic power rank.** A scalar tensor can use the column spaces of all its single-edge flattenings on the chosen tree as its message spaces simultaneously. At a parent the space lies in the product of the child spaces by the two commuting projections, as in [the orthonormal construction](fourth.md#contract-each-split-in-orthonormal-coordinates). Apply this to $`F^t`$ itself. If every removed edge had rank at most $`r_*`$, fixing their states would give at most $`r_*^N`$ separated terms, as in (16). But even the sampled power matrix has rank at least $`\sqrt H`$, unchanged by nonzero row scaling. Hence some edge has rank at least $`H^{1/(2N)}=\exp(\Omega(k))`$.

For **any** realization of this scalar on its tree, the columns of that power flattening are homogeneous degree $t$ polynomials in the inside message entries. Therefore homogeneous evaluation rank there is at least $`\exp(\Omega(k))`$. Rescaling nonzero messages does not change it. Nor can it decrease at a higher degree, since one may multiply by a linear form nonzero on every nonzero message, chosen off finitely many hyperplanes. This applies even to approximation by many separately structured amplitudes. In particular take $`F=P`$ and $`J=1`$. At every choice of scalar tree the [evaluation test](../cr-branch/directions.md#source-condition) at `6ccfee94f2e17481865d773192967f9d80fb7e39` uses a degree at least $`n\ge t`$ for large $n$. Its required polynomial rank fails. A bounded span at that scope would give only polynomially many monomials at degree $t$, so the scalar bond and gate span must also grow on every tree.

**Controlled cancellation.** There is a stronger bound if each individual product in (16) is bounded in absolute value by $`e^d P^\nu`$ on every word. This is automatic for nonnegative computations satisfying (14), and holds for signs when the absolute sum of path weights obeys that bound. A product can reach $`e^{-2d} P^\nu`$ in absolute value on at most one of the $H$ selected words. Otherwise its two diagonal values and two crossed values have equal products while their absolute ratio in crossed over diagonal order is at most $`\exp(6d-4\nu\rho n\epsilon)\lt1`$. For polynomial $D$ we have $`L\le D^N=e^{o(n)}\lt H`$. On at least one selected word every individual term is below this threshold, yet $`|F|\ge e^{-d}P^\nu`$. More than $`e^d`$ terms must be active there. For arbitrary signed cancellations only (15) has been shown.

## Two source realizations

**Zero and unit.** Use a block selector with $`t-m`$ constant choices. For each graph edge add two copies of each of the two assignments making its endpoint spins agree. Broadcast the selector by equality tests throughout the block tree, checking the selected bits at singleton tables. The resulting count is

```math
(t-m)+2\sum_{ij\in E_b}[\sigma_i=\sigma_j]=t+S_b .
```

All tables have entries zero or one and bond at most $`t+3m`$. Join blocks with bond one to obtain $`t^N P`$. The choices within a block overlap heavily. With the same common block tree each block alone is already a short sum of indicator squares. Expanding their product would incur a multiplicative list cost.

**Positive tables for small blocks.** Use a binary block tree of height $`h=\lceil\log_2 k\rceil`$. A hidden edge inside the block carries a uniform label on $r$ points, the least power of two at least $`m+1`$. Use $m$ mutually orthogonal mean-zero signs $`h_e`$ of mean square one on that label set, e.g. distinct nonconstant Walsh characters. Call a vertex active for graph edge $e$ when its subtree contains at least one endpoint. Write $`b_e\le 2h+1`$ for the number of active vertices, including the block root. Set

```math
q=\left\lfloor a/(2h+1)\right\rfloor,\quad \tau=2^{-q},\qquad
c_{v,e}=\begin{cases}
\tau & \text{below the block root},\\[0pt]
2^{-a+q(b_e-1)} & \text{at the block root}.
\end{cases}
```

All coefficients are at most $`\tau`$. At a leaf $i$ use $`1+\sum_{e\ni i}c_{i,e}h_e(\mathrm{out})\sigma_i`$. At an internal vertex use

```math
1+\sum_{e:\,v\text{ active for }e}
c_{v,e}\ h_e(\mathrm{out})
\prod_{u:\,u\text{ active child for }e} h_e(\mathrm{label\ from\ }u).
```

Omit the output sign at the block root. Average the product over independent uniform hidden labels, implemented by dividing each nonroot table by $r$. In the expansion a constant choice at the block root forces constant choices throughout by the zero means. A root choice $e$ forces exactly the active descendants to choose the same $e$ by orthogonality. Their coefficients multiply to $`\epsilon`$ and the leaves supply $`\sigma_i\sigma_j`$. This gives exactly (13), using ones above blocks.

Before division, every entry lies in $`[1-m\tau,1+m\tau]`$. Here $`q\ln2\sim(\ln2/16)\ln n/\ln\ln n`$. Thus the ratio is eventually at most $`1+4m\tau\le1+\exp(-(\ln n)/(40\ln\ln n))`$. The allowed ratio in [the sufficient test for arbitrary shapes](estimate.md#three-regimes) is $`1+\exp(-(\ln2+o(1))\ln n/\ln\ln n)`$. The two results locate the scale of variation for **universal unambiguous estimation** up to constants in the exponent. The obstruction concerns estimators on any trees, regardless of whether they use local directions.

For a matched control on the **same** small-block graphs increase $a$ to $`\lceil10\log_2 n\rceil`$. Now $`q\ln2\sim(10\ln2/4)\ln n/\ln\ln n`$, so the sufficient test applies. The exact scalar messages can still require exponential homogeneous evaluation rank. To see this directly in all three parameter settings, on one block take the balanced tree edge and the matching above. Retain an induced matching of size $`s=\Omega(k)`$ by repeatedly taking a pair and discarding all pairs with an endpoint neighboring either endpoint of the chosen pair. Each step removes at most 98 pairs. Fix the other bits and write the free spins as $`x_i`$ inside and $`y_i`$ outside. Up to a positive factor the restricted matrix is

```math
c+\epsilon\sum_{i=1}^s (\alpha_i x_i+\beta_i y_i+x_i y_i)
```

with $`c\ge1-\epsilon m`$ and $`|\alpha_i|,|\beta_i|\le48`$. Averaging against one and the separate $`y_i`$ gives $`c+\epsilon\sum_i\alpha_i x_i`$ and $`\epsilon(\beta_i+x_i)`$ in the column space. Subtraction gives the nonzero constant $`c-\epsilon\sum_i\alpha_i\beta_i`$ since $`\epsilon k=o(1)`$. Thus one and the $s$ independent signs are linear forms in the inside message. Products padded with ones give $`2^s`$ orthogonal characters at every degree at least $s$, even on these restricted rows. This also gives scalar rank $`\Omega(k)`$ at some edge of **every** tree. The matched control separates small approximate labels from small exact evaluation rank.

## One common exact list

Write $`z=\epsilon S_b`$ on a block. In the notation of the product rule use

```math
R=64N^4,\quad B_b=z^{32},\quad A_b=1+z+z^{32},
\qquad A_b-RB_b=1+z-(R-1)z^{32}. \qquad (18)
```

The symbols with subscripts here denote factors, distinct from the log range and active count. $`B_b`$ is one square. The polynomial $`1+z+z^{32}`$ is nonnegative on the entire real line, since $`z^{32}\ge -z`$ for $`z\le-1`$. It is a sum of two real polynomial squares of degrees at most 16. Take one root from each complex conjugate pair and half the multiplicity at each real root to get a degree-16 complex polynomial whose squared modulus is the given monic polynomial. Use its real and imaginary parts.

For the last expression in (18), expand $`z-(R-1)z^{32}`$ into sign monomials $`\chi`$ with real coefficients $`b_\chi`$, allowing also the constant character. The sum of absolute coefficients is at most $`m\epsilon+(R-1)(m\epsilon)^{32}\lt1`$. Use a constant square of value $`1-\sum|b_\chi|`$ and for each nonzero coefficient use

```math
\frac{|b_\chi|}{2}\left(1+\mathrm{sgn}(b_\chi)\chi\right)^2 .
```

This pays exactly the last expression because $`\chi^2=1`$. Thus there are $`M=O(1+m^{32})`$ squares in this block certificate. Each constituent of all three certificates uses at most $`E=O(k(1+m^{16}))`$ edges on any fixed block tree, by expanding the polynomials of degree at most 16 into products of singleton signs and ones. A certificate entry for the last expression needs just one character and a constant.

For clarity, [equations (2)–(3) of the product rule](../cr-multiply/product.md#distribute-each-derivative-over-blocks) interpolate the derivative of $`\prod_b(A_b+uB_b)`$ at $N$ positive nodes $`u_i`$. Evaluation at $`-1`$ is the node average plus a linear combination of derivatives with weights $`|d_i|\le30N^2`$. The resulting sum over $`(i,b)`$ has one exceptional factor

```math
N^{-2}(A_b-RB_b)+\left(N^{-2}(R+u_i)+d_i\right)B_b .
```

Both coefficients are nonnegative. All other factors are $`A_\ell+u_iB_\ell`$, each at most four squares. Multiply these as quaternion norms, using one exceptional scalar at a time. Thus the exceptional lists are never multiplied together. All terms use one tree joining the block trees. The bound is $`4N^2(M+2)`$ amplitudes, each costing $`O(N(E+1)+n)`$ edges including padding. Even separate self-products and all links cost $`O(N^2(M+2)(N(E+1)+n)^2)`$ edges. The scale for the unit source can be put at every amplitude root. This proves existence with real coefficients, without a running time or finite precision claim.

## What the controls decide

Consider the original fixed-cut test $`1+3\sum_{i=1}^p y_i\sum_{j=1}^s x_{ij}`$ on bits. A selector broadcast as above uses $`1+3ps`$ states with zero and unit entries on any tree, and the summands are already indicator squares. On the cut of all counts against all probes take counts from $`\{0,1,4,16,\ldots\}`$ up to $s$. For any distinct vectors there is a single probe giving a ratio at least $`13/4`$ in the larger direction, whereas the all-zero probe gives equal values. Under [the upward rounding test (4)](estimate.md#source-test-and-result), the root estimate lies between the truth and $`e^{1/2}`$ times the truth. Two inside inputs with the same label give estimates in one fixed ratio across probes since the inside multiplier factors out. That would allow true ratios to vary by at most $`e\lt13/4`$. This requires $`(2+\lfloor\log_4 s\rfloor)^p`$ labels **at that cut**. Redesign could avoid this cut, which motivated (13).

For either row of the opening table even a different scalar tree cannot admit the polynomial label test (4) because (4) alone supplies one unambiguous estimate to factor $`e^{1/2}`$. The same applies to polynomial mixtures attempting this accuracy. A coarser approximation allowing log error larger than $d$ need not be excluded. In particular the [concurrent scale argument](../cr-free-range/gauge.md) at `f765a88ac6f0485669a0ea1384e48245596dac93` allows a free polynomial log error and retains a bond-dependent exponent.

The [branching theorem](../cr-branch/branch.md) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a` and its review charge $`[nr(1+B)]^{O(r^2)}`$. The hypotheses of bounded bond, [bounded span](../cr-branch/cone.md) at `611964bd940be92011a955bed24b00a565ddb2a7` and polynomial homogeneous evaluation ranks all fail on these inputs, including the matched control. The [switch obstruction](../cr-switch/gap.md) uses potentially very large weights at width two. Its first example has a cheap sum of two unambiguous estimates. Its many-term exclusion imposes bottom-up determinism. Here both restrictions are removed at controlled range by allowing growing source bond. Conversely this argument gives no lower bound on a width-two source. The fixed-bond reviewed simulation still applies there at controlled range.

[Leland and Choi, Theorem 4.1](https://arxiv.org/pdf/2506.01281#page=7) separate deterministic decomposable circuits in total variation, allowing unstructured targets and using a hard support. Their source splits into two deterministic components. Here the source has full support and a common structure, and the comparison permits many structured terms with independently chosen trees under multiplicative pointwise error. No total variation conclusion follows. This is a restriction on routes to [Loconte, Mengel and Vergari, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6). In particular (15) cannot bound the size of unrestricted compatible squares since the exact list in (18) passes that test.

## Verification boundary

[Exchange.lean](Exchange.lean) proves the rank bound from the crossed products, the univariate nonnegativity, the sparse power expansion with row division, the resulting bound on sample size and the exponent-vector count. All six reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned command](fourth.md#checks-and-scope) with `Exchange.lean`. The cited product rule is an input. I checked its derivative formula and costs by hand and replayed its [Lean](../cr-multiply/Product.lean) and [Python](../cr-multiply/product.py) tests, including 528 monomials, 96 product identities and 500 quaternion products.

Run `python3 -B -Werror exchange.py` in this directory. [The finite check](exchange.py) uses the complete graph on four vertices, three incident choices per vertex and all balanced splits. It computes the law and checks the exchange mean over 1,536 weighted pairs, the positive realization with 1,152 table entries and the unit count on all 16 words at $`a=20`$. It checks 210 placements of two blocks on eight leaves. At $`a=6`$ it tests all 16 parity corrections for $`N=3`$ and 336 off-diagonal products on eight block-constant words including the row sums after powering. There are also 2,016 fixed-cut probe comparisons. These are small exact arithmetic controls. The graph existence and cuts, asymptotic concentration, interpretation in circuits, general positive realization and application of the product rule are hand deductions. Independent review and priority are open.
