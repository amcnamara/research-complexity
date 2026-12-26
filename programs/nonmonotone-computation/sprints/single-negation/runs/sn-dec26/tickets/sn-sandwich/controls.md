# What changing the language can buy

Use the [one-hole convention](https://github.com/amcnamara/research-complexity/blob/9bc66f9abda13c7922e3532a64207eb6dc195d97/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) throughout. A rectangle may use arbitrary sets of rows and columns. A prime row is a distinct nonempty row that is not a union of strictly smaller rows, and dually for columns. All counts below are local to the specified gate unless summed explicitly.

## The reversed guard passes the sandwich test

The [reversed guard control](https://github.com/amcnamara/research-complexity/blob/9bc66f9abda13c7922e3532a64207eb6dc195d97/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md) uses two ports per vertex. Denote full occupancy by $D$, any double port by $C$, and two adjacent one-ports by $E$. Then $`A=DC`$ and $`f=D(C\lor E)`$. The misses are exactly pure orientations with an edge. **Their upward closure is $DE$.** From a word with $`DE=1`$, retain the one-ports of an edge and choose one available port at every other vertex. This gives a miss below that word. The converse follows by monotonicity.

For **every** sound covering language, even with another producer, $`DE\le J_K`$. Thus the linear positive replacement $`J=DE`$ always works. Changing the producer to $DE$ under agreement only at guard zero also gives width one with the maximal language, as in the report. This permission by itself cannot settle the ticket.

The report gives exponential prime width on a fixed two-path producer when accepting every proof whose support is true, linear optimal prime width among polynomial producers of the exact one cofactor, and width one on that same two-path producer for the default guard-zero language. For the maximal language the path-join matrix tests inequality of orientations. Its **rectangle** count is linear. The upper bound compares a differing port in either direction. For the lower bound, a common independent set of size at least $n/5$ gives $`2^{n/5}`$ distinct rows by taking subsets. A union of $r$ rectangles has at most $`2^r`$ distinct rows.

In fact for every exact occupancy producer the maximal-language ones have a linear cover at **each** gate. Every complete support is occupied. Acceptance needs just one port collision or one adjacent pair of one-ports. Use two rectangles for a pair wholly on either side of the cut and two per possible crossing pair, even with overlap. There are only linearly many edges. Conversely the report's reject-cover argument on the expanding paths still gives $`b\,2^r\ge(17/16)^{n/80}`$ with $r$ the maximum rectangle cover number, since grouping equal rows covers the zeros in that many groups per gate. This last lower comparison uses the pinned cut argument. Our sandwich conclusion for $DE$ needs no expansion.

## What changes on the explicit source

Fix [the explicit source and producer](explicit.md), including the final AND using $D$ twice. Consider the shared node $D$ itself. Its row is a proof of $D$ and its column supplies another such proof, in either order. Each individual proof uses exactly one selector.

**Only low supports.** Require that the guard vanish on every accepted support. Fix the same $d$ marker positions and values throughout. For each of the $`k^k`$ transversal cliques with selector one, coverage supplies an accepted proof. Each of its halves must use the complete clique because it must enable $P$ with only one available edge per class pair. Splicing the first half from one clique with the other half from a different clique touches two vertices in some class, so the guard is high. The indicated submatrix is an identity of order $`k^k`$. Each all-one rectangle covers at most one diagonal entry. This conclusion holds for any covering language with the low-support requirement on this producer.

**The supplied language.** A proof of $D$ either fits one polynomial or has no fit. Call the set of realizable fits $`\mathcal P`$. For large primes,

```math
 q^d/2\le|\mathcal P|\le q^d .
```

Indeed, if every class contains at least two colors, a proof can take an allowed edge in every class pair and any $d$ markers of the polynomial. For a uniform polynomial the probability a given class is monochromatic is at most $`(2/(k-1))^3`$, by testing four vertices and conditioning on the first color. The union bound over classes is below one half for large $q$. Both selector choices realize every fit. Both also occur with no fit by using a clique.

The matrix entry is one precisely when at least one selector is one and the two proofs have no common fit. The all-one rectangle count at this gate is $`\Theta(d\log q)`$. Use two rectangles for either side having no fit. Otherwise compare the binary indices of the coefficient vectors at a differing bit, in either direction. Intersect with the two selector rectangles. Conversely fixing both selectors to one gives inequality on $`|\mathcal P|`$ symbols, so the distinct row bound applies.

The number of primes in **each** direction is exactly $`2|\mathcal P|`$. For a row fitting $p$, any contained row must vanish at the selector-one column fitting $p$, so it also fits $p$. Of these two row types the selector-zero row is strictly smaller, since a selector-zero column with a different fit distinguishes them. Each type is therefore prime. The no-fit rows are unions of the corresponding rows for any two different fits. Symmetry gives the column count. Repetition of column types from the two possible holes has no effect. Thus the small covers in this counterexample do not meet a small prime-width hypothesis.

**Maximal sound language.** Accept all proofs with $f$ true on their support. In particular every proof using $`u_1`$ is accepted. Therefore $`D u_1`$ works, by choosing a proof using that selector whenever it is present. The maximal language also has polynomial covers on the same producer. A support already enables $D$, and acceptance tests $`u_1`$ or $B$. The latter has a witness consisting of two edges touching distinct vertices of a common class. Use rectangles for internal pairs and each crossing pair as above. Even the simpler language testing only $`u_1`$ suffices, with at most two rectangles per gate.

## Why the earlier examples did not decide this

In the [earlier selector example](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/controls.md#an-arbitrary-compulsory-tag-and-an-expensive-single-bit), require occupancy, selector zero present, and at least one nonzero report. Choose a word retaining that report, with selector zero, and repeat it. Either it has a conflict or it is coherent and nonzero. In both cases some tag accepts. This cheap bit is below the enabled bit and covers every miss. The optional selector with expensive answers can be discarded.

The [matching control](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/minima.md) forces many additional minimal supports in small positive replacements. It allows the extra supports themselves. Here one fixed language limits **which** extras are possible, by excluding enough negative tests. In both new examples there is a cheap decision and a cheap alternative language. Requiring a replacement below a particular enabled answer is the premise that changes the outcome.
