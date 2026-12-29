# Sublinear common rank suffices for polynomial violation mass

**PROOF · mass · candidate.** Yes. On the reviewed switched count chain there is an exact identity of polynomial signed mass with one helper per original term and $`O(n/\log\log n)`$ affine directions **in total** on those terms. The same upper bound on those readings works when every incorrect gate row must be paid for. If readings in error terms also count and gates have constant arity, that stronger model needs at least linear rank.

The starting point was [the previous rank question](../bit-extensions/result.md#what-changed-and-what-was-checked) at `e7a6e1022d2f5b177171755b88a02fbf47236524`. It gave a candidate necessary $`\Omega(\sqrt n/\log n)`$ and sufficient $`O(n\log n)`$ for the first rank. The new construction rules out a necessary linear budget. The exact minimum order for **all** original violations remains open.

| Rank counted at polynomial mass | All single-source identities | Each original term forces an odd first-link discrepancy |
|---|---|---|
| $r$ on original terms | Suffices to use $`O(n/\log\log n)`$ | $`\Theta(n/\log\log n)`$ |
| $`r_{\rm all}`$ on all terms, bounded-arity charged gates | Necessary $`\Omega(n)`$, sufficient $`O(n\log n/\log\log n)`$ | $`\Theta(n\log n/\log\log n)`$ |

The right column requires a fixed step per term, after consistent evaluation in the first row and at arbitrary helper settings in the second. In the second row every read name must be affine on consistent evaluation. The minimum orders allow any fixed polynomial exponent. Both literal signs, arbitrary refinements, free reuse and real coefficients are allowed throughout. Definitions and occurrences are counted separately.

## Proof map

1. [Batches and charged definitions](batches.md) give the witness. Relabel the generator, process logarithmically many wires for about $`\log\log n`$ consecutive levels, and store a single bit at each batch boundary. Within the batch enumerate the current wires and its inputs. They determine the partial parity regardless of switch failures. A local signed difference fixes one actual clause. For charging, use binary XOR prefixes only where slabs meet. There are $`O(n\log n/\log\log n)`$ definitions and input incidences at logarithmic depth. The proof includes the rank calculation and the test masking every summary with one common site.
2. [Local realizability](charges.md) gives a general obstruction to charging with few affine directions. A single truncated assignment of helper values realizes every used gate row locally, with possibly different witnessing original inputs. The surviving original terms see only $`a r_{\rm all}`$ ordinary coordinates through helpers, where $a$ bounds direct original inputs to a charged gate. Tabulation and the reviewed no-extension bound give the lower left entry.
3. [Walk and cut argument](odd.md) proves the two sharp lower bounds in the right column. A common space forces one small set of deleted edges for an entire walk, even when a step is reversed many times. The eight-bit clause for a count change by two has functional value $`1/128`$, preventing this proof from establishing the same lower bounds in the left column.

## How the rank changes with the mass budget

For the right column there is a more precise tradeoff. Put $`S=(R+1)M/2=\Theta(n\log n)`$ for the step count. Fix $`0\lt\varepsilon\lt1`$ and take any scale $`2\le b\le n^{1-\varepsilon}`$. At mass $`S\,2^{O(b)}`$ the two optimal rank orders are

```math
r=\Theta\!\left(\frac{S}{b\log_2 b}\right),
\qquad
r_{\rm all}=\Theta\!\left(\frac{S}{\log_2 b}\right). \qquad (9)
```

Precisely, the lower bounds apply at any fixed constant in the exponent, with constants in the rank bounds allowed to depend on it. The construction achieves both upper bounds with an absolute constant in the exponent, counting all error terms too. At linear mass in $S$, both ranks must be linear in $S$. Taking $`b=\log_2 n`$ recovers the right column.

**Upper bounds.** Take $`d=\lfloor\log_2 b\rfloor`$ in the [batch proof](batches.md#group-consecutive-levels-of-switches), rounding the batch width down to $`2^d`$. The earlier cap on $d$ guaranteed polynomial mass. The grouping, width, gate counts and rank calculations work for every $`1\le d\le m`$. Formula (1) gives the claimed orders.

**Price excursions.** Use the kept subsets, cuts and charges of [the walk argument](odd.md#from-mass-to-a-walk-of-small-cuts) at threshold $w$. Now allow every single-vertex toggle. Give a move price zero when both ends are kept and one otherwise. Write $`d_0(T)`$ for minimum price from the empty set, and $`K=d_0(V)`$. Define a functional on cut characters by

```math
\nu(\chi_{\delta T})=(-1)^{c(T)}\big(d_0(V\setminus T)-d_0(T)\big)
```

and zero elsewhere. Complementing $T$ reverses both signs, so this is well defined and $`\nu(1)=K`$. With $`h=\delta\{v\}`$, the absolute difference between $`\nu(\chi_{u+h})`$ and $`(-1)^{c_v}\nu(\chi_u)`$ is at most twice the move price at a cut $`u=\delta T`$, by the triangle inequality and complement symmetry. It is zero off the cut space.

For a term $f$ forcing $`e_v=1`$, the Fourier support is invariant under translation by $h$ and $`\chi_h f=-(-1)^{c_v}f`$. Thus $`2|\nu(f)|`$ is bounded by the sum of those absolute differences weighted by the absolute Fourier coefficients of $f$. For at most $w$ ordinary literals the moves within its support are free. Otherwise the total absolute coefficient on cuts is at most $`2^{-w/2}`$ by the paired-coordinate calculation in (6). Consequently

```math
K\le A\,2^{-w/2}, \qquad (10)
```

where $A$ counts original mass alone. In particular (6) also follows by integrality of $K$.

**Delete edges along a minimum-price walk.** Take approximants only at kept times. Two consecutive such times separated by $`\ell`$ toggles have approximants differing on at most $`2w+8\ell`$ coordinates. For $`\ell\gt1`$ every intervening move costs one. A basis chosen from the consecutive differences therefore has support union of size at most $`(2w+8)r+8K`$, summing lengths of the selected longer excursions at most once. The first approximant is zero, so the union covers all approximants. In the charged application use $J$ directly as before.

Also delete the edges incident to the toggled vertex at each paid move, at most $4K$ edges. Outside the deletions the cut does not change throughout a paid excursion. The walk now meets the hypothesis of (8) at every time. In the respective applications this gives

```math
3wj\le (2w+8)r+12K,\qquad
3wj\le a r_{\rm all}+4K,
\qquad j=\lfloor S/s\rfloor . \qquad (11)
```

**Choice of constants.** Suppose $`A\le S\,2^{Cb}`$. Take $`w=\lceil C' b\rceil`$ with a sufficiently large fixed $`C'\ge 4C`$. Use $`s=\lceil100w\log_2(w+2)\rceil`$. The [small-set estimate](odd.md#small-sets-cut-many-wires-in-this-specific-network) still holds uniformly. The two vanishing error requirements follow from $`s(R+1)/M=o(1)`$ and $`s\log(s+1)/M=o(1)`$. The last numerical comparison there holds for all sufficiently large $w$, which the constant ensures even for fixed $b$. We have $`wj\ge S/(202\log_2(w+2))`$ eventually. By (10), $`12K\le12S2^{-w/4}\le wj`$ for the chosen sufficiently large constant. Substituting in (11) gives (9).

The reasoning also shows where rare high influence enters. All changes of approximants are paid through a single basis and the sum of selected excursion lengths. Repeating a coordinate in many affine summaries never incurs an assumed independent loss at every occurrence.

## Evidence and scope

The starting checkpoint disclosed authorship of the earlier extension proof and predicted a sublinear construction by batching the fixed network. The row-space obstruction and distance refinement were developed and checkpointed separately. This is a candidate hand proof. The earlier independent review covers only the [unextended lower bound](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb`. Neither the upper construction nor the odd-discrepancy bounds require the previous candidate lower on $r$.

[replay.py](replay.py) imports the pinned generator checks from the preceding ticket. It matches the reordered switches to the original stream, verifies each batch cancellation and all stored affine forms, recomputes the two ranks and adds the masked readings and their redundant consecutive differences. It checks local source tables with both values of the preceding bit. For a gate move it exhausts the gate bits and the parity of the outside context, weighting that parity by its exact multiplicity. No enumeration of a huge printed proof is needed.

| $n$ | Copies | $d$ | Steps | $r$ | $`r_{\rm all}`$ | Binary gates | Depth | Peak width | Original units | All units |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 24 | 23 | 40 | 166 | 9 | 13 | 4312 | 120822 |
| 2 | 2 | 2 | 120 | 35 | 128 | 534 | 12 | 25 | 43817560 | 605775862 |
| 3 | 1 | 2 | 160 | 47 | 160 | 762 | 14 | 25 | 52505096 | 1324307036 |
| 17 | 1 | 3 | 2048 | 223 | 1536 | 7881 | 21 | 49 | 62262811162664 | 142478614876156546 |
| 1 | 512 | 1 | 10244 | 10243 | 20480 | 86014 | 9 | 13 | 2620632 | 65261058 |

Only the last row uses the full repetition count. The large literal factors are real costs of this upper list. [rows.py](rows.py) tests local consistency and [cuts.py](cuts.py) tests transition probabilities and the cut signs. [prices.py](prices.py) verifies the potential sign and difference bounds for all 229376 directed transitions of the toy subset graph in each of ten settings. At thresholds zero, two, four, six and eight the minimum prices were 14, 14, 10, 10, 0 without extra directions and 13, 13, 9, 9, 0 with the masked interior cut and mask.

Run the finite checks from the root. For the Lean parts use [these commands](charges.md#verification) for `LocalRow.lean` and `Walk.lean`. They cover the local observation lemma and the walk deletion inequality from its graph hypotheses, respectively. The affine rank calculations, analytic estimates and proof identities remain hand arguments.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-budget
for script in replay rows cuts prices
do
  python3 -B "$d/$script.py" || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Comparison and next decision

* [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weakening framework. [Filmus et al., ITCS 2024, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) and [v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give the linear tree-like parity route to affine partitions for Tseitin, attributing the refutation bound to Itsykson and Sokolov. We use that comparison via Filmus et al. Easy unrestricted affine partitions do not price the shared rank or gate errors. The [earlier odd cover transfer](../../../../../../../../branches/odd-hitting-side-terms.md#oh-easy-transport-of-an-actual-odd-source-certificate-through-short-wires) transports characteristic-two identities. Here signs and mass are real even when the discrepancies are parities.
* [Hong and Kung, STOC 1981, Figure 2-1 and Theorem 4.1](https://www.eecs.harvard.edu/~htk/publication/1981-stoc-hong-kung.pdf#page=2) give the FFT decomposition and a dominator-partition bound for input/output complexity. [Brent and Kung, 1982, Figure 5](https://www.ece.ucdavis.edu/~vojin/CLASSES/EPFL/Papers/10-Brent-Kung-82.pdf) give the prefix organization. The calculations here need signed local charges on arbitrary assignments and internal edge boundaries on the repeated forward and reverse network. No dominator partition or legal computation order is presumed for the lower bound.
* [Grigoriev, FOCS 1998, Theorem 1 and its component argument](https://logic.pdmi.ras.ru/~grigorev/pub/thue_tseitin_2columns.pdf#page=3) uses signed monomial connectivity for Nullstellensatz degree. [Buss, Grigoriev, Impagliazzo and Pitassi, journal version, sections 2 and 4](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/lineargaps/journalfinal.pdf) develop the Fourier approach to polynomial calculus degree. Here distance to one common space determines the free moves, paired coordinates control large cubes even with real cancellation, and (10) prices excursions in the signed mass. The deletion argument converts the resulting bound into joint rank.
* I compared the local archive, published program evidence and semantic results for parity, signed hitting, affine observations, FFT bounds and monomial connectivity. Academic graph lookups sampled citations and references under the available arXiv and published identifiers. Reported snapshots included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. Some older reference lists were empty. The ITCS DOI, the December preprint and the Buss et al. journal DOI did not resolve to S2AG identifiers in these samples. Local history reported staleness. I checked primary statements separately. Priority remains open.

A direct next test is to handle count changes by two while keeping the shared space fixed. A conversion of any polynomial-mass sum to the odd-discrepancy class at polynomial mass and with only a constant factor in rank would transfer the sharp lower bound. The explicit eight-bit failure shows why the current functional alone does not do that. The [mass obligation](../../../../../../OBLIGATIONS.md) also needs a reason that a separator of promised printed descriptions gives a single-source identity at the relevant rank. A semantic colour term supplies no such witness here.
