# Do free names change the robust density?

**No.** At locality three, under the uniform law on distinct promised prints, the union still occupies $`2^{-\Theta(m\log m)}`$ when $`r=\Theta(m)`$ grows through multiples of 24 with $`r\le m/100`$. The same is true within each colour, even for the smaller union where **every free bit is in a name**. Each face is fully promised with arities fixed. Its answer requires real tree width at least $`2^{r/960}-1`$ on every tree of those free bits, allowing numerical root mean square error $1/3$ under fair data. The result is a candidate barrier for the [uniform obligation](../../../../../../OBLIGATIONS.md).

| Evidence | Change to the argument |
|---|---|
| [Face lemma](face.md) | A fixed positive fraction of each robust face has either many realized return dependencies or many possible edges after dropping a few equations. The proof allows changing addresses in both maps. |
| [Density](count.md) | A growing moment counts simultaneous edges, retaining the initial path conditioning. It also yields the two earlier rates across sublinear dimensions. All overlaps are charged. |
| [Name-only controls](names.md) | Each input selects a zero or one register with a single printed bit. The explicit packing already needs $`2^{\Omega(N)}`$ hits, yet one uniform family of $`O(m^3)`$ gates works throughout it. |
| [Worst-case projection](padding.md) | Even after deleting every exact high-width face at linear dimensions, a full smaller promise remains by constant-factor padding. This holds for uniform time and ordinary circuits. |
| [Arbitrary deletions](copies.md) | At error fraction at most $`2^{-\gamma m-m^\epsilon}`$ for fixed $`0\lt\epsilon\lt1`$, polynomial-size circuits imply exact polynomial-size nonuniform separators. The intact copy may depend on the circuit. |

Here $N$ includes all printed bits. The entropy constant $`\gamma\gt0.3`$ comes from the [source count](../bit-dense-control/density.md). The easy control still defeats a general conversion from small circuits to small width on restrictions. A small exceptional **fraction** can remove the controls. Removing them does not justify the conversion for the remaining inputs. No unrestricted time or superpolynomial circuit lower bound follows.

**Further decision.** The counting proof selects a different surviving background at each size. Does extremely accurate uniform prediction yield a uniform exact separator under a testable condition on which backgrounds are in error? Even an exceptional set consisting of a single adversarially selected error can spoil a particular fixed embedding. Neither existence of a background nor a nonuniform list of corrections provides the required uniform selection.

## Prior exposure, predictions and comparisons

I authored the [promoted trace](../bit-optional-statistic/maps.md) at `6a20926a8440bfc40285a8d1322b3b36aa9b92a5` and the [fixed-wiring approximation bound](../bit-dense-control/robust.md) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. I had already considered packing many free bits into one address as a possible way around charging separate feedback rows. Before comparisons I predicted the larger density $`2^{-O(m)}`$ by time reuse of a small number of address fields. The obstruction is the signed edge identity. A short active block has too few possible edges, even when a trajectory revisits a row many times. For mixed sizes, pinning all the long names separately would give unrelated approximations. The new argument instead samples common light assignments, charging each column by its possible edges. I recorded that test and the conditional counting refinement before checking them.

At `63340d947d06dfd1431412b5d22b70798451631e`, [the wiring projection](../bit-merged-terms/result.md#a-wiring-projection-at-the-same-locality) and [the circuit-value restriction](../bit-map-cost/projection.md#pullback-and-a-matching-family) already pack independent address bits into explicit paths. Their parity examples have a width-two tree, by passing partial parity. The [adaptive menu bound](../bit-growing-menu/matching.md) prices bounded-depth tests on such a cube. Here approximation is of the answer itself and trees may group all bits of one name. The [CIRCUIT comparison](padding.md#consequences-and-limits) distinguishes a small generated list of exceptional **words** from low probability under the chosen print law.

## External comparisons

* [Samuelsson and Troein, v3, 4 February 2003, equations (1)–(3)](https://arxiv.org/pdf/cond-mat/0211020v3#page=2) group node time series by pattern counts for cycle enumeration. See also the [published record](https://doi.org/10.1103/PhysRevLett.90.098701). [Marcus, Turner, Bunin and Derrida, v2, 1 May 2026, p. 5](https://arxiv.org/pdf/2603.01008v2#page=5) sum over pairs of configurations for the second moment of fixed points in sparse random networks. The [journal record](https://doi.org/10.1088/1742-5468/ae727c) is linked in the academic graph. Our lists are arbitrary ordered mutual pairs, with repetitions, logarithmic moment order, two separately conditioned maps, and missing equations. We bound a whole histogram by normalization without asymptotic saddle point assumptions.
* [Linial, Mansour and Nisan, 1993, Section 4.1 and Theorem 1](https://www.asc.ohio-state.edu/statistics/dmsl/Linial_1993.pdf#page=10) learn from low-degree coefficients using samples. Here a sample is simultaneous over all heavy assignments. The approximate object is a real table and we explicitly pay its ranks. The concentration premise follows from a conditional partition specific to the two maps.

Search terms included feedback and fixed points, random Boolean networks, moments and attractors, low-degree Fourier sampling and circuit approximation. I used program and local semantic searches, the papers index, the offline academic graph and primary PDFs. References and citing records were sampled under arXiv `2603.01008`, `cond-mat/0211020` and the corresponding journal identifiers above, and [the Fourier paper DOI](https://doi.org/10.1145/174130.174138). The graph reports S2AG CS-to-CS of 10 November 2026 with citing years from 2020, arXiv 316 with changes through 25 December 2026 and Crossref to arXiv from July 2026. The local legacy index reported staleness. Some citation and reference sets were empty. I did not assume equivalence between manuscript and journal versions. Coverage outside these sources and priority remain open. No external research claim is a premise.

## Verification and replay

These are author checks only.

* [controls.py](controls.py) checks a moving return on two adjacent words, 1,048,576 vertex cases across 32 name-only path prints with and without all arities raised to three, 48 nullary-padding cases including changed names, and 24 restrictions to read coordinates. The padding stress tests check edge statements even when the source conditions may fail. The tiny paths test the printing and edges, not asymptotic expansion.
* [moments.py](moments.py) compares 192 two-coordinate instances of (4) at orders one through three with enumeration of complete row functions weighted by their syntactic multiplicities. For four coordinates it checks each of 65,536 lists in 34,816 histograms in each of two omission patterns. Treating entries of one column as independent would fail on a repeated word.
* [loops.py](loops.py) matches the trace identity by full conditioned enumeration through dimension two and checks the ordered products with exact fractions through dimension 32. Larger traces are numerical diagnostics only.
* Under Lean 4.19.0 with trust zero, [Sample.lean](Sample.lean) proves a simultaneous sample bound, [Moment.lean](Moment.lean) the power sum, product normalization and type comparison, [Trace.lean](Trace.lean) the binomial minor and trace inequality, and [Padding.lean](Padding.lean) the endpoint and padding implications. The latter file's `tailHead` and `stopFirst` need no axioms. The other reported declarations use `propext`, `Classical.choice` and `Quot.sound` only. Conditional laws, the injection, partition, Fourier identification, rank, asymptotics, print counts and circuit substitutions remain hand arguments.

Run from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-names
T="$PWD/$D"
for f in controls moments loops; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Sample Moment Trace Padding; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
