# What the additional observations buy

**Return for the barrier obligation.** The [proof](distances.md) retains the exact two cost gaps at the original sizes. In particular, the collection of every named one- and two-column histogram is insufficient even with the address checks and the full raw recovery test. A named base-row three-column histogram can see a disputed entry directly. The hand argument is retrospective. I wrote the [preceding example](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-method/recovery.md#first-extra-comparison) and fixed the enlarged observation before constructing this pair. The old easy table alone would have failed immediately on a column weight.

The **entire labelled distance matrix** is visible. Implementations may choose any fixed input layout. The test itself still has the original cut order. It does not expose the whole labelled answer matrix on an arbitrary new cut, an individual pivot orientation, or intermediate wires of some optimal circuit. The [earlier circuit and machine comparisons](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-method/comparison.md#source-audit) continue to apply. The new result concerns exact decision under deterministic implementation and a common initial configuration for all tape inputs. There is no construction-time bound on the choice of the hard table.

## Closest primary statements

**Size check requested for orthogonal arrays.** Kuperberg, Lovett and Peled, [arXiv 1302.4295v3, 6 April 2017, Section 1.1, equation (3) and Theorem 1.2, p. 4](https://arxiv.org/pdf/1302.4295v3#page=4), [journal edition](https://doi.org/10.1007/s00039-017-0416-9), count subsets of $`[q]^n`$ with uniform $t$-coordinate projections. In their notation the theorem requires the following hypotheses for its universal constant $`c\gt0`$
```math
q^t\mid N,\qquad \min(N,q^n-N)\ge(cqn/t)^{ct}.
```
It bounds the absolute relative error by $`(cqn/t)^{ct}/\sqrt{\min(N,q^n-N)}`$. For $`q=t=2,n=b`$, one would need $`4\mid N`$ and the threshold $`(cb)^{2c}`$. At $`N=s^2`$ or $`d^2`$ in our proof, divisibility holds for large $b$. The smaller side has order $`b^2`$. The unspecified constant does **not** certify the size hypothesis there, and the stated relative error bound at this scale is of order $`b^{2c-1}`$. One cannot choose $c$ to suit the application. Even a count on unstructured positions would need a further argument for every $U,W$ and $V,W$ comparison and a cheap realization. Our intermediate matrices have labelled positions, allow repeated patterns, and initially need only orthogonality of distinct sign columns.

**Prior constructions.** Britz, Cavenagh, Mammoliti and Wanless define the binary frequency-square condition used here. Their [Theorem 1, arXiv 1912.08972v1, p. 2](https://arxiv.org/pdf/1912.08972v1#page=2) recalls Federer's construction of a complete set from a Hadamard matrix of the same order. See the [2020 journal record](https://doi.org/10.37236/9373). Existence of many squares **in a set** and a lower bound on the number of different labelled sets are separate questions.

Rahim and Cavenagh, [arXiv 2212.10706v1, 21 December 2022, Theorem 5, p. 4](https://arxiv.org/pdf/2212.10706v1#page=4), [Discrete Mathematics 346 (2023)](https://doi.org/10.1016/j.disc.2023.113606), give the closest assembly. From a binary strength-two orthogonal array on $mn$ positions with $k$ columns they obtain $k$ mutually orthogonal frequency rectangles on a $`2m\times2n`$ grid. They reshape each column and use the same rectangle with opposite polarities in four quadrants. Our cheap representative uses this complement pattern on an orthogonal sign frame, where the constant column is also allowed. The same repeated-quadrant lift is injective and would preserve a constant fraction of the unrestricted log count given enough frames. For (1) we take **four potentially distinct** frames agreeing on the line sums. This makes the fraction tend to one, which also gives the bound for more than half the positive runs in each indicated block.

**Prior counts.** The unbalanced intermediate problem after transposition is enumeration of labelled partial Hadamard matrices. [Davis, arXiv 2603.30013v1, Theorem 1.1, p. 2](https://arxiv.org/pdf/2603.30013v1#page=2) gives a cubic regime for width $`4t`$ at height $n$, requiring $`t\ge C_0n^3`$. Here the relevant width is quadratic in the height.

A closer recent claim is [Levin, Hexagon 2612.05821v1, 21 December 2026, Theorem 1](https://hexagonmath.org/pdf/2612.05821v1#page=1). This is the Hexagon identifier. The cited manuscript gives an asymptotic formula for labelled $`M\times N`$ sign matrices with orthogonal rows for $`4\mid N`$ and $`M\le N^{1-\delta}`$ for fixed $`0\lt\delta\lt1`$. It would apply to $`M=b,N=s^2,\delta=1/3`$ eventually. In its formula the prefactor has binary logarithm $`MN-O(M^2\log N)`$ here. With $`k\lt M`$, the correction per factor in natural logs is
```math
-\tfrac12(N-k-1)\log_e(1-k/N)-k/2+k/(2(N-k))
=O((k+k^2)/N).
```
Hence **if used**, it would supply a stronger starting count of $`2^{bs^2-O(b^2\log b)}`$, before the line-sum assembly, and the same asymptotic cost separation. I checked the statement and parameters. I have no independent verification or journal verdict for it. The [elementary doubling](distances.md#an-elementary-count-at-the-required-dimensions) suffices unconditionally for the count required here. No external counting or construction theorem is a proof premise.

**Priority and coverage.** No claim of priority for counting partial Hadamard matrices, quadrant complementation, or the combined separation. I searched the shared historical, program and library indexes, the local academic graph and the web for orthogonal array counts, binary frequency squares and rectangles, partial Hadamard enumeration, labelled distances and cut equivalence. I checked references and citing records under preprint and journal identifiers for the three published comparisons and the arXiv identifier for Davis. Local S2AG CS is dated 2026-11-10, with CS-to-CS edges from citing years 2020 onward and abstracts since 2018. Crossref-to-arXiv links are from July 2026, arXiv release 316 with changes through 2026-12-25. Local historical vectors were stale. The rectangle paper had no local incoming edges in this search, and recent non-arXiv manuscripts have especially incomplete coverage. I used the indicated primary versions for theorem numbering. Equality of all editions and priority of the new combination remain open.

## Checks and remaining scope

[Formal check](Squares.lean) with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The statements apply to arbitrary finite types of positions and columns. Both axiom reports give only `propext`, `Classical.choice` and `Quot.sound`.

* `NamedDistances.doubling` proves equation (2) with denominators cleared. The key records the Hamming distance of each cross pair, equivalent to its sign inner product.
* `NamedDistances.frequency_count` starts with columns on $`s\times s`$ labelled cells and bounds the number of balanced assemblies from below. For $b$ columns and $`Q(2s,b)`$ ordered tuples of mutually orthogonal balanced squares, the checked direction is

```math
P(s^2,b)^4\le (s+1)^{8sb}Q(2s,b).
```

Both proofs establish the fibre size, cancellations and injectivity. The iteration of (2), projection to $b$ columns, identification with the named profile, Walsh example, physical implementations, counting of bad descriptions and asymptotic conclusions use hand arguments. These results have no independent reviewer yet.

**Finite checks.** [The enumeration](finite.py) compared 512 distinct cross assemblies against all 768 orthogonal $`4\times4`$ sign frames and 264 distinct balanced assemblies against all 3,312 ordered pairs of mutually orthogonal binary frequency squares of side four. These tests use every matching key at those small dimensions, including non-maximal groups.

It also compared the cheap choice with other explicit examples at $`b=10,16,18,31,64,65,82`$. All 1,201,392 ordered named pair histograms agreed, including signed complements, repeats and both conventions for row signs. The checks covered the row and column separation properties used for raw recovery. All base-row triples of the indicated kind returned their expected entries. The alternative examples exercise the comparison. No particular small example is claimed to be hard.

[The implementation check](reader.py) evaluates paid bit-parallel gates and a unit-step one-head traversal against a direct decision. It covers all 3,000 base address pairs at $`b=10`$ with sampled signs and payloads, supplemented with acceptance pairs and malformed words. Across the four parameters there were 5,560 same-length comparisons, 1,778 acceptances and 600 additional wrong-length rejections by the reader. The finite maxima below are over the test cases. The asymptotic bounds use the construction proof.

| $b$ | Same-length words | Paid gates | Prepared cells | Maximum measured moves |
|---|---:|---:|---:|---:|
| 10 | 3,640 | 3,463 | 272 | 1,948 |
| 16 | 640 | 8,011 | 530 | 3,490 |
| 18 | 640 | 10,247 | 1,496 | 9,890 |
| 31 | 640 | 28,083 | 2,978 | 18,440 |

Run from the checkout root with assertions enabled. I used Python 3.14.0.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distances
python3 -B "$D/finite.py"
python3 -B "$D/reader.py"
F="$PWD/$D/Squares.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
```

**Decision.** Close the proposed inference from all pairwise column statistics on this family. A separate question would price selected triple counts at a bounded disclosure budget. Giving all such base triples would reveal the whole table. This result does not provide a costed conversion from those counts or address any unrestricted complexity class.
