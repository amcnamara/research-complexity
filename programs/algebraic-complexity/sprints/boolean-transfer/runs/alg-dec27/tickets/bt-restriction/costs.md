# Cost and scope of the common restriction

Use the [construction and notation](README.md). The probability and algebraic identities do not depend on a circuit lower bound.

## Size accounting

The number of printed input bits, or independent table variables, on side $s$ and alphabet $k$ is

```math
 N(s,k)=4k^2+4(s-2)k^3+(s-2)^2 k^4.
```

Write $`N=N(n,n)`$ and $`M=N(m,q)`$. The construction gives

```math
 \begin{aligned}
 m&=\lfloor n/3\rfloor,\qquad n=3m+O(1),\\[0pt]
 n/q&=\Theta((\ln n/p)^{1/4})=2^{O(\sqrt{\log n})},\\[0pt]
 M&=\Theta(m^2q^4)=\Theta(Np/\ln n)=N^{1-o(1)}.
 \end{aligned}
```

Each tile uses nine sites and eight internal edges. There are $`2m(m-1)`$ edges joining facing relays. All remaining edges are pinned. The $`n^2-9m^2`$ padding sites are unused. There are exactly $M$ live coordinates on the restricted cube. A live variable occurs once in the input substitution for the entire vector of outputs. Repeated use of that coordinate in a circuit, or in many monomials, remains possible. Other coordinates are constants. There are at most $`4m^2 qL`$ relay ones and $`4m^2 H`$ leaf ones in addition to one pinned row per padding site.

The choices are finite and can be made after sampling. For example, per query the permutation, all tuple matrices and boundaries take at most $`n^2\lceil\log_2(n^2)\rceil+Nw^2+2w`$ bits in a dense address. Checking prescribed transitions for all rows takes $`O(9Nw^2)`$ binary operations with elementary row multiplication, apart from indexing. The total numbers of candidate checks for data and relays are bounded by $`ML^4`$ and $`4m^2qLH`$, respectively. The fixed restriction can be recorded in $`N\lceil\log_2(M+2)\rceil`$ bits. These charges concern the description and local tests. They give no cost estimate for evaluating a weighted sum.

### A limit for the four-port construction

The [alphabet order in (1)](README.md) is tight up to constants **under two extra requirements at one interior logical site**. There must be one physical data site at which each of the four incident symbols by itself decodes the corresponding logical edge label. Every logical tuple must be represented there by at least one row satisfying prescribed nonzero input and output row vectors for each of the nine queries. The prescriptions must be common to all retained rows at this site. Allow the site, vectors and decoders to be chosen after inspecting the queries.

Fix those choices first, and let $b$ be a candidate logical alphabet. The four decoders, with a possible invalid symbol, partition the eligible physical rows into $`b^4`$ disjoint cells. Their total size is at most $`n^4`$. At least half have size at most $`2(n/b)^4`$. For each such cell the chance of no good row is at least

```math
 (1-p)^{2(n/b)^4}\ge\exp(-4p(n/b)^4)
```

for $`p\le1/2`$. For $`b\ge2n(p/\ln n)^{1/4}`$ this is at least $`n^{-1/4}`$. Different cells use disjoint sets of independent tuple matrices. Full coverage therefore has probability at most $`\exp(-b^4 n^{-1/4}/2)`$.

Any feasible $b$ is at most $n$. There are at most $`24 n^3(2^w-1)^{18}(n+1)^{4n}`$ choices including the port permutation, site, alphabet, vectors and decoders. In the stated regime $`b^4n^{-1/4}\ge n^{15/4-o(1)}`$, so the union bound tends to zero. This comparison permits adaptive selection of those data after the draw. It imposes no upper bound on general coordinate projections using other ways of encoding labels or keeping the scalar coefficients nonzero.

## Which complexity transfers?

**Boolean outputs.** Fix any successful draw. A circuit for one observation on every physical mask restricts to a circuit of at most the same size for the logical parity bit, allowing constants and fan-out. The same holds for a shared circuit producing the nine bits by retaining one output cone. A circuit computing only their Boolean OR also restricts to parity, since all the bits agree there. More generally this holds for a decoder with distinct correct endpoint values on the all-zero and all-one reply vectors.

The same restriction works for an evaluator taking query descriptions as extra inputs if its guarantee covers this hardwiring on every mask. Hardwire the orders, matrices and boundaries to constants, then apply the coordinate map. This argument uses nonuniform choices. It does not choose the restriction from the input mask. The address cost above applies if descriptions are charged separately. Sharing gates between queries cannot increase the restricted size. The conclusion is one copy of a lower bound, with no factor of nine. Binary fan-in, depth upper bounds, the number of uses of an individual input coordinate and syntactic disjointness at products are preserved or decreased by these substitutions.

All $M$ logical variables are essential. Extend the tuple of any one variable to a labeling and select only the corresponding row at every other site. Switching that variable alone toggles the answer when the remaining entries at its site are zero. A binary Boolean gate circuit with ordinary variable and constant inputs thus needs at least $`M-1`$ gates in the relevant cone by connectivity.

For a larger implication, restrict the logical grid further to side and alphabet $h$ for any $`2\le h\le\min(m,q)`$. Keep an $`h\times h`$ corner, pin all unused edge labels to zero and give each deleted site exactly its pinned row. At retained sites give each consistent tuple its smaller variable and forbid all other rows. This second read-once map preserves every labeling uniquely. For any sufficiently large $h$, taking $`n=2h^2`$ suffices. Thus polynomial-size Boolean circuits at each sufficiently large even side for some successful hardwiring would place ordinary diagonal grid parity in $`\mathrm P/\mathrm{poly}`$. By the [parsimonious grid reduction](../bt-decision/language.md#two-rows-versus-three) at `e10ceee89ea2b9c6fbcb4f1840b2114fda75cb2f` this would imply $`\oplus\mathrm P\subseteq\mathrm P/\mathrm{poly}`$. The implication also applies if the fraction of hardwirings admitting such circuits exceeds the failure bound (2) at each size. This supplies no superpolynomial Boolean lower bound.

**Exact formal sums.** The substitutions send affine input forms to affine forms and require no new arithmetic gates over $`\mathbb F_2`$. This applies to exact shared arithmetic DAGs and their individual output cones. The formal degree drops from $`n^2`$ to $`m^2`$. Each target variable has a nonzero first derivative. The derivatives are linearly independent because different missing sites give disjoint monomial supports, and the other endpoints determine the missing tuple at a fixed site. Thus even with free affine leaves an exact circuit needs at least $`M-1`$ binary gates. Indeed the derivatives of a polynomial in $t$ affine forms span dimension at most $t$ by the chain rule, and a connected single-output circuit with $s$ binary gates has at most $`s+1`$ distinct input leaves.

**Full input dependence.** A separate test strengthens these linear bounds to $`N-1`$ except on an additional event of probability at most $`N e^{-n/512}`$. Fix any physical variable, extend its tuple to labels on all the edges, and vary just one edge disjoint from its site. Condition on all matrices outside the two ends of that edge. Across the $n$ choices the two endpoint tuples use fresh, distinct matrices. In each query the product is uniform invertible even with the intervening factors fixed. For the nonzero boundaries the contraction equals one with probability $`2^{w-1}/(2^w-1)\ge1/2`$. Thus a common coefficient one in all nine products occurs with probability at least $`1/512`$ per independent choice. Union over all variables. On success every physical variable lies in a retained monomial of each output and the same singleton test gives dependence for the Boolean OR. The disjoint derivative argument applies to each formal observation on the physical grid as well. This counting argument alone gives only a linear bound.

For a stronger **external implication**, apply the second restriction with $`h=\min(m,q)=n^{1-o(1)}`$. The [November 2026 grid preprint, Theorem 1.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex#L40-L77) states the diagonal formal lower bound $`h^{\Omega((\log h)^{1/12})}`$ over every field. Taking that result as a premise gives $`n^{\Omega((\log n)^{1/12})}`$ for each exact formal observation and hence the shared nine-output circuit. In its degree-component border model first extract degree $`D=n^2`$ of each approximant, then substitute. The extraction costs $`O((s+1)(D+1)^2)`$ binary arithmetic gates for size $s$, by convolution of degree components. The subsequent map to target degree $`h^2`$ is linear on coefficient vectors and preserves the closure implication. This is [Lemma 2.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/models.tex#L20-L50). That polynomial cost is absorbed by the displayed rate. Substitution before extraction could mix other degrees into the target via constants.

The [external formalization scope](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/379.md) reports a qualitative exclusion of polynomial degree-component border size for the square grid. It omits that explicit exponent. The application here is conditional on the respective external statement. The external Lean build has not been replayed here.

For the specific arithmetization $`1+\prod_{j=1}^9(1+F_j)`$ of OR, the formal restriction is $`Z+Z^8+Z^9`$ with $`Z=Z_{m,q}`$, by characteristic two. Extracting degree $`m^2`$ recovers $Z$ with polynomial overhead. A circuit required only to agree on Boolean inputs could already replace $Z$ by $`Z^2`$, deleting this degree. Thus the exact formal conclusion requires an actual formal output guarantee.

## Why this leaves the randomized decision guarantee intact

The order of quantifiers is important. With high probability over the draw, **there exists** a draw-dependent coordinate map that works on **all** logical masks. There is no comparable high-probability claim for one map specified before the draw. For a predetermined map, test any fixed singleton witness mask on the logical grid. On its fixed image, condition on all orders, matrices and left rows. Each independent uniform nonzero right column can give bit one with probability at most $`2^{w-1}/(2^w-1)`$. Thus even passing this one test simultaneously has probability at most $`(2^{w-1}/(2^w-1))^9`$.

Every successful draw also has a mask where all nine bits miss existence. Free two labels on a single logical edge, pin all others and enable just the projected tuples. There are exactly two witnesses. Their two physical lifts give nine zero bits on a YES input, as does the empty logical mask on its NO image. This bad input can depend on the draw. The [parent bound](../bt-interleaved/README.md) concerns a fixed input before the sampling. Conditioning on nonzero boundary vectors can only increase its one-query hit probability because a zero vector forces a miss. Without the conditioning the two events of a zero boundary per query cost at most $`18\cdot2^{-w}`$ in the restriction probability by a union bound.

The actual existential predicate remains monotone under a positive coordinate restriction. On our subcube it gives logical existence by the bijection. Parity decreases from one to zero when the second witness above is enabled. Thus this restriction cannot transfer parity to that predicate. A sampled OR circuit may err on such a pair. An averaged success guarantee, or a decision threshold applied to acceptance probabilities and correct on every input, gives no exact sampled circuit on that whole cube.

**A different distribution can succeed without the common projection guarantee.** Independently replace each conditioned parent query with probability $`1/32`$ by one with all identity matrices and orthogonal nonzero boundaries. This is a legal zero observation at width at least two. At the stated parent width each modified call still hits every fixed YES with probability at least $`31/256`$ by [the parent estimate (2)](../bt-interleaved/README.md#parameters-and-result). Nine calls have one-sided error at most $`(225/256)^9\lt1/3`$. But with probability at least $`1-(31/32)^9`$ there is an identically zero output, which makes any simultaneous restriction to a common nonzero polynomial impossible. This tests the claim about all nine individual outputs. It gives no obstruction for their OR alone.

## Attribution and verification

The [original subgraph projection](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/models.tex#L51-L62) and [projection to a minor](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/coda.tex#L115-L155) of *Paths, trees and grids separate Valiant's hierarchy*, revision `25d68c071b4859f800ddbe07a3d51f37830104d2`, pin edges and enforce unique local routing in an unweighted host. The generic minor guarantee asks that the target alphabet raised to half the maximum degree, rounded down and at least one in the exponent, fit the host alphabet. At degree four this sufficient condition is $`q^2\le n`$. Our particular tile keeps four ports separate. More importantly, the host coefficients in (3) can vanish and the same rows must work in all nine products. The row prescriptions and private choices address that difference.

The [program comparison](../bt-synth/sources.md) at `272fc07cc712ecef34af97d212dcfe8732d2cc4b` records the formal degree and closure conventions. The [grid verifier reduction](../bt-decision/language.md) above establishes unique extension for ordinary wires, padding and crossings. The [archived tensor comparison](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/tensor.md) explains why forcing a representative on the Boolean cube is a separate issue. For the variable-occurrence convention compare [Aravind and Joglekar, Definition 1](https://arxiv.org/pdf/1508.06511v1#page=2), [FCT 2015](https://doi.org/10.1007/978-3-319-22177-9_8), and [Hrubeš and Joglekar, STACS 2025](https://doi.org/10.4230/LIPIcs.STACS.2025.53). Their host is the determinant. We use read-once only for the number of input coordinates occupied by each target variable.

The program, archive and academic searches covered grid projections, tensor network reductions, graph minors and read-once projections. Stale local history vectors required lexical fallback. The offline graph used the CS snapshot of 10 November 2026, Crossref–arXiv links from July 2026 and arXiv updates through 25 December 2026. Reference and citation checks for the determinant comparisons included the preprint and published identifiers. The external grid release was checked at the pinned source, with incomplete offline citation coverage. Novelty and independent verification of this restriction remain open.

[Projection.lean](Projection.lean) works over a commutative semiring, so it permits both formal variables and their Boolean-field evaluations. The external label tuple map is supplied with shared edge labels. After omitting pinned and forbidden coordinates, `read_once` proves injectivity at each data site, `unique_lift` proves uniqueness of all spoke and leaf labels, and `projection` sums the surviving weights along a prescribed trajectory. It is used once per query with unchanged tag and leaf maps. The proof that the grid implements these premises, the probability estimates, the counting limit and the complexity applications are by hand. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports no axioms for `read_once`, only `Quot.sound` for `unique_lift` and `propext`, `Classical.choice` and `Quot.sound` for `projection`.

[controls.py](controls.py) checks both tile layouts for all even sides from 6 through 30, including all padding residues. It also checks 5,174 [band intervals](bands.md) across the two coordinate lists. On a logical square of side three with two symbols and two tags, it checks 9,216 local combinations, finding one completion each for 64 tuples including all boundary types. Distinct relay inputs deliberately share leaf values. A negative control gives two completions if the same relay input admits two different values. It also enumerates the invertible actions in widths two and three. Each prescribed pair of nonzero rows is realized by two and 24 matrices, respectively. These finite checks do not establish the asymptotic probability.

Replay from the checkout root with `packages` set to the built Lake packages directory.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction
python3 -B -Werror "$d/controls.py"
node graph/github_math.cjs "$d/README.md" "$d/costs.md" "$d/bands.md"
file="$PWD/$d/Projection.lean"
packages="$HOME/Workspace/math/.lake/packages"
(cd lean && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```
