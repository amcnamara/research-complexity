# Conserved products on a random bounded-degree host

The network parameter below works at degree four even when **neither** factor is common to the nonzero products at a vertex. This matters for unrestricted two-address maps. Bounds that require one common factor at each vertex can miss cancellations at a four-way junction.

For a graph $H$ put binary vectors $`p_e,q_e`$ in two common vector spaces on its edges, allowing zeros. Require

```math
\sum_{e\ni w} p_e\otimes q_e=0
\quad\text{at every vertex }w.
\qquad (2)
```

Use one summand per stub, so a loop contributes twice. Let $B(H)$ be the maximum number of marked edges with the marked $`p_e`$ independent and the marked $`q_e`$ independently so. The spaces may vary with the assignment. With $2N$ distinguishable stubs at vertices of degrees at most $`\Delta`$, $`N\ge2`$, take a uniform pairing into $N$ edges. Then

```math
\Pr[B(H)\ge b]\le
 2^{(2\Delta+6)N-\lfloor\log_2 N\rfloor b}.
\qquad (3)
```

**The choice of vectors and marks is made after seeing the pairing.** The proof extends the [histogram count for bipartite minors](https://github.com/amcnamara/research-complexity/blob/16e327aed102dd7ca5104148ef2ec255ffbd212e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/minor.md#a-count-for-a-randomly-paired-matrix-with-a-known-matching). Here the intermediate matrix may have several nonzero coefficients on one endpoint after projection.

## From a marking to an oriented selection

At $w$ take a local copy $`P_w`$ of the span of its incident $`p_e`$. Embed these copies as separate summands of $`P=\bigoplus_w P_w`$. Write $`a_s`$ for the copy of $`p_e`$ at stub $s$ of $e$. For the two stubs $s,s'$ of an edge put $`A_e=a_s+a_{s'}`$. Let the matrix with columns $`A_e`$ have rank $r$. Consider any marking of size $b$.

1. The unmarked columns span. In fact $`\sum_e A_e\otimes q_e=0`$ in the direct sum by (2). For any one marked edge take a linear functional that is one on its second factor and zero on the other marked factors. Applying it expresses this column in terms of the unmarked ones.
2. Take $r$ independent unmarked columns and add **one stub vector from each mark**, either end. This is an independent set of $r+b$ vectors. The map $`P\to\langle p_e\rangle`$ that adds the copies kills each full column and sends the marked stubs to independent vectors.
3. Choose a nonsingular minor on these vectors. In each of the $r$ full columns choose one of its two stubs, keeping nonsingularity. The determinant is the sum of the two choices at that column. [Orient.lean](Orient.lean) verifies this simultaneous selection on the transposed minor, leaving all prescribed rows unchanged.

Call these $l=r+b$ stubs primary, their mates secondary and all remaining stubs unused. The primary vectors are independent, in particular at each vertex. Within each $`P_w`$ extend them to a basis and project to their coordinates, allowing projection to dimension zero. Each secondary stub $s$ has a vector $`c_s`$ in those coordinates supported just on primary stubs at its own vertex. Index primary stubs by $`i\in[l]`$ and let $`\pi(i)`$ be the corresponding secondary stub. Projecting the selected **full** columns gives

```math
D_i=\mathbf e_i+c_{\pi(i)},\qquad
\mathrm{rank}(D)\le r,\qquad \dim\ker D^{\mathsf T}\ge b .
```

## Counting without guessing any ambient space

There are at most $`3^{2N}2^{2N\Delta}`$ patterns of stub types and local binary coefficients, including choices that cannot be realized. Fix one with equally many primary and secondary stubs. Conditional on compatibility of the pairing with these types, the bijection $`\pi`$ is uniform. All the $`c_s`$ are fixed before this bijection.

Write $`k=\lfloor\log_2 N\rfloor`$. Count $k$ ordered vectors in the left kernel by assigning $k$-bit labels $`x_i`$ to primary stubs. Give a secondary stub the sum of labels indicated by $`c_s`$. An assignment works exactly when the label brought to each primary position by the pairing is $`x_i`$. Thus for any fixed histogram of primary labels and a bijection, at most one arrangement in that histogram works. Equivalently, count the assignments of a given histogram first. For each, the probability of working is zero if the secondary histogram differs, and otherwise the reciprocal of the multinomial number of primary assignments with that histogram. Their expected count is at most one.

Consequently $`\mathbb E 2^{k\dim\ker D^{\mathsf T}}\le {l+2^k-1\choose l}\le2^{2N}`$. The same injection is covered by [DenseHistogram.total](https://github.com/amcnamara/research-complexity/blob/16e327aed102dd7ca5104148ef2ec255ffbd212e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/Histogram.lean), with recovery the identity on the received labels in this orientation. Markov's inequality and the pattern count give (3). In particular the estimate uses no assertion about a typical *fixed* binary matrix or the maximum over minors.

## One family with three simultaneous properties

For each fixed integer $`\Delta\ge3`$ and every sufficiently large $v$ with $`\Delta v`$ even, there is a simple $`\Delta`$-regular host on $v$ vertices of girth at least

```math
g=\left\lfloor\frac{\log_2 v}{8\log_2\Delta}\right\rfloor
```

with all the following properties. Here $`e_H(S)`$ counts induced edges.

* Edge expansion at least some $`\alpha_\Delta\gt0`$.
* $`B(H)=O_\Delta(v/\log_2 v)`$.
* Simultaneously for $`1\le s=|S|\le v`$, $`e_H(S)-s\le C_\Delta s/\log_2(2v/s)`$.

Here are details combining the [earlier girth conditioning](https://github.com/amcnamara/research-complexity/blob/ed83e6df6b6079c6b06f6e3d679a80d40041b8aa/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/hosts.md#ordinary-graphs-and-smaller-prescribed-girth) with the [local excess count](https://github.com/amcnamara/research-complexity/blob/10250e6b99b46f114bc4bf30da705db28543be7b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/sparse.md#a-bound-simultaneous-in-the-set-size). We work directly on pairings and require only a lower bound on girth.

**Conditioning cost.** Set $`N=\Delta v/2`$. The expected number of cycles of lengths $`1\le j\lt g`$ together is $`O_\Delta(g\Delta^g)`$. For length $j$ there are at most $`(v\Delta(\Delta-1))^j`$ choices of ordered vertices and stubs and probability at most $`(2N-2g)^{-j}`$ per consistent prescription of $j$ pairs. This covers loops and parallel pairs too. With probability at least half there are at most $`v^{1/3}`$ short cycles. Break one at $xy$ by selecting a second edge $ab$ on no short cycle with both ends at distance greater than $g$ from both $x,y$. This is possible since $`O_\Delta(g v^{1/3}+\Delta^{g+1})=o(v)`$ edges are excluded. Replace the pairs by $xa,yb$. A cycle using just one new edge would require a short path across the distance gap. One using both requires either such a path or a surviving path between $a,b$ of length at least $g-1$. This includes the case $x=y$. Hence the number of short cycles decreases. A reverse history of at most $`v^{1/3}`$ switches can be recorded with $`O_\Delta(v^{1/3}\log v)`$ bits by listing stubs. The girth event has probability at least $`2^{-o(v)}`$. Conditional on it, (3) still gives the second property with probability tending to one.

**Small shores.** Condition on the girth and then on any feasible list of at most $N/2$ prescribed stub pairs. For one more specific pair the conditional probability is at most $2/N$ for large $v$. In a completion containing the pair, switch it with an oriented unfixed edge outside the same balls. At least $N/2$ choices work. In a completion lacking that pair the inverse is determined by the current mates of its two stubs. This also proves the bound when the new pair is impossible. Thus for $`l\le N/2`$ distinct vertex pairs the probability they all occur, given girth, is at most $`(4\Delta/v)^l`$ by allowing all stub choices.

For $`s\le v/4`$ choose $`j=\lfloor A s/\log_2(v/s)\rfloor+1`$, $l=s+j$. If $`l\gt\Delta s/2`$ no such set can span $l$ edges. Otherwise $`l\le N/2`$ and the probability of any such set is at most

```math
{v\choose s}{\binom{s}{2}\choose l}(4\Delta/v)^l
\ \le\ (\mathrm e v/s)^s(2\mathrm e\Delta s/v)^{s+j}
\ \le\ [\mathrm e(2\mathrm e\Delta)^{\Delta/2}]^s(s/v)^j.
```

Take $`A=2+\log_2[\mathrm e(2\mathrm e\Delta)^{\Delta/2}]`$. The bound is at most $`2^{-s}`$ and tends to zero at each fixed $s$. Summing first a finite prefix and then the geometric tail proves the third property with probability tending to one, using $`C_\Delta=2A+2\Delta`$ to cover the logarithm change and larger sizes by degree. For $`s\le\eta v`$ with $`\eta\in(0,1/4)`$ sufficiently small in terms of $`\Delta`$ this already forces edge expansion at least $`(\Delta-2)/2`$, by $`\Delta s-2e_H(S)`$.

**Remaining shores.** For $`\eta v\le s\le v/2`$ let $p=s/v$ and let $`H_2`$ be binary entropy. Before conditioning, the probability that some such set at this size has at most $`\epsilon s`$ crossing edges is at most

```math
{v\choose s}\sum_{j\le\epsilon s}
\frac{{N\choose j}2^j {N-j\choose (\Delta s-j)/2}}{{2N\choose\Delta s}}
\ \le\ (2N+1)2^{-(N-v)H_2(p)}
   (2\mathrm e N/(\epsilon s))^{\epsilon s}.
```

Use a uniformly random placement of the shore's stubs into paired positions and omit noninteger choices. The internal pairs have at most $`2^{NH_2(p)}`$ choices by the binomial bound at size at most $Np$ out of $N$. The denominator is at least $`2^{2NH_2(p)}/(2N+1)`$ by the largest binomial probability at parameter $p$. The sum of the first two numerator factors is bounded by evaluating $`(1+2z)^N`$ at $`z=\epsilon s/(2N)`$. Choose fixed $`0\lt\epsilon\lt1`$ so small that $`\epsilon\log_2(\mathrm e\Delta/(\epsilon\eta))\lt(\Delta/2-1)H_2(\eta)/2`$. Even after summing and conditioning this tends to zero. We can take $`\alpha_\Delta=\min(\epsilon,(\Delta-2)/2)`$. All three events therefore hold together. The selected graph can be fixed before the charge and every budget.

## Checks and scope

For example the four pairs with first factors $(1,1,2,3)$ and second factors $(1,2,3,3)$, writing two-bit vectors as integers, conserve all four tensor entries. The first two tensors add to the same nonzero tensor as the last two. All are distinct. On the graph consisting of two vertices joined by these four edges both vertices have this cancellation. Edges one and three are independent in both factors. Subdividing each edge by its own vertex gives a simple example with the same marks. Thus enforcing the two common-factor types at the original star would require an extra argument.

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/orient.py` from the root. [The check](orient.py) tries all nonzero two-bit factors in this four-edge test, verifies 3,501 markings including empty ones, and finds 324 conserving stars with both factors varying, 216 with four distinct products. With three primary stubs and two-bit labels it checks all 512 secondary patterns on all six bijections. The largest mean count is exactly the 20 histograms.

The transposed determinant selection in [Orient.lean](Orient.lean) checks at Lean 4.19.0, trust zero, warnings as errors, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The printed dependencies are `propext`, `Classical.choice` and `Quot.sound`. The local-space construction, choice of the nonsingular minor, application of the histogram bound and probability estimates are hand arguments. Independent checking and priority remain open.
