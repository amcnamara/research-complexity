# Two joint uses suffice for full binary query depth

**Candidate for lift.** The smallest fixed joint use cap is **two**. One occurrence per coordinate across both proposals permits at most $2m$ adaptive map-bit tests with public tables. Two permit $`\Theta(m\log m)`$ tests even for just the first bit of the unique other endpoint. Here every output has at most two inputs, all arities and ordered tables are public and every named input counts, including an ignored one. A test chooses one output bit from one map on any proposed vertex, with no printed access. Depth is deterministic, exact and worst case on the promise, with unrestricted adaptation and free computation.

The [construction](maps.md) and [depth proof](depth.md) at `103204ab33879b927139ddd039a8234c5742dc10` use

```math
k\ge1,\qquad n=256\cdot 2^{4k},\qquad m=16n-1,\qquad L=2k+1,\qquad C=L(L+1)(L+2)/3 .
```

There are $`2C-3L-2+9n`$ named inputs in total. Two promised completions agree along a branch through $kn/8$ tests, with opposite answers. All edges lie on a single path from zero, of length $2k+1$ or $k+1$. The pair can differ only in the two input names of one XOR. Extra zero coordinates extend the lower bound to all large widths. [Verification](coverage.md) includes Lean proofs of the selection and adaptive history in a stronger grouped model, clock and single-use lemmas, the hand translation to physical probes and finite checks. There is no independent review credit.

## What each observation buys

Each entry gives the adaptive cost with a unique nonzero endpoint. The whole observation returns both maps at the same vertex. A printed test reads one bit in a fixed-width description of size $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. For the last row the exact printed entry concerns the bit. Full search on that family costs $`\Theta(n)`$ printed probes.

| Domain | One map output bit | Whole | Printed bit |
|---|---:|---:|---:|
| Full binary class at joint cap one | $`\Theta(m)`$ | $`\Theta(1)`$ | $`\Theta(N)`$ |
| Full binary class at joint cap two | $`\Theta(m\log m)`$ | $`\Theta(\log m)`$ | $`\Theta(N)`$ |
| Clock family at cap two | $`\Theta(m\log m)`$ | $`\Theta(\log m)`$ | $n$ |

The map-bit and whole entries also hold for full search. The bit gives each lower bound and the upper bounds identify the whole vertex. This comparison uses the actual upper bounds, with no generic conversion of a single-bit procedure to full search. At cap two the universal-set upper bound even uses a fixed list. With both unique and multiple agreeing inputs allowed the same worst-case orders hold for the full classes. The hard inputs remain available, and the upper bounds can return the sink reached from zero. A promise of **strictly multiple** answers excludes these hard inputs. The [exactly three unary examples](../bit-triple-uses/decision.md) at `1d38f088bf9e0fc8e81996a26980f11c77442cf2` illustrate that the batch requirements for search and the bit can then differ. This result makes no binary lower-bound claim under that extra restriction.

For the first two rows use the [one-use unary cycle](../bit-bounded-unary/wires.md) and its [printed sensitivity](../bit-bounded-unary/costs.md#printed-names) at `731db365827c149f2fdf31544c79d83bf3826cdd`. For a power of two $s$ it has width $6s$, a path of one or two edges, and $s$ predecessor outputs any one of which can be changed alone to flip the colour. Every one must be tested on the intact instance. In the aligned layout $s-1$ such records each have $`\log_2(2s)`$ separately sensitive name bits. These examples are unary tables inside the binary format. The second index slot and extra arity and truth bits can be fixed, preserving the one-bit changes, public tables and use count. Taking the largest $s$ with $6s\le m$ proves both lower bounds. Whole cost is positive since the answers can differ for identical tables. The [single-use distance argument](depth.md#why-one-fails) supplies the adaptive upper bound without relying on affinity.

## How short a path suffices

Suppose additionally that the source path has **at most** $h$ edges, with $h\ge2$ an integer known at the outset. At joint cap two the adaptive depths are

```math
\Theta\!\left(m\min\{h,\log m\}\right)
\quad\text{for map bits},\qquad
\Theta\!\left(\min\{h,\log m\}\right)
\quad\text{for whole observations}.
```

The formulas hold for the bit and full search. Reading a successor and its proposed predecessor per step takes at most $2h$ whole observations, or $2hm$ map-bit tests. At step $h$ the known bound suffices to stop. The fixed distinguishing list supplies the other upper bound. For $h=2$ the unary control above supplies the lower bound. For $h=1$ the answer is public in its entirety.

For $h\ge3$ use the largest power of two $n$ with $16n-1\le m$ and set

```math
k=\min\!\left\{\left\lfloor\frac{h-1}{2}\right\rfloor,\left\lfloor\frac{\log_2 n-8}{4}\right\rfloor\right\}.
```

For all sufficiently large $m$ this gives $`k\ge1`$, $`k=\Theta(\min\{h,\log m\})`$ uniformly in $h$ and $`n\ge256\cdot2^{4k}`$. The [same layout](maps.md#layout) works at this larger row count for fixed $k$. The pool grows proportionally and the small-class bound $`8(2^k)^3\le n/64`$ and reserve estimates remain true. [Branch.lean](Branch.lean) proves `wideBranch` with $`n/8`$ tests in each of $k$ blocks. The longest path has $2k+1\le h$ edges. The resulting $kn/8$ lower bound and simulation of a whole answer by $2m$ bits prove both claims. In particular a source path bound of order $`\log m`$ already allows the full deterministic depth. Merely deriving a linear path bound cannot give sublinear-in-print query cost.

## Prediction and comparisons

I worked on the earlier QUERIES results through [bit-triple-uses](../bit-triple-uses/decision.md), including [bit-binary-depth](../bit-binary-depth/decision.md) at `b432115923743ecd0757cc3a6f0a7abe0c964ba1` and the unary occurrence examples. Before fresh comparisons at 08:19 UTC on 29 December 2026 I predicted that two uses might suffice and one would force a short path by a joint distance estimate. I proposed testing a shift through hidden names against arbitrary helper assignments. The competing explanation was that two uses would force enough affine behaviour to prevent a high-depth example.

An ordinary shift can have many extraneous endpoints. A direct implementation of the [older binary construction](../bit-binary-depth/binary.md) already spends up to three clock reads inside the clock and can reuse hidden threshold inputs many times. Its [padding conversion](../bit-binary-depth/names.md) can repeatedly read the same private zeros. The new clock uses a cycle of copy equations on each adjacent pair of levels. Its varying widths leave four spare reads per level. A shrinking triangle of signals spends one read in each direction, always reading the previous layer. Both names of a hidden tap remain behind a single XOR, including on malformed vertices. This allows a shared signal to affect two rows without any public copy output disclosing its placement. Spares stay inactive and pool names never repeat.

The [two-use length obstruction](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` bounds source paths by $3m$ and its [directed guard](../bit-occurrence/proof.md#directed-guards) is used here. The [linear-width three-use subdivision](../bit-linear-uses/compiler.md) at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34` gives an endpoint-preserving transformation. To transfer a semantic lower bound through any such rewrite one would need to price every new output query, including inconsistent trace values. Here the two-use witness is constructed directly.

## Related work and priority

* Liao, Sotiraki and Zampetakis, [v1, 8 December 2026, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11), prove PPAD completeness of exact endpoint search at some fixed locality. Lee, [16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10), states a quadratic-width locality-two reduction for exact search. I checked the latter statement on the locally indexed primary page because live PDF access failed. Neither theorem specifies the adaptive single-bit depth under a joint occurrence bound.
* Bshouty and Costa, [v1, 21 June 2017, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6), give the folklore universal-set estimate. Compare [ALT](https://doi.org/10.1007/978-3-319-46379-7_8) and [TCS](https://doi.org/10.1016/j.tcs.2017.12.032). The [upper bound](depth.md#scaling-and-other-observations) uses an elementary union bound. A lower bound for learning all local functions alone would leave the endpoint bit unresolved.

On 29 December 2026 I searched program, historical and paper indexes by bounded occurrence, binary locality, adaptive bit probes and exact End-of-Line. I also checked titles for juntas, End-of-Line and pointer chasing, primary pages, web results and both directions of the offline citation graph. The local history index warned it was stale. S2AG CS dated 10 November 2026 restricts both endpoints to its subset and citing papers to 2020 onward. The July 2026 Crossref links and arXiv release 316 through 25 December have different coverage. The junta preprint and ALT DOI resolve to the same nine citing records with no retained outgoing references. The journal DOI and Lee DOI did not resolve in that slice. The December preprint and its arXiv DOI gave no S2AG citation coverage. I did not resolve separate updated editions or verify identical statement numbering across editions. **Priority remains open.**

## Decision for lift

A public family with maximal exact semantic depth already admits a printed circuit consisting of the AND of $n$ fixed name bits, using $n-1$ binary gates. These are the guard indicators of weight $8n$. A central reader can reuse those bits without further probes. This rules out inferring high unrestricted circuit size from this witness. The first missing implication for a separator argument is a way to turn **every** unrestricted polynomial-time separator into an $`o(m\log m)`$ map-bit tree on the hard family. The printed test also explains the obstruction to a generic conversion. No ordinary Boolean size lower bound or class separation follows.

A distinct question is the deterministic versus bounded-error cost under the same joint cap. On this family alone, set all pool bits to zero and choose the data mask uniformly. Every long guard returns zero. The one short guard returns one with probability $1/2$ because its two data positions are distinct. Two independent masks across all guards give one-sided error at most $1/4$ for the bit in $2n$ probes. Thus this witness loses its logarithmic factor at constant error. A lower bound for the full class with error would require a different argument. The sharp deterministic proof warrants early handback.
