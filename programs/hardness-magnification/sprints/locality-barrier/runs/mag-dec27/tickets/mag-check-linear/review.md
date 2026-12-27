# Independent check of the finite randomized bound

**Confirmed.** For every integer $`n\ge48`$ and $`N=2^n`$, the assigned decision requires $`1000g\ge2001N`$. The outer input is the complete $N$-bit truth table of a function on $n$ variables. It is YES exactly when that function has a deterministic circuit of size at most $n$. At both levels each physical binary AND, binary OR, unary NOT and constant gate costs one. Inputs, output designation and fan-out are free. The outer law chooses a deterministic one-output DAG independently of the input, with size at most $g$ for every draw. Sampling and description are free. The rejection bound on each YES table is $`1/128`$ and the acceptance bound on each NO table is $`2^{-36}`$.

The source is `mag-synth` at `299f3dd4b5eab629908470ef8a76f72a9c746abb`. I checked [the finite argument, sections 1–3](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/probability.md#1-which-certificates-use-sparsity) and the [forest and probe premises](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/linear.md#dependence-on-the-forest-construction). Both SHA-256 hashes match the pin. This verdict excludes the other cases and files in the default snapshot.

I had reviewed the affine image, depth, shared query and one-sided row arguments in this run and had seen its background and linear-bound leads. I froze that exposure and tests of neighboring labels, selective masking, simultaneous seeds and shared gates before reading this proof. After the freeze I consulted [Artsemyeu v2, sections 2–3 and Appendix A](https://hexagonmath.org/pdf/2612.02342v2#page=3). My independent check uses that two-corner accounting. I worked out a different bypass and a one-flip test at parity tables before reading the parent. The four-block family and the unateness observation overlap with the parent.

## Which tables really change label?

One flip from the all-zero corner gives a YES table. Group the zero literals of the address into a single negated OR and take an AND with the positive literals, omitting either group if empty. This costs at most $n$, including the negation. A pointwise soundness bound cannot constrain those neighbors.

For a function depending on all $n$ inputs, trim its circuit to the output cone. With $a$ binary gates, $q$ NOTs and $z$ constants, counting every operand slot gives

```math
2a+q\ge n+a+q+z-1.
```

Every wire except the output has a consumer. With no NOT the function is monotone. With a NOT and at most $n$ gates, equality forces $`a=n-1`$, $`q=1`$ and $`z=0`$. Each nonoutput wire has exactly one use. Each variable consequently has a fixed sign on its unique path. In either case the function is unate, meaning that a variable cannot have both increasing and decreasing edges.

* Two flips from a constant at distinct nonadjacent addresses give a NO table. Invariance under one coordinate would pair the two exceptions along that coordinate. Along any coordinate in which the exceptions differ, their incident edges have opposite signs because those edges are distinct and the other endpoints are ordinary rows.
* Split the address coordinates into four balanced blocks. Pick a uniform block, a uniform subset and an independent fair offset. A nonempty subset of size $d$ costs at most $`4(d-1)+1`$ by expanding each XOR as $`(u\lor v)\land\neg(u\land v)`$. Thus $`4(\lceil n/4\rceil-1)+1\le n`$ suffices. Empty subsets cost one constant. Even the smallest block has at least twelve coordinates, so the mass of subsets of size below two is at most $`\beta=13/4096`$.
* With at least two chosen coordinates, a chosen direction has $`2^{n-2}`$ edges of each sign. One or two flips damage at most two edges there. Every unused direction becomes essential under one flip or two nonadjacent flips. Hence all these changes give NO tables, for either offset.

## Audit of the pinned argument

**Uniform sphere.** Set $`m=N/8192`$. For a fixed seed, call a center good if it is accepted and every assignment of its bits forcing acceptance leaves at most $m$ coordinates free. Use a constant center or a parity center on at least two coordinates. Among unordered pairs of distinct rows only the $`nN/2`$ cube edges need exemption. For any one seed accepting via a certificate omitting more than $m$ coordinates, choose any $m$ of the omitted coordinates. This one certificate covers at least

```math
\binom{m}{2}-nN/2 \ge \frac{N^2}{4\cdot8192^2}
```

NO tables. The inequality reduces to $`N\ge2\cdot8192+2\cdot8192^2 n`$, true at $`n=48`$ and preserved by doubling. Sum the false acceptance indicators over the entire sphere's NO tables first. Their expectation is at most $`2^{-36}\binom N2`$, so even a seed-dependent choice of omitted coordinates costs probability at most $`1/512`$. Adding rejection gives a bad-center probability at most $`u=5/512`$. This argument needs neither a common certificate nor correct decisions on all pairs by one seed.

Both corners are good with probability at least $`1-2u`$. Average bad probe mass before conditioning on the corners. It is at most $`u+\beta`$, so some seed has both good corners and bad probe mass $`\eta\le(u+\beta)/(1-2u)=53/4016\lt1/64`$. The probe distribution for this seed stays unchanged, including rejected probes.

**Local certificates.** At the constant input $`b^N`$, a backward trace starts at the accepted output. Request both pins for an AND returning one or OR returning zero, one controlling pin in the other cases, the argument of NOT, and nothing at a constant. Fixing the demanded raw coordinates suffices by forward evaluation. A bypass chooses another pin that already has the controlling value at the same corner. Even with reconvergence this is a certificate through that corner. Goodness therefore limits the omitted coordinates for every such trace to $m$.

I checked the external source at `c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13`. The ordinary [input count](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/TwoCornerStructure.lean#L154-L168) uses acceptance on a corner certificate. In the [segment estimate](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L711-L726) both the direct bypass count and [the hit count](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest/Segments.lean#L1232-L1335) use the same local fact. The port count uses these segment bounds for both colors. The external theorem has a global cardinality premise. I checked its replacement by hand and give a separate local derivation below.

At a given polarity, each eligible reader requests both of its wires with the neutral value. A second such reader would make both repeated readers, which are excluded. Following that unique reader from a raw input reaches only one first root because [component membership](https://github.com/mrlzla/cslib-frontier/blob/c0bae7267c6d1164c334306bfbc9c1c9cf6c2f13/CslibFrontier/Computability/MCSP/MonotoneForest.lean#L923-L973) stops at other roots. A raw input may occur in both polarities. Thus the total incidence is at most $`2N`$.

**Expected fixed coordinates.** In a component with at least two raw rows, a fixed pair differs under the probe with probability at least $`1/8`$. In a block where they differ, toggling one differing address coordinate pairs the masks. The offset makes the probability of both being neutral at most $`7/16`$. Fix every raw input at a stop gate. For each component pin one absorbing input if possible and otherwise pin all its raw inputs. This preserves the root given the earlier boundary values. Charging at most one plus $`7/16`$ times the raw count in expectation covers singletons and empty components too. Using the pinned boundary bound and the original distribution gives

```math
\frac{63}{64}(N-m)
\le 6m+84(g+1-2N+2m)+\frac78N .
```

Good probes force the left side, and all probes contribute to the upper bound. Rearranging and rounding the loss upward yields

```math
g\ge 2N+\left(\frac1{672}-\frac{25}{12\cdot8192}-\frac1{64\cdot84}\right)N-1
=\left(2+\frac{103}{98304}\right)N-1 .
```

The excess over $`N/1000`$ in the linear surplus already covers the final unit at $`2^{48}`$.

## Independent test of bypasses and sharing

Here is a second route to the same finite decision. I count omitted endpoints after simultaneous changes within one corner trace at a time. The test also lets each probe have different unobservable rows on different seeds.

### Keep only good corners

For this check use $`B=N/16384`$. For each corner take a uniform ordered pair of nonadjacent distinct addresses and flip the two bits. Any accepting certificate at that corner omitting more than $B$ coordinates gives false acceptance on a fraction at least

```math
\frac{B(B-1-n)}{N^2}\ge 2^{-29}
```

of this law. Each first address in the omitted set excludes at most itself and $n$ neighbors, and $`N\ge 2\cdot16384(n+1)`$. Pointwise soundness bounds the chance of such a certificate by $`2^{-7}`$. Together with the YES error, both corners are accepted with every certificate omitting at most $B$ on a set of seeds of mass at least $`31/32`$.

Fix any such seed. Suppose $`g\lt(2+1/1000)N`$ and write $`\Delta=g+1-2N+2B`$. The output cannot be an input wire since both corners are accepted.

### Count physical gates

A state is a wire and a value. For gate $v$ let $`d_v`$ count its distinct demanded values in the two traces and $`a_v`$ count distinct argument states it requests. Any legal pair of traces has $`a_v\le d_v+1`$. With two demanded output values an AND or OR requests both pins once and only one pin at the other corner. With one value, even two different choices request at most two states. NOT and constants always leave slack.

Let $h$ count excess readers of states, summing $`j-1`$ for each state requested by $`j\ge1`$ different gates. Every demanded state except the output is an argument request. If $G$ is the actual number of gates and $`D_b`$ the number of raw demands at corner $b$, the two disjoint sets of raw states give [Artsemyeu's identity (4)](https://hexagonmath.org/pdf/2612.02342v2#page=3)

```math
h+\sum_v(d_v+1-a_v)=G+1-D_0-D_1\le\Delta .
```

This remains true for the changed traces below, with their own requests and sharing. It charges the physical gate once across both traces.

For my **initial** traces choose a common controlling pin whenever one pin controls at both corners. This choice is specific to the independent count. Let $a$ count gates with positive slack, so $`a+h\le\Delta`$. Call a demand at corner $b$ reversed if its value is $`1-b`$. Outside these $a$ gates, all gates are binary with distinct wires. Count the reversed occurrences there by $k$ and the ones requesting both pins by $r$. The $`k+r`$ requests from these occurrences all go to reversed occurrences, never to raw inputs. At most $`k+2a`$ target states are possible and repeats cost at most $h$. Reversed requests from the same reader at different corners carry different values. Thus $`r\le2a+h`$.

A zero-slack gate with a reversed demand but no branching reversed demand must have the **same absorbing output at both corners**, demanded twice. Indeed one absorbing request alone leaves slack, and different outputs would give a reversed branching demand at the other corner. Its two requests must be distinct to fill the allowance. By the common-pin rule the child selected at the reversed corner has different values at the two corners. This child is itself reversed, so it either has slack or has a branching reversed demand. There are at most $`2a+r+h`$ such readers. This step would fail with an arbitrary first-pin rule. An AND with child values $`(0,1)`$ and $`(0,0)`$ at the two corners could request the first child at zero and the constant second child at one.

Mark as exceptional all positive-slack gates, gates with reversed demands and readers involved in a repeated state. There are at most $`2h`$ readers of the last kind since $`j\le2(j-1)`$ for $`j\ge2`$. The number $Q$ of exceptional gates satisfies

```math
Q\le a+r+(2a+r+h)+2h\le7a+5h\le7\Delta .
```

Every remaining gate has a type $b$, its neutral value, zero for OR and one for AND. It must be demanded at corner $b$ with value $b$ and request both pins there. Otherwise it would have slack or a reversed demand. For each type every wire has at most one remaining reader of that type. Two would both request the same state.

### Redirect all entries of one type together

Fix a corner $b$. Consider each edge from a regular gate of type $b$ backward to a regular gate of opposite type. Here regular means outside the exceptional set. Let $`A_b`$ count these entries. The gates entered are distinct. Below each, follow **all** opposite-type regular gates until reaching a raw wire, a regular gate of type $b$ or an exceptional gate. Call the resulting leaf wires $`L_i`$ for entry $i$.

1. Each tree has at least two distinct leaves. Equal-type readers are unique, even at leaves, and the two inputs of a regular gate are distinct. Consequently intersecting trees are nested. Going up from a shared leaf to the two entries follows the same unique chain.
2. In the original $b$ trace, the entered gate has value $b$ and follows one controlling child. Continuing this way gives a path to an endpoint $`e_i\in L_i`$ with value $b$. These paths cannot merge or pass through another entry. At a first meeting, including at an entry with its own incoming request, distinct regular readers would request the same state. In particular the old endpoints are distinct. If $`e_j\in L_i`$ with $`i\ne j`$, then $`L_j\subsetneq L_i`$. The other nesting would force the old path from $j$ through $i$.
3. In each inclusion-minimal entry tree choose an alternative leaf different from its old endpoint. Step 2 shows this alternative differs from every old endpoint. If it is exceptional, keep the old endpoint instead. The minimal trees are disjoint, so at most $Q$ choices are kept. Every larger entry can reach such a choice inside a minimal subtree. This avoids a common set of at least $`A_b-2Q`$ old nonexceptional endpoints, allowing also for at most $Q$ old exceptional endpoints. This is the finite selection checked in [Reroute.lean](Reroute.lean).

Every chosen leaf has value $b$ at this corner. It is raw, a regular gate of type $b$, or a retained old endpoint. Propagating from that leaf to its entry uses only gates for which $b$ controls the output. Make the choices consistent by keeping one outgoing step toward a chosen leaf at each gate in the union of these paths. The graph is acyclic, all interior gates have opposite type, and all paths still end at permitted leaves. Use these choices whenever such a gate is reached in the new trace. Leave the other corner untouched.

To check that an avoided wire really disappears, consider a path in the new trace to it. Outside the redirected paths, old selections continue from the output or from a chosen gate endpoint already demanded at this corner. A newly reached raw endpoint has no children. Every avoided old endpoint originally had just one incoming request for value $b$, and so did each gate along its old path back to and including the entry. A final unchanged stretch to the avoided endpoint would have to cross that entry or start strictly inside the old path. The entry now redirects. No chosen endpoint is interior to such a path since its interior consists of regular gates of the opposite type. The output cannot be in that interior either. A redirected stretch cannot end at the avoided endpoint by construction. This checks possible side entrances from a shared circuit.

At most $B$ omitted endpoints are raw. Each omitted gate of type $b$ loses its neutral demand and has at most one controlling request at the untouched corner, incurring at least one unit of slack. The new deficit identity gives $`A_b\le2Q+B+\Delta`$ for each corner separately. No slack from different reroutings is added within one trace.

### Test a randomly chosen change

Mark as roots the regular gates supplying the output, an exceptional gate or an opposite-type regular gate. Collect raw inputs read by exceptional gates in $J$. Splitting the regular gates at these roots gives same-type components. Every regular gate is demanded and thus leads to the output. Every path leaving a component goes through its root, and a raw wire occurs in at most one component of each type. With $R$ roots,

```math
|J|+R\le1+2Q+A_0+A_1
\le1+44\Delta+2B\lt N/16
```

because $`\Delta\lt N/800`$. The term $`2Q`$ bounds the number of operand slots of exceptional gates, including raw wires. Shared inputs to those gates only reduce the count.

Exclude $J$ and all raw rows in components with at most two raw rows. At least $`7N/8`$ rows remain. For each such row $i$, choose witnesses distinct from $i$, one raw row in its OR component and a different one in its AND component. There are at least two alternatives in each present component, so the two witnesses can be distinct even if the components share inputs. For a missing component choose an arbitrary unused witness. If the OR witness has value one and the AND witness zero, flipping $i$ preserves every relevant root by absorption. Other boundary wires are preserved by topological induction.

Draw the block probe conditioned on at least two selected coordinates. Any prescribed pair of distinct witnesses has the specified oriented values with probability at least $`1/16-\beta\gt1/20`$, by separation and the offset before conditioning. Draw a uniform row independently. The input law is common to every seed, although the analysis chooses witnesses separately. Averaging over seeds, the probability that the decision is unchanged by the flip is at least

```math
\frac{31}{32}\frac78\frac1{20}\gt \frac1{128}+2^{-36}.
```

Yet the initial table is YES and the changed one NO. For each pair, an unchanged decision on the same seed entails at least one error. The pointwise bounds give the opposite inequality. This contradiction closes the finite check.

## Scope and replay

[Artsemyeu v2, Theorem 1](https://hexagonmath.org/pdf/2612.02342v2#page=2) treats deterministic De Morgan decisions with inner cutoff at least $`12n+8`$. [Thistlethwaite v3, Corollary 1.4](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=4) uses the full binary basis, higher cutoffs starting at $`\lceil n^{5/3}\rceil`$, perfect NO rejection and YES error at most $`1/N`$ for its surplus. I checked both statements. The shared program search also surfaced `mag-charge` on repeated physical charges. The academic search used partial S2AG CS (2026-11-10), arXiv metadata through 2026-12-25 and Crossref to arXiv (2026-07). The Zenodo identifier did not resolve in the local citation graph. Priority remains open.

The scope is the assigned linear coefficient in this charged basis. A binary XOR could need both arguments for both values, invalidating the request allowance. The calculation gives no transfer to arbitrary binary gates, larger errors or the all-powers magnification premise.

From the checkout root run

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-linear
python3 -B "$ticket/audit.py"
file="$PWD/$ticket/Reroute.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$ticket/review.md"
```

[Python](audit.py) checks 212 binary request cases including repeated wires, the failed tie rule, and exact fractions at the finite boundary. [Lean](Reroute.lean) checks `avoidOld` from the stated leaf and path hypotheses, `sphereRange` for all $`n\ge48`$, and `slope` from the displayed expected-pin inequality after clearing denominators. The first uses `propext`, `Classical.choice` and `Quot.sound`. The last two use `propext` and `Quot.sound`. The circuit-to-tree argument, local certificate substitution including bypasses, truth-table labels and probability arguments are hand proofs. I inspected the external declarations as source. I did not rebuild the external project.
