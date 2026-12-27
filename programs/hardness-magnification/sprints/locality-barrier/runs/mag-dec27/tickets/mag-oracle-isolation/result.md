# Isolation on two overlapping partitions

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** The high-girth residue example is settled. With weight modulo three on both sides, **every** table has binary isolation degree at least $`(1/3-o(1))N`$. At the positive zero table this is sharp to leading order, even with the extra bucket parities. **The question for two unrestricted four-valued partitions remains open.**

## Model and decision

Use $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`B=\Theta(n^4\log n)`$ and $`L=N/B`$. The positives $Y$ are exactly tables computed on their addresses with at most $s$ unit-cost binary AND or OR, unary NOT and constant gates. Inputs, output choice and fanout are free. On each of two fixed partitions into $`O(L)`$ parts of size at most $B$, each part gives an arbitrary fixed report in at most four values. The reports are simultaneous, on raw positions only. There are $`2N`$ position occurrences across the two partitions if each part reads its entire word once. The two bits encoding a report need not be separate readers in this accounting.

Let $A$ be all reports. The number $`I_A(x)`$ is the least total binary polynomial degree representing the point indicator of $x$ on the **whole** answer fiber through it. Write $`D=\max_{x\in Y} I_A(x)`$. The positive may depend on the entire pair. The proof may change arbitrary table positions after choosing it. Those changed tables need not be positive.

| Reports or assumption | Isolation consequence | Evidence |
|---|---|---|
| Weights modulo three, $q$ parts total | $`I_A(x)\ge N/3-O(\sqrt{N(q+1)})`$ for every $x$ | [Character products, (1)–(5)](residues.md) |
| Weight modulo odd $d$ on one part of length $m$ | Exact degree $`\lfloor m/d\rfloor`$ at zero | [Interpolation, (21)](interpolation.md) |
| One arbitrary partition, other through bounded-order abelian sums | $`D=\Omega(L\log H)`$ | [Disjoint changes, (6)–(7)](hybrid.md) |
| Both sides through exact counts, including bounded class histograms | $`D=\Omega(N/(n\log n))`$ | [Disjoint directed cycles, (8)–(12)](cycles.md) |
| Independent uniform entries in the first partition's truth tables | With probability $`1-\exp(-\Omega(L))`$, every second partition and choice of reports has $`D=\Omega(L\log\log n)`$ | [Fractional faces, (13)–(15)](faces.md) |
| Arbitrary reports on both sides | $`D=O(L)`$ requires $`\sum m_{ij}^2=O(NB/H)`$ for the intersection sizes and the directional restriction bound on **each** side | [Clusters, (16)–(17)](concentration.md) and [entropy, (18)–(20)](entropy.md) |
| One arbitrary partition, other through $`H^\alpha`$ signed thresholds per part and one bounded-order abelian sum, fixed $`0\le\alpha\lt 1/3`$ | $`D=\Omega(L\log H)`$, improving without the sums to $`\Omega(LH^\gamma)`$ for fixed $`0\lt\gamma\lt(1-3\alpha)/2`$ | [Thresholds, (22)–(24)](thresholds.md) |

If further polynomial observations and free decoding decide membership exactly on every table, at each positive $x$ their degrees on its frozen transcript must sum to at least $`I_A(x)-O(H)`$. Multiply their agreement indicators and add linear tests separating $x$ from the other positives, using $`\log_2\lvert Y\rvert=O(H)`$ by gate descriptions. See [the transcript bound (4)](residues.md#applying-the-product-bound). As $`H=o(L)`$, every superlinear bound in units of $L$ excludes total extra degree $`O(L)`$.

**Ordinary gates.** The [supervisor's separate affine restriction, (3)](../../reports/2026-12-27-115444-residue.md#what-transfers-back-to-raw-observations) at `7b1f09bd24a51702b7add137f754a7c80570e3b7` gives $`g+r\ge D-O(H)`$ for a fixed raw vector, free affine processing, $g$ shared nonlinear binary gates and $r$ further ordinary bits seen by the decoder. This uses one affine condition per paid gate on the chosen path. The same report gives a stronger gate inequality for computed inputs to sums of powers of one fixed odd prime. That assertion and the [fixed-width state result](../../reports/2026-12-27-120944-states.md) at `723efe5d396f9eea54ccd34b8026e0693660f09b` are supervisor work. The degree price here by itself does not count physical gates.

## What the obstruction changes

The [old control](../mag-oracle-simultaneous/overlap.md#a-control-for-overlapping-affine-spaces) at `80f3e8936850fe850b3062c1ad2e77e42356b42a` has girth $`g_0=\Omega(n/\log n)`$. On $`M=O(L)`$ moving positions a global affine flat preserving the vertex residues has dimension at most $`M/g_0=o(L)`$. The [zero-sum count](../mag-oracle-simultaneous/overlap.md#disjoint-toggles) certifies a large fiber without certifying high isolation degree at a specified point. A large fiber alone could even have a point separated by one coordinate.

The new argument expands the fiber indicator in $`\mathbb F_4`$ into at most $`3^q`$ products. One choice of nonzero weights agrees with each product on about a third of the coordinates. After multiplying by a putative low-degree isolator and summing with reciprocal weights, every term cancels at a coordinate absent from its monomial. The coordinate may differ for every term. A single point cannot cancel. This calculation never has to compose local flats. Keeping the old $`O(L)`$ parities subtracts at most $`O(L)`$ in degree.

**Remaining decision.** The dispersion test permits simple incidence graphs. The directional restriction test can already vanish for weight modulo three, where direct product cancellation works. A distinct next test is whether every deterministic left coloring that evades (18) admits restrictions preserving its answer by a bounded-order sum on many positions private at both endpoints, with few enough discarded positions for the argument of (24). No such implication is established. The arbitrary other side may distinguish exchanges of equal-weight bits, and after switches it need not have a short expansion. No general counterexample with degree $`O(L)`$ on every positive is known here. This work does not establish an unrestricted circuit bound or a class separation.

## Attribution and verification

The [supervisor's isolation note](../../reports/2026-12-27-113944-isolation.md) at `cc1ad9245acad3c1fdebb334a6cfa50b6db48220` supplies the affine lookup, product identity, monomial mass method and the one-partition comparison. The earlier [sampling argument](../mag-oracle-simultaneous/five.md#sampling-one-inexpensive-background) at `80f3e8936850fe850b3062c1ad2e77e42356b42a` supplies the local approximation used in (14) and (19). The index also located [LOCAL's degree for one distinct list](../mag-local-reverse/degree.md) at `6c541067a98033c7425e02d6a9352ecb87347b35`, which prescribes zeros on lists with repetitions.

* [The independent partition review](../mag-check-isolation/review.md) at `a291271b940342f36350c66de662764c88bad466` confirmed (1) and the two-partition case of (7) by hand at `16c4696e214f632a22023756ccbf34d407c033d4`. It excludes the extended exceptional sets, sharpness and decision transfers.
* [The independent count review](../mag-check-counts/review.md) at `cbe5dad14e969ee505cc0faab07cfe682cac2a69` confirmed the two-partition exact-count cube in (8) by hand at `ccec1445f87b2a549af43513b32a58ef7c1762ff`. Both reviews concern their pinned claims only. The additional bounds remain hand candidates.
* [Hansen, Section 3.1, Lemma 6 and Propositions 7–8](https://www.cs.au.dk/~arnsfelt/Papers/depthreduction.pdf#page=5) records the classical modular Fourier expansion and its circuit conversions. The [review's prior comparison](../mag-check-isolation/review.md#what-earlier-results-supply) identifies a qualitative linear-degree deduction from Grolmusz and Tardos, Lemma 11. Here the agreement estimate keeps the degree of a multiplier without charging its number of terms and yields the specific coefficient. [The cycle sources](cycles.md#scope-and-sources) cover the directed-girth and bias comparisons. The signed restriction uses [Erdős, Theorem 1](https://www.renyi.hu/~p_erdos/1945-04.pdf#page=1).
* Index searches included polynomial isolation, sparse positive fibers, modular circuits and directed cycles. Academic coverage was partial, with S2AG CS from 2026-11-10, selected arXiv metadata through 2026-12-25 and Crossref links to arXiv from 2026-07. A broad search hit the temporary storage limit. Narrower title and identifier searches resolved arXiv 0809.4690, while the Naor–Naor journal DOI had no local citation match. The direct ECCC mirror was intermittently unavailable. Priority is unresolved.

[Finite controls](checks.py) compute binary isolation by the span of all squarefree monomial evaluations in increasing degree. A two-by-two grid with three parallel positions per cell had 27 residue fibers. Of 4,096 points, 3,934 cost four and 162 cost five. One added parity lowered the degree by one at 3,600 points and by zero at the others. All 65 odd-modulus zero prices and 480 coefficient matrices matched (21). At length four the even-modulus parity control costs three. All 768 small count orientations obeyed the packing lower bound, strictly in 12 cases. Four disjoint switches in the four-by-four count example attained degree four. The tests also covered 256 colorings, 256 selection rules, 1,024 instances of support and isolation duality and 224,000 signed thresholds.

[Product.lean](Product.lean) checks the weighted cancellation and degree obstruction given the expanded terms and agreement sets. [Switches.lean](Switches.lean) checks the count-preserving substitution, origin preimage and degree implication given balanced disjoint switches. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reported only `propext`, `Classical.choice` and `Quot.sound` across these lemmas. Character expansion, probabilistic choices, graph packing, paid constructions, entropy estimates and decision transfers remain outside these formal checks.

Replay from the checkout with the sibling Mathlib cache.

```sh
d=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-isolation
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Product.lean" &&
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Switches.lean")
```
