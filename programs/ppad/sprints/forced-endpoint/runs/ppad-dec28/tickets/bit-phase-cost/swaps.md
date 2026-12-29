# How often the switch states must change

**WIDTH · sharing · candidate.** On the [balanced matching restriction](matching.md#an-exact-cover-count-for-the-balanced-test) even changes of the wiring that **preserve acceptance** can force a different sequence of phase endpoints. There is a quantitative tradeoff. It applies to a completely different successful path on each print, including arbitrary sharing of return addresses. Its extreme case gives a sharp phase bound for endpoint choices made from the data alone.

## Legal transpositions

Use one permutation $`\pi`$, a uniform half-set $X$ independent of $`\pi`$, $`Z=\pi X`$ and $`Y=\overline Z`$. These are the [same draws](cost.md#one-inequality-for-all-phase-counts) as before. For a pair of distinct row indices exchange the two images to obtain $`\pi'`$. Call the swap internal if the two membership bits in $X$ agree. There are $`k(k-2)/4`$ internal swaps and $`k^2/4`$ crossing swaps. Internal swaps remain positive and crossing swaps give negatives. The data stay fixed. **All** swaps are legal permutations. Under the [literal projection](matching.md#from-a-matching-to-actual-prints) both printed orders change together, remain Hamiltonian and have forced colours.

Let $B$ be the set satisfying all the wiring predicates of one successful transcript, as in [the endpoint argument](local.md#what-the-verifier-is-given). Let $p$ count its wiring phases and $b$ count the internal swaps with $`\pi'\notin B`$. For each such swap every successful path has to change the wiring endpoint list. A different path inside one of the old segments could not help. Let $`s\ge2`$ be the library size, at most $`\max(2,S^2)`$ for $S$ physical vertices. Write $`\lambda=\log_2(2s)`$ and use $`\lambda=O(\log k)`$.

**Tradeoff.** For each program, with probability tending to one over uniform $`\pi`$ and $X$, simultaneously on every successful transcript,

```math
 p\,(\sqrt{b}+ \log_2 k)=\Omega\left(\frac{k^2}{\log_2 k}\right).
 \qquad (1)
```

The constants may depend on the polynomial size exponent. In particular at $`p\le Ck/\log_2 k`$, **a constant fraction of all internal swaps require different endpoint lists**, with the fraction depending also on $C$. With $`b=0`$ one needs $`\Omega(k^2/\log^2 k)`$ wiring phases.

## Proof

For a list of $`r\ge1`$ predicates form the simple graph on the $k$ indices whose edges are all swaps failing any predicate on the list. For fixed $`\pi`$ this graph is independent of $X$. Put $`h_r=r\lambda+6\log_2 k`$. Except with probability tending to zero, for every list at once, a graph with $m$ edges and $z$ internal edges satisfies

```math
 m \le 8z + 512 h_r^2 .
 \qquad (2)
```

To see this first colour vertices by independent fair bits. For $`m\gt0`$ partition the edges into at most $`\lfloor\sqrt{2m}\rfloor`$ forests. Repeatedly remove a minimum-degree vertex. Its degree is at most $`\sqrt{2m}`$ because a subgraph of minimum degree $d$ has at least $`d+1`$ vertices and at least $`d(d+1)/2`$ edges. At removal give distinct indices to all edges from that vertex to remaining ones. The edges of any one index are acyclic by considering the first removed vertex of a putative cycle.

In a forest of $a$ edges the equal-colour indicators are independent fair bits. A choice of root bits and edge indicators gives exactly one colouring. For $`a\ge 8h_r`$, the probability of fewer than $`a/4`$ equal edges is at most $`\exp(-a/8)\le2^{-h_r}`$ by the binomial tail bound. Conditioning on exactly half of the $k$ bits being one costs a factor at most $`k+1`$. Union bound over at most $k$ forests per graph and $`s^r`$ lists at length $r$, then sum over $`r\ge1`$. The failure probability is at most $`k(k+1)/k^6`$. On the resulting event, if $`m\ge512h_r^2`$, the small forests have in total at most $`8h_r\sqrt{2m}\le m/2`$ edges.

The large forests contribute at most $`4z`$ edges altogether. This gives $`m\le8z`$ in the range $`m\ge512h_r^2`$. The other range already satisfies (2).

Partition the full list into groups of at most $r$ predicates. Every crossing swap is excluded by some group, by soundness. Every internal swap excluded by any group is among the same $b$ swaps. Consequently

```math
 k^2/4 \le \left\lceil p/r\right\rceil(8b+512h_r^2).
 \qquad (3)
```

For fixed $`\pi`$ the probability estimate over $X$ up through (3) suffices for the constant fraction claim. Put $`p\le Ck/\log_2 k`$ and $`r=\lceil\eta k/\log_2 k\rceil`$ for a sufficiently small positive constant $`\eta`$. Then the contribution of $`512h_r^2`$ times the number of groups is $`O_C(\eta k^2)`$, leaving $`b=\Omega_C(k^2)`$. The dependence on the polynomial size exponent is implicit.

To get the whole tradeoff, use uniform $`\pi`$ as well. On the [common high-probability event](cost.md#one-inequality-for-all-phase-counts), $`|B|\ge k!\,2^{-p\lambda-4\log_2 k}`$. Also $`|B|\le ((k/2)!)^2`$ since every compatible permutation takes the same half-set to the prescribed half-set. Thus $`p=\Omega(k/\log k)`$ by the middle binomial coefficient bound. Put $`r=\lceil(\sqrt b+\log_2 k)/\log_2 k\rceil`$. This is $`O(p)`$ and $`h_r=O(\sqrt b+\log_2 k)`$. Substitute into (3), using $`\lceil p/r\rceil=O(p/r)`$, to obtain (1). A special permutation with a short dedicated branch need not satisfy this last lower bound.

## Endpoints chosen from the data

If, for every positive datum $`(X,Y)`$, one endpoint list works for every compatible permutation, it has $`b=0`$. Taking singletons in (3) gives the stated quadratic bound up to logarithms. It even holds if the interior paths between endpoints are chosen freely based on the entire input.

This order is attained for matchings. Partition both data words into packets of size at most $`\lfloor\log_2 k\rfloor`$. For each pair of packets save both occupancy masks and then in one wiring phase check all records. Reject if any row goes from an occupied source of the first packet to an occupied target of the second. Merge at one exit per pair. The packet indices, masks, loop indices and partial names cost $`O(\log k)`$ bits, thus polynomial physical size including arcs after unrolling. All switch states depend only on the data and the step. This takes $`O(k^2/\log^2 k)`$ phases and $`O(k^3/\log k)`$ length. The same implementation can test the pinned independence case directly on two printed paths by scanning both sets of records for every pair of data packets. Unrestricted witnesses on general matching inputs have the [ordinary scan](packets.md#the-upper-bound) available with $`O(k)`$ phases.

## Simultaneous wiring length

For $k$ a power of two the same typical draws also require $`\Omega(k\log k)`$ different wiring probes. For each bit of a column name take all $`k/2`$ pairs of columns differing only in that bit. Pull the pairs back to the corresponding rows under $`\pi`$. This is a perfect matching of rows. By the same fair-bit estimate and balancing factor, except with probability at most $`(k+1)\log_2 k\exp(-k/16)`$ each of these matchings has at least $`k/8`$ crossing pairs. Swapping each such pair changes just two bits of the array, and all these two-bit blocks are disjoint, also across bit positions. A passing path has to test each block. Each varying literal in the printed reduction tests at most one array bit. This proves an $`\Omega(N)`$ length requirement on those actual prints at the same time as the endpoint obstruction and [per-row cost](cost.md). The statements still permit completely different legal witnesses after an internal swap.
