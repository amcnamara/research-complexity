# Local certificates tolerate false positives in the De Morgan model

**Candidate for independent review.** For every $`n\ge48`$ let $`N=2^n`$. Consider exact MCSP at **inner threshold** $`s=n`$. Both levels use the [charged De Morgan basis](endpoint.md). A randomized decision circuit is a distribution independent of the input on deterministic one-output DAGs of size at most $g$. Suppose every YES input has rejection probability at most $`1/128`$ and every NO input has acceptance probability at most $`2^{-36}`$. Then

```math
g\ge (2+1/1000)N .
```

The cost is the maximum gate count of any circuit in the support, with one price per physical gate and unrestricted fan-out. Randomness selecting a circuit and the distribution description are free. If coins enter as extra free input wires, fixing them adds at most two constant gates to this count. This is a pointwise guarantee on every table. The small constants matter. No error amplification at fixed linear cost is assumed.

## 1. Which certificates use sparsity?

Use [Artsemyeu, v2](https://hexagonmath.org/pdf/2612.02342v2#page=3) and the [block parity calculation](linear.md). A certificate through $x$ for a fixed circuit is an assignment of some coordinates to their values in $x$ forcing that circuit to accept. Call $x$ good for this circuit if the circuit accepts $x$ and every such certificate leaves at most $m$ coordinates free.

**Local version.** If both corners are good, equations (4) and (5) hold with $m$ in place of $B$ even when the circuit accepts many other tables. Here is the dependency check needed to reuse the proof.

* In [Section 2](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/TwoCornerStructure.lean#L154-L168) the ordinary demanded inputs at each corner are a certificate through that corner. Thus each demand count is at least $`N-m`$. The state count itself is unchanged.
* In [Appendix A.3](https://hexagonmath.org/pdf/2612.02342v2#page=7) the alternative demands certify the **same corner**. They omit at most $m$ raw inputs for every admissible bypass. This replaces the cardinality argument in [the alternative-demand bound](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest/Segments.lean#L1232-L1257) and [the segment hit count](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest/Segments.lean#L1322-L1335). These are the two uses in [the segment estimate](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L711-L726). The [boundary proof](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L895-L921) uses sparsity through these estimates at the two corners. Requests, reader uniqueness and the preservation argument use the DAG and its truth tables alone.

For a seed with these two good corners let $`\eta`$ bound the fraction of bad probes under the original probe distribution. Compute the pin set for **every** probe, even a rejected one. Its upper bound in expectation uses the original distribution, with no conditioning on acceptance. At a good probe, the pin set fixes at least $`N-m`$ coordinates. Thus

```math
(1-\eta)(N-m)
\le 6m+84(g+1-2N+2m)+\left(1-\frac1{2h}\right)N .
```

Equivalently,

```math
g \ge 2N+\frac{N}{168h}-\frac{25m}{12}-1-\frac{\eta(N-m)}{84}.\qquad (1)
```

The external deterministic sparse theorem cannot be applied directly to a seed. The proof above replaces each use of its sparse hypothesis.

## 2. A pointwise sphere test

Let $p$ bound the YES error, $`\varepsilon`$ the NO error. Fix a YES center $x$. Suppose at distance $l$ from $x$ there are at most $A$ tables that need not be rejected. Assume $`1\le l\le m\le N`$ and $`\binom{m}{l}>A`$. A seed admitting a certificate through $x$ with more than $m$ free rows accepts every table formed by flipping any $l$ of $m$ of those rows. At least $`\binom{m}{l}-A`$ are NO. The expected number of falsely accepted tables on the entire sphere is at most $`\varepsilon\binom{N}{l}`$. Therefore

```math
\Pr[x\text{ bad}]\le u=p+
\varepsilon\frac{\binom{N}{l}}{\binom{m}{l}-A}.\qquad (2)
```

This argument counts distinct neighboring inputs for a **single** seed. The free coordinates can depend on it. There is no union bound over certificates.

Suppose (2) holds for both corners and all but mass $`\beta`$ of probes. The probability of two good corners is at least $`1-2u`$. Before conditioning, the expected bad-probe mass is at most $`u+\beta`$ by averaging. Hence if $`2u\lt1`$ there is a single seed with both good corners and

```math
\eta\le\frac{u+\beta}{1-2u} .
```

## 3. Two flips at the linear threshold

A Boolean function is unate if for each variable separately all its nonzero changes along edges from zero to one in that variable have the same sign. At inner threshold $`s=n`$ every accepted function depending on all $n$ variables is unate.

To see this, trim to the output cone. Suppose it contains $b$ binary gates, $q$ NOTs and $z$ constants. All $n$ distinct inputs occur. Counting operand slots in this connected graph gives $`2b+q\ge n+b+q+z-1`$ since every wire but the output has a consumer. Thus $`b\ge n+z-1`$. With no NOT the function is monotone. With any NOT, the budget forces $`b=n-1`$, $`q=1`$ and $`z=0`$. Equality in the slot count makes every nonoutput wire occur just once, so each input has a unique path and hence a fixed sign. This is where the inner charge for NOT matters.

Use the four balanced address blocks of the parity distribution in [the deterministic proof](linear.md). Apart from the two corners, take centers with parity on at least two coordinates, with either offset. For **each** such center, including the corners, flipping two distinct nonadjacent rows gives a NO table.

* At a constant center the two exceptional points depend on every variable. Invariance in any direction would make them a neighboring pair. A unate function of weight two has adjacent ones, because one can reverse coordinates to get an increasing function, whose two ones must be the top and an immediate predecessor. Complementing the output handles the opposite corner.
* At a nonconstant center of the indicated type, each chosen coordinate has $`2^{n-2}`$ edges of each sign. Two flips spoil at most two edges in that direction, so both signs persist. Each previously unused coordinate becomes essential because the two changed rows are nonadjacent. This function too is fully essential and fails unateness.

Consequently $`l=2`$ and $`A=nN/2`$ suffice, counting all edges of the address cube. The mass skipped is at most $`\beta=13/4096`$. Every block has at least twelve address coordinates, and the probability of a subset of size at most one in a block of size $d$ is $`(d+1)2^{-d}`$.

Take $`m=N/8192`$. For $`n\ge48`$,

```math
\binom{m}{2}-\frac{nN}{2}\ge\frac{N^2}{4\cdot8192^2}.
```

Indeed $`N\ge2\cdot8192+2\cdot8192^2 n`$ at 48 and doubling preserves the inequality. Thus (2) gives $`u\le1/128+2^{-36}\cdot2\cdot8192^2=5/512`$ and $`\eta\le53/4016\lt1/64`$. Substituting in (1) with $`h=4`$ yields

```math
g\ge 2N+
\left(\frac1{672}-\frac{25}{12\cdot8192}-\frac1{64\cdot84}\right)N-1
=\left(2+\frac{103}{98304}\right)N-1
\ge (2+1/1000)N .
```

The same proof uses only the stated corners, probes and two-flip NO tests. No distribution on the other tables is needed.

## 4. General polynomial cutoffs and an explicit boundary

There is a separate application that needs no unateness. For fixed $`k\ge1`$ and $`s=n^k`$, put $`A=2^B`$ using the [compact catalog bound](linear.md). Use $`m=\lfloor N/n^2\rfloor`$, $`l=\lceil2(B+1)/n\rceil`$. For large $n$, $`\log_2(m/l)\ge n/2`$ and $`l\le m/2`$, so

```math
\binom{m}{l}\ge(m/l)^l\ge 2^{B+1},\qquad
\frac{\binom{N}{l}}{\binom{m}{l}-A}
\le 2(2N/m)^l=2^{o(B)} .
```

For $`p=o(1)`$ and $`\varepsilon=\exp(-\Omega(s\log s))`$ the loss in (2) is $`o(1)`$, uniformly in the YES center. Take $`\beta=0`$. For $`k=1`$ this preserves the slope $`2+1/672-o(1)`$.

For $`k\ge2`$ one can instead use [Artsemyeu's quadratic probes, Lemmas 4–5](https://hexagonmath.org/pdf/2612.02342v2#page=4), with $`s\ge12n+8`$ eventually. The expected number of pins is at most $`5(|J|+R)/4`$. The identical seed selection gives

```math
(1-\eta)(N-m)\le(5/4)(6m+84(g+1-2N+2m)),
\qquad
422N\le210(g+1)+437m+2\eta(N-m).
```

Hence the worst-seed cost at the square is at least $`(2+1/105-o(1))N`$ under these errors. The deterministic comparison is stronger at that slice.

[Chen, Li and Yang, §4.2 and footnote 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.23/LIPIcs.CCC.2022.23.pdf#page=26) allow the direction of error treated here, including false positives with perfect YES. At $`s=n`$ our claimed surplus dominates $`O(N\log n/n)`$ and tolerates their small error. **Their outer circuit has the full binary basis.** The reader requests and allowances used in part 1 are specific to De Morgan gates. For example XOR has no absorbing input at either value. The size threshold cannot be transferred by a constant-factor simulation. [Thistlethwaite v3, Corollary 1.4 and §9](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=4) gives a full-binary comparison with perfect NO and also explains the obstruction to extending a fixed YES list. Our proof makes additional NO tests at nearby tables.

This argument is a hand derivation. It uses Artsemyeu's construction and generalizes its use of sparsity locally. No claim of independent verification, priority, full-binary hardness or class separation is made.
