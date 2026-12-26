# The cost of direction labels at fixed contrast

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate obstruction to a certificate

For each fixed $`1\lt C\le 1+2^{-24}`$ the [direction test (4)–(5)](../cr-growing-bond/estimate.md#source-test-and-result) can use $`n^{O(r)}`$ labels, for bond $r$ and arbitrary tree shape. On complete binary trees there are sources for which **every** such certificate needs $`n^{\Omega(r)}`$ labels. This holds along a range of growing bonds, including arbitrarily slowly diverging ones. The same sources have polynomial exact compatible squares on the original tree.

The lower bound extends to unambiguous estimates allowing a separately redesigned tree per summand. The [earlier exchange example](../cr-growing-bond/exchange.md#claims) gave $`\exp(\Omega(r))`$ states for certain positive sources with $`r=O(\log^2 n)`$. The extra factor $`\log n`$ in the new exponent matters even at very slowly growing bond. Each real channel now carries logarithmically many independent bits. Permuting positions in different sums prevents keeping all carries local to one side of a new cut.

## Rounding upper bound

Use $`K=4`$ and $`\lambda=1+1/(8n)`$ in (4). Mask zero leaf slices and use their replacements as in [the local view construction](../cr-growing-bond/estimate.md#directions-from-local-views). Keep leaf directions exact. For every internal outgoing vector in either direction first divide by its minimum, getting coordinates in $`[1,C]`$. Round each down on a grid starting at one of step $`1/(8n)`$ and normalize by the new coordinate sum. This gives the required projective error and the rounded ratio is still at most $C$. There are at most $`(1+8n)^r`$ labels. Use the scalar one in the exterior. For (5) each active row of $w$ is a contraction of the two supplied directions with table entries divided by a denominator at least their weighted mean. Thus $`w_{ijk}\le C p_{Lj}p_{Rk}`$. Both exterior directions on the child edges have ratio at most $C$, giving $`\pi_{Lj}\ge p_{Lj}/C`$ and likewise on the right. Hence $`C^3\le K^2`$ suffices. In particular the earlier edge bound (6) gives $`n^{O(r)}`$ even after expansion.

For the converse recall why directions imply an unambiguous estimate. The exact upward tables at each active site are bounded between the supplied direction times the product of upper scales in its subtree and that same vector divided by $`\lambda`$ once per internal site in the subtree, with the latter the lower bound. This follows by inserting both child bounds in the nonnegative join and using (4). At the root the estimate from the scales is within $`\lambda^{n-1}\le e^{1/2}`$ for any allowed $`K\ge1`$. The two directions on each edge give at most the square of the label count in states, and the upward and downward sweeps determine a unique consistent configuration. The lower bound below is for this *whole scalar* at constant accuracy. It does not require reading a hidden message from an amplitude.

## Parameters and source

Let $`n=2^H`$ with $H$ a sufficiently large power of two. Set

```math
M=H/32,\quad m=M-1,\quad k=2^t,\quad
0\le t\le\sqrt H/8,\quad d=2^{19}-2,\quad E=dk.
```

Use integral $t$. Each of $`N=n/((d+2)kM)`$ disjoint complete blocks has $k$ left and $k$ right data symbols plus $E$ sum symbols, each with $M$ physical input bits. Give the two sets of data symbols $d$ perfect matchings, allowing repetitions. For each matched pair $e$ use a separate sum symbol. Assign a permutation of the low $m$ positions of the right symbol to this pair, leaving the highest position fixed. Denote the values of the left, permuted right and sum symbols, interpreted as unsigned integers and divided by $`2^M`$, by $`X_e,Y_e,W_e`$. Define

```math
D_e=X_e+Y_e-W_e,\qquad S_b=\sum_{e\text{ in }b} D_e^2,\qquad
P=\prod_{b=1}^{N}(1-\epsilon S_b),\quad \epsilon=n^{-1/4}. \qquad (10)
```

This has full support since $`S_b\le 4E=n^{o(1)}`$ for large $n$. A single choice of the matchings and permutations, proved to exist below, is used in every block.

### Positive realization

Use a complete binary tree in each block of height $`h=\log_2((d+2)kM)`$. Write $`D_{e,U}`$ for the part of the linear form on leaves below vertex $U$. Take $r$ the least power of two at least $`2E+1`$. Assign the $2E$ channels distinct nonconstant Walsh signs $`f_e,g_e`$ on a uniform $r$-point label. Their means are zero and their pairwise inner products are Kronecker deltas. Fix a constant $`a\ge28`$ large enough that $`(1+4\cdot2^{-a})/(1-4\cdot2^{-a})\le C`$. Set

```math
\tau=2^{-a}/E,\qquad \beta=n^{-1/8}\tau^{-h},\qquad b_j=\beta\tau^j.
```

For large $H$ one has $`\beta\le\tau`$, since $`(h+1)\log_2(1/\tau)\le H/64+o(H)`$. Use independent uniform laws on internal labels, implemented by dividing each nonroot table inside a block by $r$ on its outgoing edge. Before that constant division, the leaf at $U$ sends

```math
1+\sum_e\left(f_e(i)\beta D_{e,U}+g_e(i)(\beta D_{e,U})^2\right).
```

At a nonroot join with parent and child labels $`i,l,q`$ use, before the same division,

```math
1+\sum_e\left(
\tau f_e(i)(f_e(l)+f_e(q))+
\tau^2 g_e(i)(g_e(l)+g_e(q)+2f_e(l)f_e(q))
\right). \qquad (11)
```

At the block root omit the linear term and replace $`g_e(i)`$ by $`-1`$. Use bond one above each block with all joining entries one. The deviation from one in (11) is at most $`E(2\tau+4\tau^2)\le4\cdot2^{-a}`$, covering the block root too. The leaves are positive. The internal contrast does **not** tend to one throughout. At three zero labels (11) is at least $`1+2\cdot2^{-a}`$ while its mean is one. The constant divisions preserve all within-table ratios.

Averaging (11) against the two child messages returns the leaf formula with $`\beta`$ replaced by $`b_j`$ at height $j$. Indeed averaging against $`f_e`$ or $`g_e`$ extracts the linear or quadratic coordinate. Combining the two squares and the cross term gives exactly $`(b_j D_{e,U})^2`$. Thus the block root gives $`1-b_h^2 S_b`$, as required in (10). All these dimensions are $`\Theta(k)`$ inside blocks. The construction uses ordinary scalar entries and costs polynomially many edges.

### Exact target

Take $`X=-S_b/(9E)`$ and $`\alpha=9E\epsilon\le N^{-1/8}`$ for large $n$. Then $`1-X`$ has the constant and the scaled $`D_e`$ as its square list. For $`1+X`$, each $`9-D_e^2`$ has a list by writing $`x=X_e,y=Y_e,z=-W_e`$ and using

```math
9-(x+y+z)^2=3(1-x^2)+3(1-y^2)+3(1-z^2)
+(x-y)^2+(x-z)^2+(y-z)^2 .
```

Each reading is a convex combination of signed single bits and zero. For values $`s_i`$ with mean $x$ and weights $`p_i`$, use $`1-x^2=\sum_i p_i(1-s_i^2)+\sum_i p_i(s_i-x)^2`$, taking singleton square roots in the first term. All entries are linear functions of bits or constants with edge rank at most two. Average over $e$ with factor $`1/(9E)`$.

Apply [the complementary product rule (19)–(22)](../cr-growing-bond/overlap.md#an-application-requiring-only-complementary-certificates), from the [interpolation identity](../cr-multiply/product.md#distribute-each-derivative-over-blocks). Its degree parameter can be 20 since $`64N^4\alpha^{40}\le64/N`$ and $`\alpha=o(1)`$. On the complete source tree at most one block crosses any edge. Each $X$ has edge ranks $`O(E)`$ by the quadratic formula and the complementary lists have length $`O(EM)`$. Thus (20) there is polynomial, the number of amplitudes is polynomial and the explicit bound there charges outputs, self-products and final links. This proves exact equality on the same tree for (10), for *any* choice of permutations.

## Forcing separated bit pairs

Require that any two-coloring of the $2km$ low data bits in a block with each color used at least $`2km/3`$ times separates at least $`c_0km`$ matched pairs of bits, for a constant $`c_0\gt0`$. The bit pairs are the left position and the right position contributing to the same digit before adding, for each edge and low position.

Here is a counting proof. In a uniform permutation of $u$ elements consider the number $V$ of images from a fixed set of size $`\ell`$ into a set of fraction $p$. Then $`\mathbb E 2^{-V}\le(1-p/2)^\ell`$. Indeed $`2^{-V}`$ is $`2^{-\ell}`$ times a product of one plus the indicator of a miss at each position. In its expansion the probability of missing at any $q$ prescribed positions is at most $`(1-p)^q`$ by sampling without replacement. Multiplying estimates across independent permutations gives $`\mathbb E2^{-V_{\rm tot}}\le e^{-\mu/2}`$ for total mean $`\mu`$. Hence

```math
\Pr[V_{\rm tot}\le\mu/2]\le
\exp(-(1-\ln 2)\mu/2)\le\exp(-\mu/8).
```

First choose $d$ independent uniform matchings of the symbols. Any prescribed left and right sets each of size at least $`k/8`$ have expected edge count at least $`dk/64`$. A union bound over at most $`4^k`$ choices yields one system with at least $`dk/128`$ edges between every such pair.

Now permute the low right positions independently per edge. For any balanced coloring, at least a third of one side has one color and at least a third of the other side has the opposite color, counting bits. To see this, take the side with more red bits for red, and the other for blue. Thus on either side at least $`k/8`$ symbols have at least a fraction $`1/8`$ of the requested color. For each of the resulting $`dk/128`$ or more edges, the expected number of separated pairs in this orientation is at least $`m/64`$. The same tail estimate with total mean at least $`dkm/8192`$ and the union bound over $`4^{km}`$ colorings work since $`d/65536\gt\ln 4`$. We can take $`c_0=d/16384`$. The lexicographically first successful choices suffice. These existence arguments carry no uniform construction-time claim.

## A common distribution and many crossed words

Choose the low data bits uniformly and independently with highest data bits zero. Set every sum symbol to the exact sum of its two corresponding integers, permuting the right low bits as prescribed. There is room for the carry. This distribution $`\mu_*`$ has $`P=1`$ identically and is independent of the target. Write $`w,w'`$ for two independent samples.

On **any** proposed binary tree, for each block descend by larger count of its low data bits until first at or below two thirds of its total. The edge above that subtree splits the low bits of the block with both sides at least a third. Remove all chosen edges, at most $N$, counting duplicates once. Every pair separated by its own chosen edge now lies in distinct components. A two-coloring of the components separates at least half of all the counted pairs, by independent random coloring and averaging. Fix it and write $`w=(x,y)`$ for the corresponding two sets of physical bits. Sum bits are colored by this same partition, without any assumption that a symbol stays together.

Among at least $`c_0Nkm/2`$ separated pairs, exactly one endpoint differs in color from the corresponding sum bit for each. At least $`c_0Nkm/4`$ such mismatches have a common orientation, say data from $x$ and sum from $y$. Exchange color names if needed. Use the crossed word $`(x,y')`$.

Call a block failed if some supplied sum in the crossed word is incorrect. Fix a proposed set of at most $`\gamma N`$ failed blocks, where $`\gamma=c_0/(8d)`$. Outside those blocks at least $`c_0Nkm/8`$ mismatches remain since one block has at most $dkm$ bit pairs. Select edges with disjoint data endpoints retaining at least a $`1/(2d)`$ fraction of this weight, by repeatedly taking a heaviest edge and removing all edges incident to its endpoints. This works with parallel edges.

At each selected edge keep just the mismatches involving the more frequent of its two data endpoints. Thus at least $`c_0Nkm/(32d)`$ independent fair bits of $w$ have been selected. Condition on all of $`w'`$ and all other **data** bits of $w$. At each selected edge one summand is now fixed. In the other summand only the selected positions can vary, after the specified permutation. At those positions the required bits of the sum come from $`w'`$ and are fixed. There is at most one choice of the free positions giving these bits. The lowest differing input bit would change the sum at that position, since all lower positions and the other summand agree. The argument permits carries through arbitrarily many positions. Other sum bits inherited from $w$ need not be fixed. We simply discard their constraints.

The probability of satisfying even these selected requirements is at most $`2^{-c_0Nkm/(32d)}`$. Union over at most $`2^N`$ sets of failed blocks. Since $`Nkm=\Theta(n)`$ and $`N=o(n)`$, the probability of at most $`\gamma N`$ failures is $`\exp(-\Omega(n))`$. Every failure costs at least $`2^{-2M}`$ in its block's $`S_b`$. Also $`P\le1`$ everywhere. Therefore, except with that exponentially small probability,

```math
P(x,y')P(x',y)\le \exp(-\gamma N\epsilon 2^{-2M})
\le \exp(-16\sqrt n). \qquad (12)
```

Indeed $`N\epsilon 2^{-2M}=n^{11/16}/((d+2)kM)`$ with a subpolynomial denominator. The constants are uniform in the partition selected by this procedure.

## Arbitrary trees for separate estimates

Let $`F_j`$ be signed scalar trees, each with at most $D$ states per edge on a tree of its choice, and at most $A$ nonzero computations per word. As in [the parse convention](../cr-growing-bond/exchange.md#cuts-for-separately-redesigned-terms), smooth structured circuits with $`D-1`$ edges are covered. The hypothesis for $J$ scalars and $`\nu\in\{1,1/2\}`$ is

```math
e^{-\sqrt n}P^\nu\le \max_{1\le j\le J}|F_j|\le e^{\sqrt n}P^\nu,
\qquad \ln J\le\sqrt n/2 . \qquad (13)
```

In particular polynomial sums of nonnegative estimates at constant multiplicative error, or sums of polynomially many squares at that accuracy, satisfy the max test with the corresponding $`\nu`$.

Some one scalar $F$ reaches the lower threshold on a set of $`\mu_*`$-mass at least $`1/J`$. Take the partition for **that** scalar. Conditioning both words to be in this set increases the exceptional probability in (12) by at most $`J^2`$. A union bound over all pairs in $`\lfloor e^{cn}\rfloor`$ independent conditional samples, with $`c\gt0`$ sufficiently small, gives that many words $`(x_i,y_i)`$ with (12) between every two distinct indices. In particular no row or column repeats. This step uses one distribution before seeing the scalar. A separate subcube chosen after seeing its tree would not justify the conditioning.

Write $`F_{ij}=F(x_i,y_j)`$. For $`i\ne j`$, (12) and (13) imply

```math
\left|\frac{F_{ij}F_{ji}}{F_{ii}F_{jj}}\right|
\le e^{(4-16\nu)\sqrt n}\le e^{-4\sqrt n}.
```

Take $`T=\sqrt n`$ and $`U_{ij}=(F_{ij}/F_{ii})^T`$. The entrywise product of $U$ and its transpose is strictly diagonally dominant for $`c\lt1`$. Its rank is at most the square of the rank of $U$, by pairing rank-one terms. Thus $U$ has rank $`e^{\Omega(n)}`$.

Fix the states on the at most $N$ removed edges, and sum within the resulting components. This gives at most $`D^N`$ products of a row and column function. Each nonzero product on a particular word needs at least one distinct nonzero computation. The same grouping uses the first gate entered at each removed scope for a structured circuit, since its parse visits that scope once. Therefore a monomial in the $T$-th power using more than $A$ distinct products is identically zero. Record surviving powers by up to $A$ choices of product and exponent with an empty option, obtaining

```math
e^{\Omega(n)}\le(1+TD^N)^A. \qquad (14)
```

This is the [sparse power argument](../cr-growing-bond/exchange.md#sparse-powers-and-crossed-products) at `bb504844f4f389c0259e0e1f80998c47338f0705`, using the entrywise expansion in [Alon, Lemma 2.3](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=2). For $`A=1`$, $`\ln D=\Omega(n/N)=\Omega(k\log n)`$, hence $`D=n^{\Omega(r)}`$. Since pairs of directed labels suffice to estimate the scalar, the same exponent lower bound holds on the number of labels in (4). At polynomial $D$, (14) forces $`A=\Omega(k)=\Omega(r)`$ even for signed scalar computations with unrestricted cancellation. It also requires some edge rank $`n^{\Omega(r)}`$ for the pointwise $T$-th power of the selected scalar, by factoring the power on its own tree by its edge ranks and repeating the removed-edge cut.

This rules out polynomial **direction labels** at these growing bonds. For the unrestricted target the last active-count requirement is compatible with an efficient circuit. In fact (10) has the explicit efficient compilation above. No lower bound against arbitrary common-tree square lists follows.

## Scope and replay

[Bova, Capelli, Mengel and Slivovsky, Theorem 13](https://florent.capelli.me/publi/kc_meets_cc.pdf#page=6) give the structured Boolean rectangle precedent of Pipatsrisawat and Darwiche. Here the weight is positive even on all incorrect sums, the estimate may have signed internal weights and the partitions may differ by scalar. The upper bound imports [the overlapping product result](../cr-growing-bond/overlap.md) at `46dde6e741f6ebd487f133ad9228f25d323100f9` and the direction criterion at `270ddc66b62ac5c1ba2cfe16da944bedee633a18`. In contrast to the [independent fixed-bond review](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`, bond is allowed to grow. The new obstruction is specific to the finite direction requirement and its unambiguous consequence. Priority and general proof review are open.

[Packed.lean](Packed.lean) proves uniqueness for any mix of summand and total bits with the other summand fixed, the two moment updates and the three-reading identity. Its three axiom reports give `propext`, `Classical.choice` and `Quot.sound` at trust zero. [packed.py](packed.py) checks 192 contractions using explicit uniform label summation on a 16-bit complete block with two data symbols and two sums using different permutations, plus all 50 balanced low-data cuts and 87,380 carry and mask cases through eight bits. The small block uses $`d=2`$ and $`\tau=\beta=2^{-28}`$ to test the identities. It does not test the asymptotic parameter choice. The counting, tree cuts, sampling, rank estimates and imported compilation steps are hand arguments. Replay with [the earlier setup](local.md#scope-and-replay).

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Packed.lean")
python3 -B -Werror "$ticket/packed.py"
node graph/github_math.cjs "$ticket/packed.md"
```
