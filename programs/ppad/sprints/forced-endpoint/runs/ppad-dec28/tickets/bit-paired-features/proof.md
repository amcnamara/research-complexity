# Paired observations before choosing a tree

**TENSOR · bit-paired-features · sharing · candidate.** The rank obstruction survives adaptive XORs of arbitrary functions of pairs of printed records. The pairs may overlap, change with the transcript and repeat. For the [fixed wiring](../bit-common-trees/fixed.md#a-family-with-every-assignment-promised) of the earlier ticket, every exact representation of maximum question depth $t$ has a transcript requiring

```math
\log_2 D+4t\ \ge\ (2k-1)/3,\qquad k\ge r/12.
```

Here $r$ counts the independent data sites, $k$ is a matching size at the chosen cut, and $D$ is the largest bond on the transcript. The proof gives a stronger bound below with separate charges for disjoint pairs, overlap and total pair count. In particular every Boolean completion needs exponential width at sublinear depth in $r$.

## Costs and timing

Fix $K=2$. Use [the earlier encoding](../bit-common-trees/matching.md#model-and-bound) at `f90992fdf5beb8fc6144fab6c1637ee5170cade1`. A record is one output coordinate, with two sorted input names of $`\lceil\log_2 m\rceil`$ bits each, followed by four truth bits, allowing ignored inputs. Its length is $`q=2\lceil\log_2 m\rceil+4`$. All successor records precede all predecessor records, so $`N=2mq`$.

Allow a deterministic nonuniform representation to know all wiring. At step $j$ the wiring and previous answers determine $`p_j`$ pairs of records and an arbitrary Boolean function per pair. It receives just the XOR of those function values. Charge every occurrence, including both uses of a repeated record. Disjoint pairs within one question give $`p_j\le m`$, while disjointness over the whole path gives $`\sum_j p_j\le m`$. Overlap has no such cap. Repeated functions of the same two records can be combined by XOR. Unary functions can ignore one argument. There is no randomness or error.

A path of length $`\ell\le t`$ may select its own full binary tree and tensors, including a new ordering of all $N$ raw positions, once each. At a reached leaf the scalar output over $`\mathbb F_2`$ must be right on **all** promised inputs reaching it. Other values there are free. A sum of networks may use a common tree at the leaf, with $D$ the maximum over edges of the sum of bond dimensions. Contracting each side separately gives matrix rank at most $D$ on that cut, even with cancellations. We do not allow extra joint features as inputs of the leaf.

For fixed wiring a feature can be stored by two addresses and a table on eight bits. An explicit internal node therefore needs $`O(1+p_j(\log m+256))`$ bits for its tests in a tree encoding with list delimiters. A direct table on both entire records instead takes $`2^{2q}`$ bits per summand. The aggregation takes at most $`p_j`$ binary XORs. There can be $`2^t`$ leaves. One dense network of width $D$ costs $`O(ND^3)`$ field bits plus $`O(N\log(ND))`$ for its labelled tree and dimensions. The lower bound grants all storage and nonuniform choices for free.

## The promised family

For clarity, the following uses only the construction from [the preceding ticket](../bit-common-trees/fixed.md) at the revision above. Its length paragraph at lines 13–25 accidentally repeats the introduction. The intended condition for padding is $`49r+2\le m`$. Choose the largest positive multiple of twelve $r$ satisfying it for large prescribed $m$. We restate the argument here.

Choose a simple graph $H$ on $r$ sites, with $`b\le24r`$ edges, having an edge between every two disjoint sets of $`r/4`$ sites each. Join each vertex to its image under 24 independent uniform permutations, erasing loops and repetitions. For a fixed pair of sets the probability of missing is at most $`(3/4)^{6r}\le e^{-3r/2}`$, by sampling without replacement. There are at most $`3^r`$ pairs, so such a graph exists. Fix one before seeing any representation. This is an existence argument with no efficiency assumption on graph selection.

Take two tag bits and registers $`(u,c,h)`$ of lengths $`r,b,b`$. The successor tags on 00, 01, 10, 11 are respectively 01, 10, 00, 00 and predecessor tags are 00, 00, 01, 00. Successor data bit $i$ has the tag table $`(0,x_i,1,0)`$. Successor checks are zero and feedback at edge $e$ is $`c_e\land\neg h_e`$. Predecessor payload is $`(0,G(u),h)`$ with $`G_e(u)=g_e(u_i,u_j)`$ for $`e=ij`$ and $`g_e(0,0)=0`$. This uses $`2+r+2b\le49r+2`$ bits. Any extra coordinates are ignored and output zero in both maps, isolating all nonzero padding. Wiring stays fixed. Each $`x_i`$ is one raw truth bit and each test has three independently available truth bits.

The source has predecessor itself and points to the blank tag-01 vertex. Mutual tag transitions can only be 00 to 01 and 01 to 10. A mutual tail must recover $`u=0`$ and satisfy $`h_e=c_e\land\neg h_e`$, forcing every check and feedback bit to zero. Thus only the known source and possibly that same blank tag-01 vertex have edges out. The second edge exists exactly when $`G(x)=0`$ and leads to tag 10. There is exactly one other endpoint, whose first bit is $`[G(x)=0]`$. This accounts for every vertex. See also [the previous Lean edge check](../bit-common-trees/Fixed.lean).

## Choose the matching after reaching a leaf

Specialize $`g_e(a,b)=z_e(a\oplus b)`$. Each mask $`z_e`$ occurs twice in **one** record. Every record is now constant or depends on one binary parameter. Follow the transcript of $`x=z=0`$, including any early stop. Its leaf and tree are fixed. Mark only the $r$ data positions and descend toward a heavier child until its count first falls to at most $`2r/3`$. Both sides of this edge have at least $`r/3`$ marks. A maximal crossing matching has size $`k\ge r/12`$, since a smaller one would leave two unmatched sets of size at least $`r/4`$ with no edge between them.

Set all unmatched data and all other masks to zero. Write $u,v$ for row and column data in matched order and $z$ for the remaining mask. The colour is one exactly when $u,v$ agree where $z$ is one. This is always promised. By fixing $z$ we fix both printed occurrences on their actual sides, giving a genuine product set of rows and columns.

Each pair function on this restriction is a polynomial of degree at most two over $`\mathbb F_2`$. This follows from its four values on its at most two free parameters. Let $`Q_j`$ be the XOR at node $j$ of the selected path, shifted by its answer there. Then

```math
P(z,u,v)=\prod_{j=1}^{\ell}(1+Q_j(z,u,v))
```

is the indicator of that transcript. Satisfying those equations reproduces the path inductively, even when other paths use entirely different questions. We have $`P(0,0,0)=1`$ and degree at most $`2\ell`$, regardless of overlap. Multilinearization never raises degree.

## Retain a large diagonal without a rectangle

Choose a mask $z$ of maximum weight admitting a word $w$ with $`P(z,w,w)=1`$. Use a $k$-bit parameter $y$. At every active site, keep the mask on and add $`y_i`$ to both copies of $`w_i`$. At every inactive site, keep both data bits fixed and change that mask bit to $`y_i`$. Call the resulting transcript indicator $`f(y)`$. This affine substitution gives $`f(0)=1`$ and degree at most $`2\ell`$.

A nonzero polynomial of degree at most $d$ on the binary $k$-cube has support at least $`2^{k-d}`$. A nonconstant function has a nonzero difference with a translate. This difference has degree at most $`d-1`$ by cancellation of the highest terms and at most twice the original support. Induct down to constants. This is the binary minimum-weight argument, also a case of [Alon–Füredi as stated by Bishnoi et al., Theorem 1.1](https://arxiv.org/pdf/1508.06020v2#page=3).

By maximality of $z$, every $y$ with $`f(y)=1`$ vanishes at all inactive sites. All these words therefore use **one and the same** mask. Their distinct common words $`w+y`$ are distinguished on active coordinates. Denote this set by $S$. We have

```math
|S|\ge 2^{k-2\ell}.
```

This support estimate alone is sharp. Ask the OR on each of $`\ell`$ disjoint pairs of mask records, one pair per answer, with $`2\ell\le k`$. Along the zero path those $`2\ell`$ controls must stay off. The construction retains exactly the variations on the remaining sites.

Write $`P_z`$ for the fixed-mask indicator matrix and $`R_z`$ for the chosen leaf's output on these inputs. On $`S\times S`$ the entrywise product $`P_z\circ R_z`$ is the identity. Its diagonal is reached and correct. At unequal words the leaf either must output zero or the indicator is zero. Thus no off-path output, even on another promised input, has been charged to this leaf. Expanding products of rank-one terms gives

```math
2^{k-2\ell}\le |S|\le D\,\mathop{\mathrm{rank}} P_z.
```

## Price the pair interactions

At this mask let $`B_j`$ be the binary coefficient matrix of row-column products in $`Q_j`$. Set $`\rho_j=\mathop{\mathrm{rank}} B_j`$. Let $c$ be the size of a smallest set of data positions meeting every nonzero row-column interaction across the path. Let $`V(a,d)=\sum_{i=0}^{d}\binom{a}{i}`$ with out-of-range binomials zero. The three bounds hold simultaneously.

```math
2^k\le 4^\ell D\min\left\{
V(k+1,\ell),\quad\prod_{j=1}^{\ell}(2+\rho_j),\quad 2^{\ell+c}
\right\}.
```

1. **Degree.** Group the multilinear monomials of $`P_z`$ by their row part if its degree is at most $`\ell`$. All remaining terms have column degree strictly less than $`\ell`$ and can be grouped by that part. Each group is rank at most one. The count is $`V(k,\ell)+V(k,\ell-1)=V(k+1,\ell)`$, using zero for a negative cutoff. This uses the monomial grouping of [Croot, Lev and Pach, Lemma 1](https://arxiv.org/pdf/1605.01506v2#page=2) and [Dvir and Edelman, Lemma 2.1](https://theoryofcomputing.org/articles/v015a008/v015a008.pdf#page=4). Here the polynomial can depend separately on the two words.
2. **Per answer.** Each factor is a row function plus a column function plus $`u^\top B_j v`$, so its rank is at most $`2+\rho_j`$. Multiply the bounds entrywise. With disjoint summands in a question, $`\rho_j`$ equals the number of genuinely bilinear crossing terms, since they occupy distinct rows and columns. With overlap it is at most $`p_j`$, and at most the smaller number of distinct rows or columns touched. A star has rank at most one regardless of its length. Repeated coefficients can cancel. At total cost $`p=\sum_j p_j`$ the product is at most $`(2+p/\ell)^\ell`$ for positive $`\ell`$.
3. **Across answers.** Fix the $c$ covering positions. Every factor now separates as a sum of a row and column function, so the product has rank at most $`2^\ell`$. Extend that block by zero outside the fixed values, which only multiplies by row and column indicators. Sum over the $`2^c`$ settings. This prices reuse of the same positions across different answers.

As $`V(k+1,\ell)\le4^\ell(5/4)^{k+1}`$ by the binomial theorem and $`(5/4)^3\lt2`$, the displayed opening bound follows. For fixed $K=2$ we have $`r=\Theta(m)=\Theta(N/\log N)`$. All $`t=o(r)`$ therefore leave $`D=2^{\Omega(N/\log N)}`$ on some path. The lower bound still holds if exact answers are required only on this fixed family.

Conversely, on the whole subcube with arbitrary $`g_e(0,0)=0`$, ask for each $`x_i`$ once using a distinct second record ignored by the question. Even global disjointness is possible since $`2m\ge2r`$. At a leaf each test selects one fixed truth bit, so the answer is the product of unary complements, with bond one. The depth is $r$ with $r$ summands per path. Explicit storage for this construction can reach $`O(2^r N)`$ bits using one fixed tree and a separate array of unary entries per path. This matches the order of depth necessary for subexponential bond on this restricted family. The same family has ordinary Boolean formulas of size $`O(r+b)`$ by direct substitution of each two-input table. A transfer from arbitrary full-domain separators still requires a separate cost bound.

## Verification and attribution

[Mask.lean](Mask.lean) proves the support bound by additive differences, the heaviest-mask argument, closure under products, the degree split into the two sets of monomials, and the factored leaf inequality `pairedCost`. It counts slots by cardinalities of subsets of size at most $t$ or strictly less than $t$. Their binomial count, the graph and cut extraction, conversion from features to quadratic indicators, tensor contraction and the other two charges are hand arguments. Use Lean 4.19.0 with sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-features
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Mask.lean")
python3 -B "$ticket/check.py"
```

Axiom reports contained only `propext`, `Classical.choice` and `Quot.sound`. [The finite replay](check.py) checked 2,880 disjoint pair configurations, 768 bilinear paths, 60 seeded paths with overlap and four examples attaining the support loss, allowing arbitrary off-path entries. These are internal checks.

I authored the earlier single-record result. Before comparisons I predicted a cost of order $`t\log(1+r/t)`$ in the rank exponent and possible loss of a large rectangle. The new step is to vary masks and common data together, then use the transcript indicator to remove the need for that rectangle. The polynomial weight and monomial grouping tools have the prior sources above. Bibliographic priority for this application is open.
