# CONTEXT handback · one shared product

**Decision for the formal obligation.** Conditional yes to superpolynomial minimum formal size. Conditional no to a lower exponent proportional to the smaller degree $k$ as $`k\to\infty`$. There is an explicit family with a $2N-1$ gate Boolean source, even using each variable once in each factor. Its unique multilinear representative on the full cube over $`\mathbb F_2`$ can be expensive after **every** formal redesign. The same family has a linear-cost Boolean evaluation. The step from formal hardness to ordinary Boolean hardness remains open.

All sizes count binary gates with free variables, constants and reuse. $N$ includes the auxiliary inputs. The source consists of two read-once arithmetic formulas and their product. The target is an unrestricted division-free arithmetic DAG computing the exact polynomial.

## What to review

| Finding | Input used | Where to test it |
|---|---|---|
| The supervisor's compatible edge pairs work. The incidence variant removes private markers and allows any loopless graph without isolates. A size $s$ lift yields a circuit for the state sum of size at most $`(k+1)^2s`$. | Unconditional | [Two constructions and extraction, (4)–(6)](lower.md). Test the lowest layer before doing substitutions. |
| With incidences, the entire lift costs at most the state sum plus $`O(2^\Delta N)`$ gates at maximum degree $`\Delta`$. | Unconditional | [Partial tuple sums, (13)–(14)](converse.md). Squared terms must cancel formally. |
| On binary square grids this lift is outside VP exactly when VP differs from VNP over the binary field. | EXT-CLIQUE, classical all-subsets clique completeness | [Diagonal equality projection, (15)](converse.md). Track the constant multiplicity. |
| For side and alphabet both $r$, size is at least $`N^{\Omega((\log N)^{1/12})}`$. | EXT-GRID | [Square grids](lower.md#square-grids). This uses the explicit preprint exponent. |
| On bounded-degree bipartite expanders, size is at least $`N^{\Omega(\sqrt{k})}`$. | EXT-EXP | [Expansion, (7)](lower.md#expanders). The lower estimate must handle different cuts in different summands. |
| On augmented expanders, size is at least $`N^{\Omega(k/(\log k)^{3/2})}`$. | EXT-POWER **and** separately NO-PORTS for characteristic two | [Routing, (8)](lower.md#a-stronger-rate-under-a-separate-geometric-hypothesis). No claim that the geometric hypothesis holds. |
| The elementary upper bound is $`O(N\sum_{j\le k}\binom Nj)`$. For all products it improves to $`N^{o(k)}`$ with growing $k$. | Elementary bound unconditional. Improved bound under EXT-UP | [Derivative expansion and fixed groups, (1)–(3)](upper.md), first published at `eee1f1a19408dcef5b491e0586e311188670bed7`. Check the order of the limits. |
| A second proof gives $`N^{O(k/\sqrt{\log(2+k)})}`$ for $`2\le k\le N`$. | EXT-CROSS alone | [Growing groups, (9)–(12)](rate.md). Check branch count, simultaneous factorizations, finite widths and unique sorted messages. |
| Every read-twice formula reduces to a single overlapping product with linear overhead. For fixed $k$ the worst exponent is equivalent up to constant rescaling to that for graphs of degree at most three. | Unconditional | [Clone weights and matching graphs, (16)–(17)](converse.md). The factorial enumeration in (17) is only for fixed $k$. |

All preprint-dependent conclusions above are conditional on the specific primary statements linked in their proofs. The arrow from an arithmetic circuit to a Boolean evaluation is cheap here. Replacing an arbitrary Boolean representative by the canonical one is precisely what is being priced. A separate supervisor observation concerns total output degree, which can be much larger than the smaller factor degree. That extension is left to its own audit.

## Closest evidence and limits of priority

* [Hrubeš, Theorems 1 and 7](https://users.math.cas.cz/~hrubes/PDFs/Mult.pdf#page=7) already gives VNP hardness of multilinearization from simple sources, including width-three affine products over the binary field. The reduction allows repeated uses across forms. The two-variable case of Theorem 7(iii) is easy there. The present restrictions control reads separately on two sides. The [earlier internal read-twice example](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/branches/tensor.md#read-twice-monotone-3-cnf) gives an alternative qualitative implication when combined with (16). The [previous CONTEXT example](https://github.com/amcnamara/research-complexity/blob/97175684e0add08803be1424e0215599b2826de0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-context/return.md) allowed cheap root redesign despite expensive tables.
* [Arvind, Joglekar and Srinivasan, FSTTCS 2009, Proposition 16](https://doi.org/10.4230/LIPIcs.FSTTCS.2009.2304), [preprint Proposition 4](https://arxiv.org/pdf/0907.4006v1#page=10), already use two read-once row and column formulas to realize the permanent by coefficientwise multiplication. That polynomial is the determinant in characteristic two. Here a graph state sum survives a lowest-degree extraction and a projection. [Arvind et al., Algorithmica 2022, Theorems 1.8 and 1.10, Section 2](https://doi.org/10.1007/s00453-021-00900-0) study multilinear terms and coefficient sums via scaled Hadamard products. [Brand and Pratt, ICALP 2021, Theorem 25](https://doi.org/10.4230/LIPIcs.ICALP.2021.38) study a differential operator on a determinant. Neither of those scalar tasks computes all coefficients of the reduced product as one formal output.
* [Forbes, Kumar and Saptharishi, Definitions 1.1–1.2 and Theorems 1.6–1.7](https://arxiv.org/pdf/1605.04207v1#page=6) address functional agreement at constrained formal degree and depths three or four, with an individual-degree condition at depth four. [Hakoniemi, Limaye and Tzameret, Fact 18](https://arxiv.org/pdf/2412.20114v1#page=22) records cube uniqueness. [Stapleton, version 1.0.0](https://zenodo.org/records/24735731) treats Boolean compilation and evaluation invariance. These facts are compatible with our cheap functional circuit and expensive exact representative. [GRID](https://github.com/amcnamara/research-complexity/blob/9ef75adcdb7945b5d330f9afded7ff617e97d1de/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/return.md) addresses degree slack and restricted domains of the graph polynomial itself. Our inputs are the product's own full cube.
* [Zhou v3](https://arxiv.org/abs/2611.38525v3) supplies the graph bounds, the integral crossing identity and the complete-graph recursion. [Brand et al., CCC 2026](https://doi.org/10.4230/LIPIcs.CCC.2026.11) supply the centered-star comparison. We use the former for derivatives with an unknown matching and the latter via bounded-degree routes. [Huang v2.1.0](https://zenodo.org/records/25536683) already gives another binary-grid projection. See the [scope check of the hierarchy formalization](https://github.com/amcnamara/research-complexity/blob/272fc07cc712ecef34af97d212dcfe8732d2cc4b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-synth/sources.md). A fixed-side threshold alone does not supply a growing-side rate. No external formal build was replayed.

**Priority remains open.** The program index, historical proof records, semantic paper search and academic graph were checked for read-once and read-twice multilinearization, Hadamard products, symbolic differentiation, graph contraction and functional bounds. The academic snapshot covered arXiv through 25 December 2026, S2AG CS v2 dated 10 November 2026 and July 2026 Crossref links. Reference and citing lookups included Hrubeš's journal DOI, arXiv 0907.4006, 1807.04496, 2602.11975, 2611.38525 and corresponding publication identifiers where available. Some conference identifiers were unresolved, Zhou had no resolved S2AG citation record, and the live OpenAlex citing query for Hrubeš was throttled. The primary versions were consulted directly. We claim no novelty for the external graph results, row and column intersection, cube interpolation or differentiation rules.

## Verification and replay

Run from the repository root. Lean used 4.19.0 with sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product
python3 -B "$d/slots.py"
python3 -B "$d/marked.py"
python3 -B "$d/reverse.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Markers Matching Glue
do
  "$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/$f.lean" || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [slots.py](slots.py) counts literal reads, enumerates monomial pairs and independently recovers full truth-table coefficients on the instances up to 16 inputs. On the binary square, 65,536 paired and 1,048,576 incidence expansion pairs both gave 16 retained terms. At the binary path the early erasure control gives zero. Tests include parallel edges, a triangle, an alphabet of three and all directed word routes through 256 sites.
* [marked.py](marked.py) compares unreduced polynomials in (1) with direct multilinearization for 100 pairs of circuits, including repeated inputs and canceled squares. There were 1,983 pairs of decorated shapes and 36 repeated-mark cases. It checks both kinds of grouping. [reverse.py](reverse.py) compares (14) with direct local reduction through binary degree four and ternary degree three, and checks (15) for sides two and three including integer multiplicities.
* [Markers.lean](Markers.lean) proves the monomial-pair identity in (1) with subtraction in a general commutative ring. [Matching.lean](Matching.lean) proves the grouping sum, uniqueness of the intersection sets and the union cardinality test. [Glue.lean](Glue.lean) verifies one interpolated pair for (16). The axiom reports for `marked_pair` and `group_sum` list `propext`, `Classical.choice` and `Quot.sound`. The reports for `least_degree`, `unique_lists` and `one_pair` list `propext` and `Quot.sound`. The full circuit arguments, asymptotic estimates and primary inputs remain outside these Lean checks.

**Next decision.** Independently check the two directions of (13) and the summation multiplicity in (9). For a better lower exponent, (17) isolates the cost of bounded-degree graph tensors. For a Boolean implication, a new premise controlling all functional representatives would be needed. No language lower bound follows here.
