# Smaller fixed layouts preserve the same signed triangles

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**Result.** Fix locality two. For every fixed $`\delta\gt0`$ there are polynomial-time uniform, constant-depth AND, OR, NOT labelling circuits with $`O_\delta(m^{1+\delta})`$ wires, including all gates' inputs with multiplicity. The depth depends on $`\delta`$. The complete specialized print has $`O_\delta(m^{1+\delta}\log(m+1))`$ bits. One can take $`\delta=1/2`$ for a particular subquadratic bound. The only varying bits are one literal slot for each original input bit. Gate sharing and unrestricted fan-out are allowed.

This gives exactly the [previous label at every vertex](../bit-shallow-labels/layout.md), using the same grid, tile addresses and two output bits. It needs no new witness coordinates. For every source-valid instance, including mixed instances, the [signed bijection](../bit-simplex/geometry.md) therefore holds unchanged. The comparison is a pointwise reduction to those two candidate proofs. Parent revisions are `fc7fbee0eed0741af8fab4080cbd5aa20e458783` and `64e8ee8daecb756571a0202b1e0dd341d5f2e679` respectively. No recognition of the promise, restrictions on disconnected components or query oracle is used.

For every fixed $`0\lt\sigma\lt1`$, choosing the layout depth appropriately forces $`\Omega(B^{2-\sigma})`$ occurrences of live name bits in any formula deciding the half of the unique full triangle, where $B$ is the **entire** new print length. At the parent layout's print length the same argument gave a linear bound. The quantifier over $`\sigma`$ permits a different layout family for each exponent.

## The four map evaluations

Write $`h=\max(1,\lceil\log_2 m\rceil)`$. There are $2m$ rows, each with two $h$-bit names followed by four table bits, exactly as in the parent. A name has low bit first and indexes the vertex from its most significant bit. The first selected digit is the low bit of the table index. Let $`N_{\rm in}=2m(2h+4)`$. This length determines $m$. Use one input slot with one outgoing edge to a double negation for every bit, even if the table ignores a name. All branching is after that buffer. No specialized address, routing choice, gate type or control signal is supplied in the fixed part.

Apply the [simultaneous read lemma](routing.md) to each of the two batches of $m$ consecutive names for one map. For input word $z$ the data are its $m$ bits in name order. The $2m$ read results feed $m$ ordinary table evaluations, each with four AND terms and an OR, costing $O(m)$ additional wires. A malformed binary name reads the zero padding. There is no assumption of distinct destinations or of consistent successor and predecessor proposals. In particular a name ignored in one table can be used in another.

For column $i$ and row $j$ of the grid first form $`S(j),P(i)`$ in parallel and then $`P(S(j)),S(P(i))`$ in parallel. These are **eight** batches, with separate wire charges in both rounds even though the same name slots can feed both. Apply the parent mutuality equalities and signed cuts to these words. A failed mutuality suppresses the corresponding lane exactly as before. Multiple requests for one data bit return to their own ports. For example, in a batch asking for just one position there is only one requested row and it can occupy many chunks. A permutation addresses every row, but the algorithm and number of circuits are identical. All first-stage guesses and empty second-stage calls are included in the lemma.

## The remaining coordinate cost

The selectors were only one quadratic term in the earlier circuit. The carry and order tests need to change as well. To get all exclusive prefixes of an associative AND on $l$ bits, divide into consecutive groups of at most $r$ bits. Make all whole-group values. Recursively compute their exclusive prefixes. At each original position AND its group's prefix with all earlier bits **in that group**. Use the empty identity, and stop at one group with direct prefix gates. This takes $`O(rl)`$ wires by summing the geometrically shrinking lengths and depth $`O(1+\log_r l)`$. The same construction works in reverse for suffixes.

Let $`M=2^m`$, $a=24M$ and $L=64M$. Coordinates have $m+7$ bits each. To subtract a fixed $c$ from $w$, every set position $s$ of $c$ contributes to the borrow at $t\gt s$ exactly when $`w_s=0`$ and $`w_u=c_u`$ for all $s\lt u\lt t$. This follows by considering the highest difference of the lower parts. One prefix bank on positions after $s$ produces all these conjunctions. Combine by OR and use the usual difference digit. The two constants $a,1$ together have only three set positions. For comparison, compute all equal higher-bit suffixes, combine with the current differing bits, and OR. This covers the base change, route cuts and both row and column comparisons. Whole-word equalities themselves take linear wires.

Use the radix $`r=2^{\lceil(\log_2 m)/d\rceil}`$ with $`d\ge\max(8,5/\delta)`$, taking at least two. The constant number of prefix and suffix banks therefore costs $`O_d(m^{1+1/d})`$ wires in constant depth. Rectangle, seam and base overrides, the fixed table for the $27$ tile words and all other gates are inherited without change. No full triangle is introduced at an unused column or at a four-port junction since even the labels at these vertices are unchanged.

On the triangular grid $`x,y\ge0,\ x+y\le L`$ read the minimum horizontal coordinate $X$ of any full triangle. The vertex is $`\lfloor(X-a)/16\rfloor`$ and its colour is the literal half $`[X\ge L/2]`$. With counterclockwise orientation, positive cyclic order of $0,1,2$ denotes a sink and negative order denotes a source. There is one triangle per genuine endpoint other than zero, including in every disconnected component, and none for isolated vertices, loops or internal vertices.

## An explicit choice of the fixed wiring

The [sparse packing proof](routing.md) uses Guruswami, Umans and Vadhan (GUV), [CCC 2007, Theorem 1.1](https://people.seas.harvard.edu/~salil/research/PVcondenser-ccc.pdf#page=2). The same statement is [JACM 2009, Theorem 1.3](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=3). To make constants and circuit generation unambiguous, [expander.py](expander.py) gives an alternative explicit parameter choice directly from [CCC 2007, equation (1) and Theorem 3.2](https://people.seas.harvard.edu/~salil/research/PVcondenser-ccc.pdf#page=6). This is the same published input in its concrete form. Its use is restricted to the combinatorial graph of wires.

For this paragraph let $`N=r^d`$ denote the padded length of a read batch. Put $`u=16d^2`$. Round $`N^{1/u},N^{1/u^2}`$ **up** to powers of two $H,s$ respectively. Take the first prime $`p\ge8u^2Hs`$, at most $`16u^2Hs`$ by Bertrand's postulate. For input length $l\le N^2$ and cap $k\le l$ in a packing call use

```math
a_0=\max(2,\lceil\log_p l\rceil),\qquad
b_0=\lceil\log_H(\max(2,k))\rceil.
```

Both are at most $2u$. For $l=1$ use a single direct edge. Otherwise represent a left index by the coefficients of a polynomial $f$ of degree less than $`a_0`$ over the field of $p$ elements. Fix a monic irreducible polynomial $E$ of degree $`a_0`$. A right vertex is the tuple of $y$ and the $`b_0`$ evaluations at $y$ of the polynomials $`f^{H^i}\bmod E`$, $`0\le i\lt b_0`$. Run over all $p$ choices of $y$. Restricting the left set to the first $l$ indices retains the theorem's expansion. For every set of size at most $`H^{b_0}`$ the number of neighbours per member of the set, in aggregate, is at least

```math
p-(a_0-1)(H-1)b_0\ \ge\ p(1-1/(2s)).
```

Thus each isolation round reduces the remaining mass by a factor at most $1/s$ on valid caps. After $`T=3u^2`$ rounds at most $`N^2s^{-T}\le N^{-1}`$ marks remain, hence none. This is a constant number of rounds for fixed $d$.

Right cells per round number $`p^{b_0+1}`$. Since $`k\ge H^{b_0-1}`$ even for $k=1$, use the common padding

```math
\lambda=T\left\lceil p^{2u+1}/H^{2u-1}\right\rceil
=O_d(N^{5/u}).
```

Indeed the ratio increases with $`b_0`$, and $`H^2s^{2u+1}=O_d(N^{4/u+1/u^2})`$. Also $`p^2`$ and $`p\log(2lp)`$ fit within $`O_d(N^{5/u})`$. This meets the wire and output overhead $`O_d(N^{1/d^2})`$ used in the proof. The condition $`\lambda r^2\le N^2`$ for a second packing holds eventually. For the finite initial segment with $`\log_2 N\lt u`$ or the condition failing, use one direct selector layer and the ordinary prefix construction with radix at least $m$. Its depth is constant and the fixed initial segment only changes the size constant.

The compiler can enumerate primes by trial division and choose $E$ by testing the monic candidates against monic factors through half their degree. Such polynomials exist over finite fields. The number of candidates $`p^{a_0}`$ is at most $`\max(p^2,pl)`$, hence polynomial. The same holds for computing and listing all neighbours. All such arithmetic is done **once per length**. None of it consumes a bit of the supplied instance. The depth and crossover length resulting from this explicit choice are very large. The finite tests below do not measure an asymptotic speed advantage.

## If depth may grow

A separate elementary construction has $`O(mh^3)`$ wires and depth $`O(h^2\log(h+1))`$. Pad to a power of two and sort the data and request records together by address, breaking ties with the unique data record first. Supply a zero data record at each unused name. Retain swap controls. A parallel prefix scan propagates the most recent data bit. Each contiguous block summarizes whether it has a data record and, if so, the last such bit. Concatenation takes the right summary if present, otherwise the left, so the scan is associative. Every request now carries its answer. Undo the swaps on these answer bits in reverse order. Equal keys among the requests are harmless since all get the same answer and the inverse uses the actual switch settings.

Use [Batcher, 1968](https://doi.org/10.1145/1468075.1468121), [bitonic sorters, pp. 309–310 and Appendix B](https://scispace.com/pdf/sorting-networks-and-their-applications-1rtii9aveu.pdf#page=3). For power-of-two lengths a bitonic merge takes one parallel layer of opposite comparisons followed by the two half merges. Sorting the halves in opposite orders supplies the bitonic input. This gives $`O(h^2)`$ layers of $O(m)$ comparators. Compare keys by a balanced reduction of pairs (equal, less), with the higher unequal part deciding. The reduction has linear work and logarithmic depth in the key width. Swap every bit using the one decision. Thus each comparator uses $O(h)$ wires at depth $`O(\log(h+1))`$. The scan by doubling has $O(mh)$ wires at depth $O(h)$. Use radix two in the coordinate tests. These charges include both complete lookup rounds.

More generally a sorting network of $s_0$ comparators and depth $t_0$ gives $`O((s_0+m)h)`$ wires and depth $`O(t_0\log(h+1)+h)`$ by the same proof. At $`s_0=O(mh),t_0=O(h)`$ as in [Ajtai, Komlós and Szemerédi](https://doi.org/10.1145/800061.808726) the orders become $`O(mh^2)`$ and $`O(h\log(h+1))`$. This comparison inherits the network generator's uniformity. The implemented growing-depth family uses Batcher. No fast sorting network is a premise for the constant-depth saving.

## Full print and the decision restriction

Use the parent binary format with $q=m+7$ pins per coordinate, $G$ logic gates, $W$ predecessor ports counted with multiplicity, and $`b=\lfloor\log_2(2+2q+N_{\rm in}+G)\rfloor+1`$. If a list of predecessors including repetitions would exceed the current node count, the compiler pads the list of nodes with fixed zero gates until the arity fits too. This costs at most one extra unary gate per wire and preserves the depth bound. The header encodes $`m,2,N_{\rm in},G,b`$ by the gamma codes of those integers plus one. Then come the slots in input order, the gate records with two-bit opcodes and explicit arities and predecessors, and the two output names. Thus

```math
B=|\mathrm{header}|+N_{\rm in}+(2+b)G+bW+2b.
```

In particular $`B=O_\delta(m^{1+\delta}h)`$ for the shallow circuit, $`B=O(mh^4)`$ for the bitonic version. This charges all copies of the lookup banks, including speculative, unselected and idle wiring. There is no succinct interpreter.

Consider any Boolean formula on **all** $B$ bits returning the common half, even if required only for these specialized prints having a unique full triangle. Allow arbitrary binary Boolean gates, unary NOT and unbounded AND and OR. Replacing each input leaf by its prescribed constant or input literal gives a formula on endpoint descriptions, with one occurrence per corresponding surviving leaf. In particular no simulation of the label gates is required for this restriction.

The [parent prefix construction](../bit-shallow-labels/obstruction.md) uses $m=5n+1$ with constant zero padding for intervening lengths. At each of $n$ disjoint blocks of five printed names there are $`(n-4)^n`$ distinct profiles. With the outside wiring setting a function $`f:[n]\to\{3,\dots,n-2\}`$, the joint query $`(i,j)`$ in a block returns $`[j\le f(i)]`$ on a **unique** noninitial sink. The entire mutual relation is a single path and isolated vertices. Distinct functions differ on some such query. The parent chain count for a binary tree with $s\gt0$ marked occurrences bounds its profiles by $`4^{2s-1}`$, with at most two profiles for zero occurrences. Summing over the disjoint blocks still forces

```math
\Omega(m^2\log m)
```

occurrences of **live name slots** in the geometric decision formula. This works for every completion because only unique promised instances were used. It is a count of formula leaves. Merely evaluating the geometric label at one coordinate does not have to decide the half.

For fixed $`0\lt\sigma\lt1`$ choose $`\delta=\sigma/4`$. Since $`(1+\delta)(2-\sigma)\lt2`$, the polynomial slack absorbs the extra logarithms in $`B^{2-\sigma}`$. This proves the announced lower bound in the whole print length. In the growing-depth bitonic version $`B\ge m`$ and $`B=O(mh^4)`$ give $`\Omega(B^2/\log^7 B)`$ live name occurrences. Under the logarithmic-depth sorting network comparison the corresponding bound is $`\Omega(B^2/\log^5 B)`$. The proof holds at the produced lengths. It makes no interpolation assumption at unrelated lengths.

The comparison allows unlimited sharing inside the printed labeller. **Reading** the print with an unrestricted circuit is another matter. One shared gate can stand for many occurrences of a live name. There is no conversion here from the formula bound to a lower bound on such shared computations or on running time. Even a literal count quadratic in the complete print would still be polynomial.

## Tests and provenance

The uniform compiler is `compile_grid(m, d)` in [expander.py](expander.py). [grid.py](grid.py) overrides just the lookup and arithmetic components of the pinned parent and charges the new print. [routers.py](routers.py) generates gates for both packing stages, reversals and the alternative sort. The large family uses the `Sparse` policy. The test-only `Tiny` policy takes one collision-filtering pass followed by $k$ priority slots on bounded arrays. This exercises overflow and both matching stages at tractable lengths. That priority loop is excluded from the constant-depth construction.

[Reproducible checks](checks.py) use integer bit planes to test many assignments to one fixed gate list.

* Enumerating all $512$ masks on nine positions of the affine graph over the field of three elements gives $162$ second-round recoveries and $112$ incomplete matches flagged. Every marked input occurs exactly once among matched and residual positions. A separate finite trial accepts three marks at cap two and rejects four. For the concrete GUV graph with $16$ inputs, prime seven, $H=2$ and two evaluations, all $2517$ subsets of size at most four meet the expansion bound and all their members are matched in three rounds.
* On four ports the tests compare $98304$ patterns per router, varying the data, **all** binary name tuples and activity masks for tables of lengths three and four. Three routers are used here and on the seven whole meshes. They are the bounded test policy, a sparse circuit with affine buckets for the nontrivial four-port cap and identity edges at full cap, and bitonic sorting.
* The seven complete meshes give $528135$ label comparisons per router. They include blue, red, mixed, cyclic and disconnected cases, a common destination for all name fields, permutation batches with both table arguments used and a crossing. The parent checks every triangle against the signed endpoints.
* For the bounded test policy, bitonic sorting and the uniform compiler's direct initial segment there are $9696$ additional coordinates per variant at widths three, four, five and nine. They include long borrow chains, seam and boundary overrides, two-lane crossings and illegal binary names returning zero. For the first three widths all nine binary templates were serialized and parsed back with complete predecessor lists. The $m=5$ bounded test layout has $593693$ wire inputs and $17044725$ printed bits. The direct initial-segment circuit has $8582$ wire inputs and $137221$ printed bits at that same width. These finite costs underline the size of the padding constants.
* On $14$ examples from the parent's three-edge and prefix families, changing the query changed no printed position outside the relevant live name block. The terminal tile had exactly the positive triangle on the correct side for both colours. The prefix examples use the direct initial segment. Whole-mesh tests and slot tests reuse parent code and are supplementary to the hand proof.

The [Lean file](Packing.lean) has the scope described in [the routing lemma](routing.md). It does not verify the whole grid, generated circuit, expander theorem or print-size comparison. Replay at the pinned sibling versions from the repository root.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layout-size
git diff --exit-code fc7fbee0eed0741af8fab4080cbd5aa20e458783 -- "$d/../bit-shallow-labels"
git diff --exit-code 64e8ee8daecb756571a0202b1e0dd341d5f2e679 -- "$d/../bit-simplex/tiles.py"
python3 -B "$d/checks.py"
(cd lean && ~/.elan/bin/lean "../$d/Packing.lean")
node graph/github_math.cjs "$d/routing.md" "$d/size.md"
```

I authored both parent comparisons. The initial prediction, change of approach and external inputs are recorded in [the routing note](routing.md). Searches included parallel lookup, PRAM circuit simulation, lossless expanders, approximate compaction and sorting networks across scoped history, semantic search and the public literature. The history index warned of staleness. The academic snapshot used S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv of July 2026. For GUV the 2006 preliminary title had no citing or reference edges there, the conference DOI did not resolve and the journal DOI returned 166 citing entries with no reference edges. The Batcher and AKS identifiers had 494 and 89 citing entries respectively with no reference edges. These counts describe partial coverage only. I checked the GUV conference and journal statements and Batcher construction. The AKS comparison is a parameter substitution, with [Seiferas's account](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=3258&itemId=2353) as additional background. No assertion of priority or independent verification is made.

The next distinction worth testing is whether a **single fixed depth** permits $`m\log^{O(1)}m`$ wires for arbitrary simultaneous reads. The current allocation spends a positive power for both the fan-out to trials and the accumulated empty slots. Merely taking $d$ to grow with the length loses the constant-depth conclusion.
