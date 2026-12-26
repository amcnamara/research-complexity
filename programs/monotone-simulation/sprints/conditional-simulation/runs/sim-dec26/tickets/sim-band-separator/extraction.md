# What the guards and conflicts alone must compute

**BAND · sim-band-separator · [family](../../../../../../OBLIGATIONS.md)**. Keep the [K3 assumption, circuit model and endpoints](packing.md#what-a-cover-buys). For each sufficiently large length $n$ assume an ordinary circuit of size at most $`n^A`$ for the same fixed K3 family, with one $A$. We seek one positive circuit at each length, with a common polynomial bound and $`\Delta=v-u\to\infty`$. Here are two restrictions on **guarded calls to the supplied source**.

* Keeping every enabled call consistent at all upper inputs fails even with polynomially many calls. Adding a positive repair circuit forces that repair, with polynomial duplication, to solve the embedded endpoint problem at the **full gap**.
* Keeping calls consistent only at upper **no** inputs allows every separator in principle. But a positive test of the repair, guards and inconsistent pairs **before any terminal calls** must itself separate arbitrary small increasing inputs at gap $`\Delta-O(1)`$. Even constant-depth preprocessing with whole-weight tests fails. A quantitative version allows some inconsistencies.

Here consistency means exactly one signal per bit. These conclusions are structural and use no algorithm for finding a source circuit. They leave the unrestricted conditional bound open.

## A sufficient source property, with its costs

Write $x$ for the active inputs, and $z$ for the shared ignored inputs. Use a positive DAG of size $S$ producing a repair bit $R$ (possibly constant zero), $q$ guards $`G_i`$ and two raw signals for each active bit per call. All can depend on the target and on $`(x,z)`$. Count any internal computations used for these signals in $S$. In particular a source evaluation used in preparing a guard would belong to this DAG. For each call retain its zero signals $`N_{ij}`$, mask its one signals by $`P_{ij}=x_j\land P^{\rm raw}_{ij}`$ and form

```math
T_i=G_i\land\bigwedge_{j=1}^r(P_{ij}\lor N_{ij}),\qquad
c_i=\sum_{j=1}^r [P_{ij}\land N_{ij}].
```

An enabled call has $`T_i=1`$. Its supported words choose a present signal for each bit. The largest such word is $`P_i`$, which is contained in $x$. Thus an accepting word is supported iff $`f(P_i)=1`$.

For each terminal call take an ordinary circuit for $f$ of size $`s_i\le n^A`$, obtained for example by fixing the ignored wires. Ordinary size charges unary NOT as well as binary AND and OR. Track value and complement. NOT swaps the two wires, AND takes AND of the value wires and OR of the complements, OR does the dual. This uses at most $`2s_i`$ positive gates. Feed $`P_i,N_i`$ as the two sets of input wires, and denote the value output by $`C_i^+`$. On complementary signals it is exact. With a supported accepting word it also outputs one, by increasingness in **both** sets of signals.

Fix integers $`0\le b\le h\le r`$. Require the following on **all** active words at their indicated endpoints.

1. At $`L(x)`$ for $`f(x)=1`$, either $R$ fires, or some enabled call supports an accepting word or has $`c_i\gt h`$.
2. At $`U(x)`$ for $`f(x)=0`$, $R$ is off and every enabled call has $`c_i\le b`$ **and** $`C_i^+=0`$.

A sufficient circuit is

```math
H=R\lor\bigvee_{i=1}^q\left(T_i\land\left([c_i\gt h]\lor C_i^+\right)\right). \qquad (4)
```

The tests follow term by term. For the extra cost per call allow $r$ masks, $2r$ gates for completeness and the guard, $r$ clash gates, $`r(r-1)`$ gates for a threshold bank, $`2s_i`$ for the lift and three for assembly including the OR into $R$. Thus the total is at most

```math
S+\sum_{i=1}^q(4r+r(r-1)+2s_i+3).
```

For $`h=0`$ just OR the clashes in $`r-1`$ gates. For the ordered chain itself use the input wires. If starting from arbitrary ignored words, charge the single additional $`p(p-1)`$ bank in [the cover model](packing.md#what-a-cover-buys). No circuit gets $f(x)$ or a list of good inputs for free. The two requirements are hypotheses on the charged DAG. Any online check used to enforce them must be included.

**Exact case.** When $`b=h=0`$, rejection of the terminal output at enabled upper no is automatic. There the inputs are complementary and the mask gives $`f(P_i)\le f(x)=0`$. Low coverage in 1 is also necessary for (4), even if the clash term is omitted from the circuit. At a firing call there is either a clash or an exact accepting word. In particular the result below covers plain guarded calls with exactness only at upper no. Conversely, given any separator $H_0$, put $`G_1=H_0`$, $`P_1=x`$, $`N_1=\mathbf 1`$ and $`R=0`$. Every low yes supports $x$ and every upper no disables the guard. This shows exactly why an arbitrary guard cannot be presumed cheap from the source assumption.

**Positive cap.** At an enabled upper no every supported word is negative. If $`b\gt0`$, one still needs the actual value output to vanish. In the three-valued evaluation, both signals high encode an unknown. A gate preserves the three encodings by the two-wire rules above. A value signal high on an all-negative subcube is a zero-hazard, since the complementary signal is high by any negative completion. See [Jukna, section 2, p. 5](https://web.vu.lt/mif/s.jukna/ftp/hazards-prepr.pdf#page=5). Avoiding just these hazards suffices there. Ordinary size alone gives no such guarantee about a supplied circuit. Global hazard freeness on a monotone function already has the cost of monotone computation by [Ikenmeyer et al., Theorem 1.3](https://arxiv.org/pdf/1711.01904#page=3).

Nor can all low firings be counted as genuine witnesses. For $`f=x_1\land x_2`$ use the circuit $`f\lor(x_2\land\neg x_2)`$, $`G=x_1`$, $`P=(0,x_2)`$, $`N=(1,1)`$. The guarded output alone is correct everywhere, with exact enabled calls at upper no. At $11$ only the contradictory term fires. No accepting word is supported. Condition 1 allows this through the clash if $`h=0`$. For $`h\ge1`$ a proof of condition 1 would require more.

## Eliminate the terminal calls

Take $`d,a,M`$ from [the K3 restriction](packing.md#a-family-of-incompatible-witnesses-inside-k3). Suppose

```math
q(a+h/d)^d\lt(aM)^d. \qquad (5)
```

For polynomial $q$, any $`h\le n^{1-\eta}`$ with $`\eta\gt0`$ and diverging gap, a single constant $d$ suffices eventually by [the count (3)](packing.md#counting-with-input-dependent-choice). At all upper inputs a cap $h$ on enabled calls would now preclude covering the patterns without repair. To handle cap $b$ on **upper no only**, use a product with the following additional graph.

Let $g$ be any increasing bit on $m$ data bits $t$ with ordinary size $s$ and $`4s+2m+2\le w/8`$. Use only the local record graph in [LIMIT, Keeping one edge per bit](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit), before its padding. It has $l$ independent parts on $`V\le4s+2m+2`$ vertices, clique size at most $l$, and attains $l$ iff $`g(t)=1`$. Each data bit labels one distinct edge and all others are constants. These are precisely the properties needed from that published candidate.

Reduce the filler by $l$ and join this graph completely to the other nonisolated components. The filler remains nonnegative and the total vertex count before isolates is $`k+dM+V-l\le w`$ for large $w$. The maximum contributions still sum to $k$. Therefore for the full graph $`Y(t)`$ and every punctured graph $`X_\sigma(t)`$ with the root blocks fixed as before,

```math
f(Y(t))=f(X_\sigma(t))=g(t),\qquad
|Y(t)|=B+|t|,\qquad |X_\sigma(t)|=B+|t|-d. \qquad (6)
```

Here $`B=|Y(0)|`$, $`d\le B`$ and $`B+m\le r`$. Every accepting subword still needs every undamaged candidate's anchor edges. The graph on the data cannot make up a lost vertex in another component.

For each $i$ choose a positive detector $`D_i`$ on the $r$ clash bits which is zero at counts at most $b$ and one at counts greater than $h$. One choice is the threshold at $`h+1`$. Retain only

```math
\Phi=R\lor\bigvee_{i=1}^q(T_i\land D_i),\qquad
H_g(t,z)=\Phi(Y(t),z). \qquad (7)
```

This uses at most $`S+\sum_i(4r+|D_i|+2)`$ binary gates. Substituting a data edge costs a wire. The **same** circuit passes the chain tests for $g$ with $p$ ignored bits at

```math
u'=u-B+d,\qquad v'=v-B,\qquad
m\le u'\le v'\le p,\qquad v'-u'=\Delta-d. \qquad (8)
```

For a data no, test at $`U(Y(t))`$. Requirement 2 makes (7) zero. No terminal call is used in this inference.

For a data yes, evaluate at $`W=(Y(t),z_{u'-|t|})`$. All punctured low inputs with this $t$ lie below $W$ and have exactly its prefix. If (7) is off there, repair is off on **all** of them. Every enabled call at $W$ has count at most $h$. Positivity propagates enablement and each clash up to $W$, so requirement 1 supplies an accepting subword at every punctured low. For a fixed call, all those subwords are in the box allowed by its signals at $W$, with at most $h$ free coordinates. The bound (2) in [packing.md](packing.md#counting-with-input-dependent-choice) contradicts (5). Thus (7) fires at the required low input. With $`w=64(s+m+1)`$ and $`n=8w^2`$, a common polynomial bound remains polynomial in $`s+m+1`$. The gap still diverges as $`s+m`$ tends to infinity.

### If upper yes is also capped

Suppose every enabled call at every upper yes has count at most $h$. Since $`W\le U(Y(t))`$, (5) forces $R$ itself on at $W$ for every data yes. There is also a way to retain the full gap. Fix **any**

```math
J=\lfloor q(a+h/d)^d\rfloor+1
```

distinct patterns, independently of $t$. Use the OR of $`R(X_\sigma(t),z)`$ over those $J$ substitutions. This costs at most $`J|R|+J-1`$ with $`|R|`$ counting its entire input DAG. This is polynomial for constant $d$. On data yes the same count applied just to these $J$ patterns forces repair on one punctured low. On data no all $J$ punctured highs have repair off. By (6) the new endpoints are $`u-B+d,v-B+d`$, both legal, with gap $`\Delta`$. This conclusion also works for arbitrary sound pieces with at most $q$ boxes in total per upper word, each of dimension at most $h$, plus an unrestricted positive repair. It bills the repair for as many different restrictions as needed.

## A test of preprocessing depth even with whole weights available

Consider polynomially many branches with a polynomial-size positive preprocessor. Suppose for each fixed active weight and fixed ignored prefix the **tuple** of its outputs agrees there with some polynomial-size, constant-depth, unbounded fan-in AND/OR/NOT circuit. Use common size and depth bounds across the slices. This includes arbitrary global weight tests on the active and ignored blocks followed by shallow logic, with the original positive DAG still fully charged. The terminal calls can have arbitrary depth. Such preprocessing fails at every diverging gap under either assumption below.

* Take $`h=b=0`$, or more generally $`h=b=O(1)`$, with requirements 1 and 2. For cap zero this includes any sound cover by the plain guarded lifts with exact upper no queries.
* Allow $`b\le n^{1-\delta}`$, $`0\lt\delta\le1`$ fixed, and require an enabled call with an accepting supported word at each low yes left by repair. More generally it suffices to satisfy 1 and 2 for $`h=\lfloor n^{1-\delta/2}\rfloor`$. In particular this version does not follow from the two requirements with $`h=b`$ for arbitrary growing $b$.

For constant $h$, use one AND per subset of $`h+1`$ positions, followed by OR. For the second case we give the depth and cost explicitly. One fixed positive OR–AND–OR suffices for the two promised sides. If $`h\ge r`$, use zero. Otherwise form an OR of $`n^2`$ blocks, each an AND of $`n^2`$ clauses, each clause an OR of

```math
j=\lceil 6r\ln(n)/h\rceil
```

input positions sampled independently and uniformly with replacement. For a fixed word of weight at most $b$, a clause fires with probability at most $`jb/r=o(1)`$ using $`h\lt r`$. Thus the whole circuit fires with probability at most $`n^2 2^{-n^2}`$ eventually. At weight greater than $h$ a clause fails with probability at most $`n^{-6}`$, so the whole circuit fails with probability at most $`(n^{-4})^{n^2}`$. A union bound over $`2^r\le2^n`$ inputs gives fixed wires correct everywhere on the two promised sides. The choice can be shared across branches, with at most $`n^4 j`$ binary gates **per detector**. This is nonuniform existence with zero error. The unbounded fan-in description is used only for the depth test.

Now use (7) on an increasing $g$ of $`m=2e`$ data bits in pairs. Start with even and odd state bits $`(E,O)=(1,0)`$ and for each pair $`(z_i,o_i)`$ update to

```math
((E\land z_i)\lor(O\land o_i),\ (E\land o_i)\lor(O\land z_i)).
```

Output the final odd bit. This has $`s\le6e`$. Substituting $`(z_i,o_i)=(\neg t_i,t_i)`$ gives parity of $e$ bits by induction. These literals are used only to test the claimed circuit class. Select $`w=64(8e+1)`$ and $`n=8w^2`$. The full active word then has constant weight $`B+e`$ for every substituted input. Use the constant ignored prefix $`z_{u'-e}`$ for **both** outputs. Low acceptance follows from (8), and upper rejection implies rejection at this earlier prefix by positivity of (7). Thus one slice of the preprocessor, with only a constant number of extra unbounded fan-in levels for the masks, detectors and aggregation, would compute parity in constant depth and polynomial size in $e$. This contradicts [Furst, Saxe and Sipser, Theorem 3.3](https://doi.org/10.1007/BF01744431).

This exclusion needs the guarantees **only on a single slice per length in the parity test** for the depth simulation. The original endpoint conditions and positivity hold across the relevant inputs. General threshold logic on arbitrary subsets need not become constant on this slice.

## Scope and verification

The [earlier threshold example and K3 comparison](packing.md#comparison-and-checks) concern localization of witnesses. LIMIT supplies its previously published local graph. The additional step here is to force the test (7) on every data input, with the two explicit gap charges for different kinds of repair. The comparison to hazard-free computation concerns only the specified rail inputs. Program search covered bucket, signed-call, guard and clique restrictions. Academic lookup included arXiv 1711.01904 and 2012.10976, the two ACM records, SIAM and the parity DOI, with citing and reference scans where available. The local snapshot has arXiv metadata through 25 December 2026, S2AG CS through 10 November with limited citing years and Crossref through July. One broader academic text search hit a temporary storage limit. Identifier queries and primary PDFs were available. Later editions, priority and independent verification remain open.

[Extraction.lean](Extraction.lean) checks the largest supported word, the pointwise exact-call implications, both detector inferences **given** propagation and the packing obstruction, and the prefix arithmetic. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice`, `Quot.sound`. It does not certify the graph embedding, gate counts, depth argument or asymptotic bounds. [extraction.py](extraction.py) imports [packing.py](packing.py). Among all 168 monotone four-signal output tables it finds 88 with increasing diagonal and checks 1,408 complete masked cases, including 163 unsupported firings. It checks all 19,683 assignments of nine punctures to repair and two calls, 254 parity inputs and 30,450 prefix substitutions. These are finite controls.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator
python3 -B "$dir/extraction.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Extraction.lean")
node graph/github_math.cjs "$dir/extraction.md"
```
