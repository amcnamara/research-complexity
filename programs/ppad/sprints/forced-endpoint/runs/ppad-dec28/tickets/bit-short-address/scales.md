# Witnesses, signs and the size of the grid

GEOMETRY · 29 December 2026 UTC · Scope and checks for [the short-address obstruction](address.md)

## Prior signed construction

The broad signed planar correspondence has direct prior art. [Kontogiannis, Panageas, Pollatos and Yan, arXiv:2609.23879v3, 26 October 2026, Section 4](https://arxiv.org/pdf/2609.23879v3#page=19), in particular [Lemma 4.3 and equations (20)–(21)](https://arxiv.org/pdf/2609.23879v3#page=23), give a polynomial-size Boolean colouring with one interior full triangle per sink and per noncanonical source. Their graph retains mutual edges other than loops with the same normalized initial conditions. Their crossing rule can change path pairings. The local adjustment at the lower left absorbs the initial source.

For the discrete signs, take the vertices in their displayed order of colours $0,1,2$. Relative to the first vertex, the two vectors for a source are $`(-\sigma,\sigma),(-\sigma,0)`$, with determinant $+1$. For a sink they are $`(-\tau,\tau),(0,\tau)`$, with determinant $-1$. The direction signs have square one. Compare the two discrete vertex matrices in [their Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28). Swapping two colour names aligns these determinants with the convention here if the boundary names are swapped too. Their anchor $`(9u+3,9u+3)`$ for vertex $u$ also gives a constant-size candidate patch. A common bit recovered by decoding endpoints is already implicit in this comparison. These are observations about the discrete colouring only.

That construction does not assert the length-only template, one raw slot per description bit, near-linear total wires and fixed depth tested here. Nor is its boundary the triangular boundary used in [the parent grid](../bit-simplex/geometry.md). The present claim concerns those costs and the address supplied to a verifier. No priority is claimed for the broad correspondence. The cited preprint is a comparison, with no external analytic premise in this proof.

## Four different costs

**1. A supplied location.** In the parent grid with $`M=2^\ell`$, a full triangle has least horizontal coordinate

```math
X=24M+16j+e,\qquad 0\le e\lt16 .
```

The tile index is $`\lfloor(X-24M)/16\rfloor`$. The half $`[X\ge32M]`$ is its top bit, literally bit $`\ell+5`$ of $X$ counting from zero. In the parent trace placement the remaining endpoint bits are also a fixed block of $X$. Reading this half from an already valid witness needs no label call. Verifying fullness and sign uses the labels of its three vertices. Extracting all $m$ projected digits costs $O(m)$ bit access with a fixed projection. These statements give no method of obtaining a valid address. The obstruction allows any supplied address for each instance and counts the extra information that address can carry even at a **fixed** target.

The full grid has two coordinates. An arbitrary triangle somewhere on the mesh has a general code of $`2(\ell+6)+1`$ bits. The diagonal placement has a shorter code of $`\ell+9`$ because one tile index fixes both coarse coordinates. Only this latter kind of address count is needed in the question. The proof allows arbitrary patches at that count. If instead a verifier receives an unrestricted row as well as a projected column, it must charge both. At $`\ell=m+O(\log m)`$ the theorem then forces large conditional information in the extra coordinate, without excluding such a two-coordinate placement. In detail, if an $`\ell`$-bit column projects to the endpoint, its conditional entropy given target and shift is at most $`\ell-(m-3)`$ on average in the probe family. Apply the cell bound at each fixed target and average. After also fixing the column, the row must still have $`\Omega_d(m/(\log\log m)^{d-1})`$ conditional entropy on average, since the remaining offsets and labels supply only constantly many bits. This excludes even a polynomial list of prescribed rows per column.

**2. The labelling circuit and the print.** Let $G$ be the number of logic gates and $R$ the number of predecessor ports. In the [parent format](../bit-layout-size/size.md#full-print-and-the-decision-restriction), $`W=R+2`$ including both outputs. With $N$ slots and identifier width $p$ sufficient for all names and arities, the complete specialized print length is

```math
B=|\mathrm{header}|+N+(2+p)G+pR+2p.
```

The header specifies lengths and does not contain computed facts about the instance. One can use $`p=O(\log(\ell+N+W+2))`$ after the parent's fixed padding for repeated arguments. In particular $`B\ge W`$ and $`N=\Theta(m\log m)`$. For $`\ell=m+O(\log m)`$ an explicit near-linear print would imply the excluded near-linear wiring. If the new circuit is evaluated at $q$ specified vertices one may use $`O(q(G+W+\ell+N))`$ elementary operations with indexed access, or polynomial overhead on a bit machine. Copying a complete circuit for every possible address multiplies physical cost. The [witness argument](entropy.md) avoids assuming those copies are available cheaply.

There are two instructive ways around a hypothesis.

* With one slot per bit and the same depth requirement, the [parent trace construction](../bit-fixed-depth/expanded.md) uses $`\ell=O(m\log^3(m+1))`$, $`O(m\log^4(m+1))`$ wires and $`O(m\log^5(m+1))`$ printed bits. The geometric endpoint word includes its verified trace. Its address exceeds the budget here.
* With $`\ell=m`$, let the compiler **change predecessors using the supplied names**. At each of the four evaluation sites for $S,P$ and their compositions, a row can directly read its named pair. Supply its four truth values as constants. This is a constant-depth computation with $O(m)$ wires across all map evaluations including repeated names. Use the [dyadic AND construction](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) for all comparison suffixes and borrow prefixes. Each scale uses at most $O(m)$ wires and each prefix combines at most $`O(\log(m+1))`$ ready intervals. Subtraction of the two sparse constants and the fixed number of comparisons take $`O(m\log(m+1))`$ wires and constant depth. Equalities, port selection, offsets and the fixed tile table then give **the same labels** as the original layout on every vertex, including mixed and disconnected cases. The entire gate list fits in $`O(m\log^2(m+1))`$ bits with polynomial-time generation. This variant uses the description to generate the wiring, so a name change can alter an identifier outside its input slot. It is a control for the template assumption.

**3. Boundary and scale.** For a counterclockwise oriented triangular face count each directed edge with labels $`1\to2`$ as $+1$, each $`2\to1`$ as $-1$ and the others as zero. The sum is precisely the signed full-face indicator, by inspection of repeated and distinct labels. Summing over a patch cancels each interior edge with its reverse. On the entire parent triangle the base has a single positive transition and the other sides contribute zero. On a tile the $64$ perimeter labels suffice for its signed charge. Compare [the relative boundary calculation](../bit-relative-boundary/decision.md) at `e71d3d57dbaef663bfa9eed7e290b913542a1a67`, which counts a different label pair.

For a region with $P$ perimeter edges, $P$ label evaluations and a signed counter of $`O(\log(P+1))`$ bits suffice on a given boundary traversal. With a polynomial-size explicitly accessible boundary this is polynomial work. A succinct side length with $`\Theta(m)`$ digits can make that traversal exponential. In particular the whole outer boundary is known here, but reading an interior seam of length $`\Theta(2^\ell)`$ by this method has exponential cost. A polynomial observation budget and a polylogarithmic one have different implications in [the short-address theorem](address.md#if-the-observation-budget-grows). The perimeter estimate is an upper bound for this procedure, with no general matching lower bound asserted.

A mesh with only polynomially many faces in $m$ cannot realize all multiplicities. For $`m\ge3`$ write vertices as $`(c,H,z)`$ with $m-2$ payload bits and use

```math
S(c,H,z)=(g(z),1,z),\qquad P(c,H,z)=(0,0,z).
```

The only edges are $`(0,0,z)\to(g(z),1,z)`$. With $g=0$ there are $`2^{m-1}-1`$ genuine answers, all blue. Taking $g$ to be the first payload bit gives mixed examples at the same scale. Both have valid sources and locality at most two. An explicit list of a mesh of side $`64\cdot2^\ell`$ instead has $`\Theta(4^\ell)`$ entries. A traversal polynomial in that explicit length need not be polynomial in the succinct print. The short-address bound measures gate wiring in terms of the original word length, without billing the succinct representation for this entire mesh.

**4. Cancellation and soundness.** The short-address proof even tolerates neutral pairs *within* a constant-size tile if its nonzero charge always decodes to a genuine endpoint and every endpoint has such a tile. In that variant use the supplied tile with a perimeter test. A neutral tile need not certify any answer. If cancellation is allowed **across** tiles while only a global signed sum is constrained, this local soundness condition can fail.

For example at $m=3$ the mixed example above has edges $`0\to2,\ 1\to7`$, with a positive and a negative blue answer and a positive red answer. Its right signed sum is one, just as for the unique red example $`S=4,\ P=0`$. Replacing the predecessor's first bit by $g(z)=z$ in the mixed example gives $`0\to2,\ 5\to7`$. Its two red answers cancel and its right signed sum is zero, just as for $`S=2,\ P=0`$. The literal side of a supplied face can disagree in each pair of examples even though the signed totals agree. Conversely, with exact correspondence on a promised graph **every** full triangle supplies the correct colour, regardless of sign. Once the colour in the main lower-bound family is fixed, its colour decision alone is constant. None of the arguments lower-bounds unrestricted decision time.

## Evidence

I authored the four earlier GEOMETRY constructions. I predicted the obstruction before the fresh comparisons and recorded the subsequent predictions for the joint record, short-cell encoding, unique-target test and adaptive replies before testing each. The older bounds and new tests share an author. Independent review remains open. The [comparison proof](entropy.md#provenance-and-checks) gives its own source and test details. The academic snapshot there found 24 S2AG citations and one Crossref citation under arXiv:1107.3127 with no outgoing references, and did not resolve the SODA DOI. The signed construction's arXiv and DOI records gave no citation edges. The inspected primary statements, including the layer convention in the SODA text, determine the comparison. Editions and indexing remain incomplete. Priority is open.

* [Probe.lean](Probe.lean) proves the source equations, entire edge classification, both signed endpoint sets, target test and one-bit failure. Lean 4.19.0 reports `propext` and `Quot.sound` for `start` and `edges`, also `Classical.choice` for `signed`, `probe` and `mismatch`.
* [Decoding.lean](Decoding.lean) verifies the deterministic replay of a response trace, change at an originally queried site, recovery from a cell and its free bits, and stability of each free direction. `trace_determines` and `free_is_stable` use `propext` only. `frozen` and `recover` use `propext`, `Classical.choice` and `Quot.sound`. Entropy, the circuit-to-cell conversion, partition theorem, path sum, whole-grid transfer and size estimates are hand arguments or specified external results.
* [geometry.py](geometry.py) enumerates both colours, every target and word pair, and every shift for $`1\le n\le3`$. It checks complete reciprocal relations including loops, literal columns common across shifts, and $3344$ target patches with $456$ matches. On the matches it performs $2576$ flip tests using fibres of size four or alternating sizes one and seven. Each uses the same adaptively selected sites on the altered input, checking the original replies cannot persist. The artificial relocations test the proof interface. No small uniform encoder is claimed for them. It also checks the perimeter identity on all $27$ tile words, $120$ blue and mixed control patches, and reruns nine whole meshes and the forbidden midpoint control of [the parent](../bit-simplex/geometry.md#subdivision-and-a-wrong-bit-control).
* [cells.py](cells.py) tests $576$ selected codes over $472$ joint predicates and $2320$ cells on four-bit data. All $392$ free positions counted with multiplicity were stable. It checks that the recorded cell and remaining bits determine the original word and that the integrated terminal charge bound holds. The partitions are small synthetic examples without any claimed asymptotic efficiency.
* [controls_test.py](controls_test.py) compiles the description-specific variant and checks the full binary gate records. Four complete three-bit meshes give $527364$ vertex comparisons including the two pairs of cancellation examples. There are $5040$ additional comparisons at widths $5,9,17,33$ against the fixed template. The two shifts at every such width produced different predecessor lists. At width $33$ and shift one the specialized version had depth $27$, $12146$ predecessor ports plus two outputs and $198797$ printed bits.

Use the sibling revisions below for replay. Tests use the Python standard library and the pinned Lean release.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-short-address
git diff --exit-code 64e8ee8daecb756571a0202b1e0dd341d5f2e679 -- "$d/../bit-simplex"
git diff --exit-code fc7fbee0eed0741af8fab4080cbd5aa20e458783 -- "$d/../bit-shallow-labels"
git diff --exit-code fb38b43bb3e34507fe11fd3ff4cc755fd9401aab -- "$d/../bit-layout-size"
git diff --exit-code 24897175d8980cc7ca1ac318926b33648a3f3801 -- "$d/../bit-fixed-depth"
(cd lean && ~/.elan/bin/lean "../$d/Probe.lean" && ~/.elan/bin/lean "../$d/Decoding.lean")
python3 -B "$d/geometry.py"
python3 -B "$d/cells.py"
python3 -B "$d/controls_test.py"
node graph/github_math.cjs "$d/address.md" "$d/entropy.md" "$d/scales.md"
```
