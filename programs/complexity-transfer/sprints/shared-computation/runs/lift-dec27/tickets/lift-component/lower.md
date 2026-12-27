# A polynomial power of treewidth in the lower exponent

Write $g$ for the maximum side of a square grid minor of the charged component $C$, $n$ for its vertex count and $w$ for its treewidth. The bounds below apply to [full product vertex search](local.md) on $C$ and hence to the physical clause cost $S$ under **any** fixed list of implication reversals. All logarithms are binary. Write $`\widetilde\Omega(x^\alpha)`$ here for $`\Omega(x^\alpha/\log^b(2+x))`$ with some absolute constant $b$. In particular the logarithmic loss involves the width or grid parameter itself, regardless of how many times edges have been subdivided.

| Lifting input | Grid input | Lower bound on $`\log(2S)`$ |
|---|---|---|
| Published width theorem | Published ninth power | $`\Omega(\log(2n))+\widetilde\Omega(w^{1/36})`$ |
| External fixed-range degree release | Published ninth power | $`\Omega(\log(2n))+\widetilde\Omega(w^{1/9})`$ |
| External fixed-range degree release | Sixth-power preprint | $`\Omega(\log(2n))+\widetilde\Omega(w^{1/6})`$ |

The first row suffices for a polynomial power, independently of the two later inputs. The intermediate bounds in terms of $g$ are $`\Omega((g/\log^3(2+g))^{1/4})`$ with the published width theorem and $`\Omega(g)`$ with the degree release. They require no general excluded-grid result.

## The logical source

Here is the [CHECK middle-cut construction](https://github.com/amcnamara/research-complexity/blob/aae35afa28b41d85a1b1a5bfc94f0d519e9c0819/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) with a simplification to guarantee a simple graph. Set $`\ell=6k`$ for any sufficiently large integer $k$. Take a fixed perfect matching and a uniformly ordered Hamilton cycle on these vertices. Write $`\beta=1/4096`$ and

```math
L=\sum_{i\le\beta\ell}\binom{\ell}{i}
\le 256^{\beta\ell}(1+1/256)^\ell \lt 2^{\ell/100}.
```

There are at most $`2^{\ell/2}L`$ sets crossing at most $`\beta\ell`$ matching edges, by choosing a bit per pair and specifying the split pairs. For a fixed such middle set of size $s$ between one third and two thirds of the total, at most $2L$ of the $`\binom{\ell}{s}`$ membership strings on the random cycle have at most $`\beta\ell`$ transitions. Specify the first bit and the transition positions. The denominator is at least $`3^{\ell/3}`$ by unimodality and choosing one per triple. The union bound is at most $`2^{1+\ell/2}L^2/3^{\ell/3}\lt1`$ for large $k$.

Fix a good outcome. Suppress parallel copies of an edge, losing at most a factor two in any cut. Subdivide one cycle edge once and put the singleton charge on the new degree-two vertex $r$. Call this graph $F$. It is simple, connected, has degrees two and three, and has $`\ell+1`$ vertices and $`b\le 3\ell/2+1`$ edges. Every middle cut now has size greater than $`\ell/8192`$. Indeed its old vertices still have size between $2k$ and $4k$ on either side. Subdivision does not reduce the number of edges across that cut.

The source relation on $b$ bits permits **any** vertex whose incident parity disagrees with its charge. In the full Index version Alice has an address in $[M]$ on every edge and Bob an arbitrary binary table of length $M$ on every edge. The edge value is the selected bit. No restriction or distribution on either input set is used.

### Published width route

For the Boolean relation before lifting, let $W$ be its minimum subcube-DAG width, with a full root, binary covers and a single valid vertex at each sink. The [support argument](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md) applies also to vertex answers. On each nonempty cube take the least number of vertex equations jointly inconsistent with the fixed coordinates. The root has value $`\ell+1`$ by connectivity and odd total charge, and a sink has value one. Empty cubes may have value zero. Two children's values sum to at least the parent's by taking the union of the inconsistent sets. Following a larger child down to the first value at most two thirds of the total therefore finds a middle value.

In a minimal inconsistent set, after substituting fixed bits, a nonempty subset of the equations sums over the binary field to the contradiction $0=1$. Minimality makes this subset the entire set. Thus no free edge crosses its boundary. This proves $`\ell/8192\lt W\le b`$, the upper bound by full revelation.

Use [de Rezende and Vinyals, CCC 2025, Theorem 11, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.html), with Boolean alphabet, actual width $W$ and unrestricted Index. The theorem covers triangle DAGs, hence rectangle DAGs. The [author version, Theorem 2.1 and pp. 25–27](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) gives the full-root extraction. We need only the actual width case, as distinguished in [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md). For absolute $A$ the size lower bound is

```math
\left(\frac{M}{2AW\log(Mb)}\right)^W .
```

Take $`M=\lceil B\ell\log\ell\rceil`$ for a sufficiently large fixed $B$. Since $`W\le b\le 2\ell`$ and $`\log(Mb)\le 3\log\ell`$ eventually, the base exceeds two. Thus log size is $`\Omega(\ell)`$. This use also allows slack if one reserves a constant fraction of the width.

### Separate fixed-range improvement

Here use the December 23 extension at the December 26 [external release pin](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG), as in [SYNTH's product argument](https://github.com/amcnamara/research-complexity/blob/2d2007f1d19360a774cab8338d975a820f031717/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#hard-source-and-external-premises). These are external formal statements read without a local rebuild.

Take $`d=\lceil\ell/(3\cdot8192)\rceil`$. The connected graph $F$ has at least four vertices, odd charge and two distinct endpoints per edge. Every middle cut exceeds $3(d-1)$. Thus [`tseitin_pc_connected`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L69-L78) rules out a rational polynomial calculus derivation of one of degree at most $d-1$ for common vertex answers. At the fixed range $`M=2\cdot32768\cdot 2^{32768}=2^{32784}`$, [`all_degrees`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L22-L26) and [`lifting`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L8-L17) force a full Index rectangle DAG of size $s$ to have

```math
256\lceil\log(2s)\rceil\ge d,\qquad \log s\gt d/256-2.
```

Again log size is $`\Omega(\ell)`$, now at constant $M$. Neither theorem is applied to the one-bit product as though it were full Index.

## Routing full Index into the charged component

Use the [tuple trees](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#a-cubic-graph-that-carries-the-addresses) with the following choice of charge connection. At every vertex of $F$ make one vertex per tuple of incident addresses. For each incidence with edge $e$ and each address $j$ make a full binary tree whose leaves **are** the tuple vertices with address $j$ in that position. Internal vertices are all private. Join the two roots for $(e,j)$ by a link. At $r$ add a binary tree with all its tuples as leaves and add a fresh terminal $`p_0`$ joined to its root. The terminal bears the only charge. This gives a simple subcubic graph $J$. There are at least two leaves in every tree. The only extra incidence at tuple vertices is at degree-two $r$.

Alice selects the actual tuple at each vertex. On each edge she enables the path through its chosen trees and link joining the selected tuples. She also enables the path from $`p_0`$ to the selected tuple of $r$. Her bit is one on enabled edges and zero elsewhere. Bob puts his bit for $(e,j)$ on **every** wire of both corresponding trees and the link, and one throughout the charge connection. Thus the terminal passes, each internal tree vertex has even parity and every nonselected tuple has all incident values zero. A selected tuple is defective exactly when its source vertex is. Every possible output on the image decodes by the fixed projection to that vertex.

Writing $`t=|V(J)|`$, there are at most $`(\ell+1)M^3`$ tuples and at most three times as many internal data vertices by counting leaves. The charge tree and terminal add $`M^2`$ vertices. Therefore $`t\le5(\ell+1)M^3`$. By [the six-vertex crossing and arbitrary-entry argument](crossing.md#using-the-layout-in-any-grid-minor), whenever $`g\ge42t+2`$ a product DAG on $C$ gives an Index DAG of no greater size. This is a composition of separate maps and whole-sink projections. The charged vertex of $C$ may be anywhere, including a degree-two point on an arbitrarily long subdivision.

For constant $M$ take $`k=\lfloor g/(1600M^3)\rfloor`$. Then $`42t+2\le g`$ for $k\ge1$ and $`\ell=\Omega(g)`$ for large $g$. For the growing range, $`42t+2=O(\ell^4\log^3\ell)`$. Take $\ell$ the largest multiple of six below a sufficiently small fixed multiple of $`(g/\log^3 g)^{1/4}`$. Both choices give the asserted grid bounds without paying for the area of the host in the exponent.

## From treewidth to a square grid

* [Chuzhoy and Tan, Theorem 1.1, January 2019 version](https://arxiv.org/pdf/1901.07944v1#page=2), [JCTB 146, 2021](https://doi.org/10.1016/j.jctb.2020.09.010), give a grid of side $a\ge2$ as a minor of any graph of treewidth at least $`c_1a^9\log^{c_2}a`$ for absolute positive constants.
* [Hajiaghayi, Theorem 1.1, November 12, 2026, v1](https://arxiv.org/pdf/2611.16755v1#page=2) states the sufficient threshold $`c_1a^6\log^{c_2}(a+2)`$ with a randomized algorithm returning a verified model with probability at least $2/3$. This second line is an external preprint premise. Only existence is used. The resulting search comparison has zero error.
* Both concern ordinary minors of the finite graph, with no prescribed location for any branch set. For exponent $p$ in either theorem, choose $a$ the floor of a sufficiently small constant times $`(w/\log^{c_2}(2+w))^{1/p}`$. For large $w$ the threshold holds and $g\ge a$. Substitute in the grid bounds above. Combine with $`S\ge2n-1`$ by taking the larger lower bound, which is at least half their sum. Bounded widths are covered by $`\log(2n)`$.

This proves the table. The logarithmic upper bound is $`O(w+\log(2n))`$ by [the binary cover construction](upper.md) and [the component comparison](local.md). A lower bound linear in $w$ on arbitrary residual graphs is not established.
