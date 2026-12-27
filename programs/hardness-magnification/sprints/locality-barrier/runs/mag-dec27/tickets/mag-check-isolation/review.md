# What it costs to isolate one word after two partitions report

**CHECK · [locality](../../../../../../OBLIGATIONS.md) · both assigned statements confirmed by hand.** The two quantifiers matter.

* **Weight modulo three on both sides.** Every table $x$ satisfies $`I_A(x)\ge N/3-O(\sqrt{N(q+1)})`$ for $q$ total parts. This includes every sign pattern after translation and arbitrary overlap.
* **An arbitrary first side and weighted sums on the second.** For each fixed pair of allowed partitions and tests there is **one positive** $x$ with $`I_A(x)=\Omega(L\log_2 H)`$. Each first report has at most four values. Each second report has at most four values and factors through one sum with fixed raw-bit weights in a finite abelian group. The orders have a common constant bound. An all-input version fails even with OR on the first side, since the zero table then has a singleton fiber and degree zero.

Here $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`B=\Theta(n^4\log_2 n)`$ is integral and $`L=N/B`$. Both partitions of the raw positions are fixed, with $`O(L)`$ parts of size at most $B$ each. All reports are simultaneous without preprocessing. A positive is computed on its address within $s$ gates. Binary AND and OR, unary NOT and constants each cost one. Inputs, fanout and output designation are free. The polynomial for $`I_A(x)`$ is over $`\mathbb F_2`$ and must equal the point indicator on the **entire** answer fiber, including any nonpositive words there. Its values outside the fiber are free.

## What was reviewed

I checked the [residue argument](https://github.com/amcnamara/research-complexity/blob/16c4696e214f632a22023756ccbf34d407c033d4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/residues.md) for (1) and the [hybrid argument](https://github.com/amcnamara/research-complexity/blob/16c4696e214f632a22023756ccbf34d407c033d4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation/hybrid.md) for the assigned two-partition case of (7). The [authorization](https://github.com/amcnamara/research-complexity/blob/7b1f09bd24a51702b7add137f754a7c80570e3b7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-115444-residue.md) followed the freeze. The single default pin of `mag-oracle-isolation` at `16c4696e214f632a22023756ccbf34d407c033d4` matched both SHA-256 digests in the [review record](../../results/mag-check-isolation.json).

**Frozen test, 12:04:19 UTC on 2026-12-27**

> For residues modulo three, try to violate the coefficient on a simple bipartite incidence graph with few parallel edges, both at zero and with mixed signs. Compare disjoint zero-sum toggles with a polynomial moment or rank certificate on the whole fiber, and compute small isolation degrees by restricting squarefree monomials. For the second assertion try an arbitrary first test that isolates the all-zero word and a nonbinary group of odd order on the other side, where ordinary affine rank need not control the answer. Seek a positive base with many first-part monochromatic flat directions and test what degree loss is actually forced when group constraints are imposed together. Audit the circuit cost, quantifier on the base, and uniformity in group orders separately.

**Prior exposure at freeze**

> I checked earlier claims in this run, including parity feedback, common positive tables, and most recently the simultaneous four- and five-reader lower bounds. I know the mask and lookup construction for cheap local randomness, affine flats through most inputs of a four-valued function, and the open overlap issue when two nonlinear groups share inputs. I have seen a filename concerning overlap in an earlier default pin and index but did not review that proof. I have not seen a proof of either assigned isolation estimate.

I recorded the transform argument at 12:05:02 UTC and the smaller two-map witness at 12:05:25 UTC, before the pin at 12:07:57 UTC. The cancellation and block averaging ideas overlap with the parent. The finite rank tests, the weighted count in Lean and the alternate cost calculation provide additional checks. This was a statement-first review with earlier related exposure.

## A common test for all character rows

Translate $x$ to zero by toggling bit $i$ when $`z_i=1`$. This affine substitution and its inverse preserve the minimum binary degree. For an abelian sum, the change at position $i$ is $`(1-2x_i)z_i`$ times its weight, with the sign taken **in the integers**. In particular, the first problem gives $q$ homogeneous congruences on $`M=N`$ bits with coefficients in $`\mathbb Z/3`$.

In a characteristic-two extension, suppose a mask for the fiber of zero expands into $T$ products $`\prod_i v_{ci}^{z_i}`$ with scalar coefficients, where each $`v_{ci}`$ belongs to one multiplicative subgroup $U$ of size $d$. Multiply the expansion by a multilinear isolator of degree $D$. The result is the point mass at zero on the full cube. Weight the sum over the cube by $`\prod_i w_i^{z_i}`$ for any $`w\in U^M`$. Its value is one. A term from row $c$ and monomial support $S$ contributes, up to its coefficient,

```math
\prod_{i\in S}v_{ci}w_i\prod_{i\notin S}(1+v_{ci}w_i).
```

Consequently for each $w$ there is a row with at most $D$ coordinates satisfying $`v_{ci}w_i=1`$. Otherwise every term has a zero factor outside its support. The same $w$ tests all rows.

For a real $`0\lt r\lt1`$ give each row weight $`r^h`$ for $h$ such matches. At each $w$ the total is at least $`r^D`$. Summing over $w$ and factoring the sum for each row gives

```math
d^M r^D\le T(d-1+r)^M.
```

With $`r=e^{-t}`$, use $`\ln(1+u)\le u`$ and $`e^{-t}\le1-t+t^2/2`$ for $`t\gt0`$. Thus $`D\ge M/d-Mt/(2d)-(\ln T)/t`$. Taking $`t=\sqrt{2d\ln(2T)/M}`$ yields

```math
D\ge M/d-\sqrt{(2M/d)\ln(2T)}.
```

For each residue change $a$ use $`1+\omega^a+\omega^{2a}`$ with a primitive cube root in $`\mathbb F_4`$. It is one at residue zero and zero elsewhere. Multiplication gives $`T\le3^q`$ and $`d=3`$ regardless of dependencies. This proves the first assertion. In particular $`q=O(N/B)=o(N)`$ makes the loss sublinear. Neither positivity nor a packing of disjoint residue-preserving changes enters this bound.

## One positive for the second assertion

**First check the supply of random local words.** Suppose the first partition has at most $`CL`$ parts with $`C\ge1`$. The parts of size at least $`B/(2C)`$ together hold at least half the positions, so there are at least $`L/2`$ such parts.

1. Use a uniform random binary affine map on addresses to $`\lceil\log_2 B\rceil`$ bits. Activate the first $`\lceil\sqrt n\rceil`$ labels. Two distinct addresses have independent uniform labels, since their difference is nonzero and the offset is uniform. On any large part the active count has mean $`\Theta(\sqrt n)`$ and variance at most its mean. Chebyshev gives a count between half and twice the mean except with probability $`O(n^{-1/2})`$. Fix a map with at least $`L/3`$ such parts by expectation.
2. Independently send addresses by a second random affine map to $`j=\lceil(3/2)\log_2 n\rceil`$ bits. Within any retained part the probability of an active pair colliding is $`O(n/2^j)=O(n^{-1/2})`$. Fix this map injective on the active positions of at least $`L/4`$ parts, with injectivity required separately in each part.
3. Take independent fair bits indexed by the second map, and AND the lookup output with the active test. In each retained part the active word is uniform and its other positions are zero. Different parts can use the same labels.

Every realization is positive for large $n$. Each parity uses at most four gates per binary XOR, with constants and the affine offset paid. Computing both maps costs $`O(n\log n)`$. A comparison to the fixed threshold costs $`O(\log n)`$ gates by scanning in order of significance. OR together the label equalities for the ones of the lookup, using a paid zero if empty. With binary trees and paid complements this costs $`O(j2^j+1)`$. Including the final AND the total is $`O(n^{3/2}\log n)=o(s)`$. All random choices select a fixed circuit. No random gate is needed.

**Cross-check of the pinned lookup.** The larger table in `hybrid.md` also fits. With its $`\ell=\log_2 s`$, $`k=2^{\lfloor\log_2(H/8)\rfloor}`$, $`R=\Theta(\ell^3)`$ and $`u=\lfloor\ell-6\log_2\ell\rfloor`$, the row and column equalities cost $`O((k/R+R)\ell)=o(s)`$. The powers of two give integral $`k/R`$ eventually. Each subset OR extends a smaller one by one column, at most one gate per nonempty subset plus a shared zero. The subtotal $`\lceil R/u\rceil 2^u=O(s/\ell^4)`$ is lower order. Combining selected subsets, masking rows and combining rows costs at most $`k/u+2k/R\le(1/8+o(1))s`$. The active test and affine map add $`o(s)`$. For each fixed position the probability that its label is among the $k$ active labels and unique in its own first part is at least $`k/(2r)`$ at each position for $`2B\le r\lt4B`$ labels. This follows by subtracting all pair collision probabilities from $`k/r`$. Thus a fixed map has $`\Omega(LH)`$ hits. Since each part contributes at most $k$ and there are $`O(L)`$ parts, $`\Omega(L)`$ parts have $`\Omega(H)`$ hits. Their within-part uniqueness suffices after conditioning on the other labels for each part separately.

### Why the changes can be disjoint

On $m$ uniform active bits of a retained part let $`a=\lfloor(\log_2 m)/2\rfloor`$. Split the bits into $a$ blocks of sizes at least $`b=\lfloor m/a\rfloor`$. Any subset of density $`\rho\ge1/8`$ contains a box with two distinct choices in each block, for large $m$.

Indeed start with one independent uniform choice per block and duplicate the blocks one at a time. At each step condition on all other blocks. If the conditional probability of keeping all the corners in the set is $p$, requiring success also for the second independent choice gives $`p^2`$. Since $`\mathbb E[p^2]\ge(\mathbb E p)^2`$, the new probability is at least the square of the previous one. After all duplications the probability is at least $`\rho^{2^a}\ge2^{-3\sqrt m}`$. The probability of any repeated pair is at most $`a2^{-b}=o(2^{-3\sqrt m})`$. A nondegenerate box therefore exists.

For each first-report color, the words of that color lying on no monochromatic box have density below $`1/8`$, or the preceding argument applied to those very words contradicts their definition. Summing over at most four colors, at least half the words admit a box through them. Choosing between each block's two words flips a fixed nonempty subset of that block. This verifies the required disjoint supports by a direct count. In the pinned intersection proof the same scale works since $`b/\sqrt m\to\infty`$, so the zero shift can be discarded at every step.

By linearity of expectation one realization of the cheap lookup works on at least $`L/8`$ parts. Fix that positive $x$. The first parts are disjoint. Their boxes through $x$ give disjoint nonempty supports $`P_1,\dots,P_M`$ with $`M=\Omega(L\log n)=\Omega(L\log_2 H)`$. Toggle the raw positions of $`P_j`$ with bit $`z_j`$, holding everything else fixed. These choices give an injective affine map $`y(z)`$ with $`y(0)=x`$ and unchanged first answers. Shared lookup labels impose no constraint on the other words of the fiber.

### Imposing all second answers

For second part $g$ extend weights by zero off the part. Its sum changes by

```math
\sum_{j=1}^M z_j\sum_{i\in P_j}(1-2x_i)w_{gi}.
```

Disjointness is essential to this calculation. A position driven by two toggles could involve $`z_1+z_2-2z_1z_2`$, whose cross term survives modulo three. Require all these changes to be zero in their groups. This can only shrink the parameter set needed for the proof. Any original isolator composed with $y$ isolates zero there, since $y$ is injective and all answers agree with those at $x$. Its binary degree cannot increase.

Let $Q$ be the number of second parts and $K$ the common order bound. Split each group into cyclic prime-power components. For order $`2^h`$ take nonnegative coefficient representatives $`b_j\lt2^h`$. At Boolean inputs the polynomial

```math
\prod_j \left(1+z_j((1+t)^{b_j}-1)\right)
=(1+t)^{\sum_j b_j z_j}
```

has coefficient at $`t^{2^i}`$ equal to bit $i$ of the integer exponent in characteristic two, by factoring into binary powers. The coefficient has degree at most $`2^i`$ as each selected variable costs at least one power of $t$. Multiplying one plus each of the first $h$ bit polynomials enforces zero modulo $`2^h`$ at cost at most $`2^h-1`$. The total cost is $`O_K(Q)`$.

Multiply the restricted isolator by these even-component masks. It now isolates on the odd-component fiber. Let $d$ be the least common multiple of the odd integers through $K$, including one. In a splitting field of characteristic two the $d$ roots of unity of order dividing $d$ are distinct. Each odd cyclic equation of order $e$ uses the sum of the $e$ characters, which equals one at zero and zero elsewhere. Their products give $`T\le K^Q`$ rows in this same alphabet. The weighted count gives

```math
I_A(x)\ge M/d-O_K\big(\sqrt{M(Q+1)}+Q\big)=\Omega(L\log_2 H).
```

Indeed $`Q=O(L)=o(M)`$ and $d$ is fixed. With only groups of power-of-two order the odd mask is the constant one and the direct degree requirement before subtracting mask cost is $M$. A bound on output alphabet alone would give no fixed $d$ or even-mask cost.

## Reproducible checks and their limits

[The finite probe](probe.py) groups every Boolean word by the complete answer tuple. At degree $D$ it tests whether each point vector is in the binary row span of squarefree monomials of degrees through $D$ on that fiber. For residues it also packs disjoint changes by dynamic programming on their union. Such changes combine, so the restriction to their parameter cube forces degree at least the packing number. The script checks this inequality and the necessary count $`3^{q-1}\sum_{h=0}^D\binom{M}{h}2^{M-h}\ge3^M`$. One equation is redundant since the two total weights agree. For each row, choosing the matching coordinates and one of the other two values elsewhere gives the displayed sum.

| Residue control | Number of fibers | Degree at zero | Words with degree above packing |
| --- | ---: | ---: | ---: |
| Two identical parts of size nine, one per side | 3 | 3 | 0 of 512 |
| $`K_{3,3}`$ | 229 | 1 | 12 of 512 |
| $`K_{3,4}`$ | 723 | 1 | 600 of 4096 |
| $`K_{4,4}`$ | 2187 | 2 | 22002 of 65536 |

In the graphs each edge is a bit and each vertex reports on its incident edges. On $`K_{3,3}`$ all residues one give the six permutation matrices. From any one, a change removes at least two of its three ones, so two disjoint changes cannot fit. Each coordinate occurs twice in the six matrices, hence every affine polynomial sums to zero on them in characteristic two. The point indicator sums to one. Two specified ones isolate a permutation, proving degree two. At zero the only other word is all ones. Also on this graph, with row ORs and alternating signed column weights, both residues modulo three and residues modulo six coarsened by reduction of the representative modulo four give degree zero at zero. These are finite controls on auxiliary cubes. The asymptotic positive witness comes from the proof above.

[The Lean check](Transform.lean) proves the monomial factorization, vanishing and the common test-vector constraint (`Isolation.cover`). `Isolation.fiber_cover` derives the constraint from an indicator expansion and an isolator specified only on the fiber. `Isolation.tilt` proves the counting inequality given the constraint and the uniform single-coordinate sum, here $`d-1+r`$. Each of the three printed axiom lists contains only `propext`, `Classical.choice` and `Quot.sound`. The character and digit expansions, analytic optimization, density argument, witness, substitutions and asymptotic deductions remain hand proofs.

Replay from the repository root with the checkout's Lean 4.19.0 toolchain and sibling mathlib build.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-isolation
python3 -B "$dir/probe.py"
file="$PWD/$dir/Transform.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

## What earlier results supply

[Hansen, Section 3.1, Lemma 6 and Proposition 7](https://www.cs.au.dk/~arnsfelt/Papers/depthreduction.pdf#page=5) records finite-field Fourier expansions for modular gates. The expansion above retains a low-degree polynomial multiplier without charging for its monomial count. [Grolmusz and Tardos, ECCC TR98-036, Lemmas 7 and 11](https://eccc.weizmann.ac.il/report/1998/036/download/#page=7) give a prime-power polynomial representation and a random clustering bound for sums of terms seeing a bounded number of modular forms and a fraction of the raw bits.

There is a qualitative deduction from their Lemma 11. After translation and the even mask, suppose along a subsequence the degree were $`o(M)`$ with $`Q=o(M)`$. The polynomial would have $`2^{o(M)}`$ squarefree terms by the binomial sum bound. Expand the odd mask as above with $`2^{o(M)}`$ rows. Each row depends on just one linear form modulo the common odd $d$, since each entry is a power of one primitive root. Apply a binary linear functional on the finite extension taking one to one. The resulting XOR expresses the point mass as $`2^{o(M)}`$ terms, each reading one modular form and at most half the bits. Fix fewer than $`2d`$ coordinates to zero to leave a multiple of $`2d`$ bits. The same fraction bound still holds eventually. For $`d\gt1`$, Lemma 11 with prime two and one form gives a grouping into blocks of size $d$ whose identified function has binary degree below the number of blocks. But the point mass at zero retains full degree under every such grouping. This contradiction gives a linear lower bound after switching. The deduction supplies neither the coefficient $`1/3`$ nor the common cheap witness. For $`d=1`$ full degree is immediate.

For the box count see [Wigderson, Theorem 1, Lemma 2 and the product-space remark](https://ywigderson.math.ethz.ch/math/static/HypergraphSidorenko.pdf#page=2). The repeated conditional squaring above also tracks the collision error when the number of blocks grows. [Pago, ICALP 2026, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.187/LIPIcs.ICALP.2026.187.html) concerns size under syntactic symmetry, absent from the present tests.

**Coverage.** Searches used point isolation, modular degree and monochromatic subspaces. The program index located the parent and earlier five-reader work. Public semantic matches were leads only. The historical local shard fell back to lexical matching. Academic searches used S2AG CS dated 2026-11-10 (CS citations from 2020 on), Crossref to arXiv from 2026-07 and arXiv metadata through 2026-12-25. An abstract search hit a temporary storage limit. Title and author searches recovered the [FOCS record](https://doi.org/10.1109/SFCS.1998.743459) and [Hansen's conference record](https://doi.org/10.1007/978-3-642-03351-3_13). Both-direction lookups under those identifiers and [Pago's preprint](https://arxiv.org/abs/2604.04760) yielded citing leads. The [journal](https://doi.org/10.1137/S0097539798340850), [seminar](https://doi.org/10.4230/DagSemProc.08381.4) and [ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2026.187) identifiers lacked resolved local citation records. Lemma numbering follows the linked PDFs. Edition coverage is incomplete and priority is unresolved.

**Boundary for locality.** For two arbitrary overlapping nonlinear partitions, preserving all first colors supplies no bounded-order description of the remaining reports on the switches. A next test for this method would be to bound the isolation degree on the resulting switch cube for a second arbitrary four-coloring of each part. The verdict covers only the two assigned isolation statements. It excludes the more general exceptional-set model, sharpness, adaptive observations, decision and ordinary gate lower bounds.
