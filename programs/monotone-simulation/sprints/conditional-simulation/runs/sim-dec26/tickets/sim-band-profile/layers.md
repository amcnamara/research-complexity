# A two-layer criterion for the fixed K3 weight partition

**BAND · sim-band-profile · [partition](../../../../../../OBLIGATIONS.md)**. Assume eventual ordinary size $`n^A`$ for the [fixed K3 family](../../../../../../../negation-bounds.md) at a fixed exponent $A$. Polynomial total size and a growing saving by the **full positive-weight interval selector** are equivalent to a common positive circuit passing two one-sided tests on a single chain of the ignored coordinates, at layers a growing distance apart. The implication from ordinary size alone to those tests stays open.

Use the [profile model and charge (1)](profile.md#cost-model-and-exact-selector). Write $`F(x,y)=f(x)`$ for an increasing bit on $r$ active and $p$ ignored coordinates, $`n=r+p`$, $`f(0)=0`$. Active names the designated block, even if some positions in it are redundant. Assume $`1\le r\le p`$ for the two-layer test. No larger ambient input length is used.

## One circuit for both endpoint tests

Choose $`r\le u\le v\le p`$ and set $`D=v-u+1`$. Let $`z_t=1^t0^{p-t}`$. Require one positive circuit $H$ such that for **every** $x$, writing $`k=|x|`$,

```math
f(x)=1\ \Longrightarrow\ H(x,z_{u-k})=1,\qquad
f(x)=0\ \Longrightarrow\ H(x,z_{v-k})=0. \qquad (5)
```

It follows that $`H(x,z_s)=f(x)`$ whenever $`u\le k+s\le v`$, by monotonicity along this chain. This gives two useful substitutions.

* On active weights $`[a,a+D-1]\cap[1,r]`$ with $`1\le a\le r`$, wire in $`z_{u-a}`$. There are no new gates.
* On **any** total interval $`[a,a+D-1]\cap[1,n]`$, put $`t=|y|`$ and wire in $`z_s`$ where $`s=\min(p,\max(0,t+u-a))`$. The untruncated sum $`k+t+u-a`$ lies in $`[u,v]`$. In fact $`u-k\ge0`$ and $`v-k\le p`$, so clipping does nothing on the promise. Globally prefix bit $i$ is the positive threshold $`[t\ge a+i-u]`$, with extreme thresholds constant. One bank of $`p(p-1)`$ gates serves **all** copies.

In the second construction the circuit uses no external weight information. It supplies full-layer agreement, including all dummy patterns. To test a pair of a given width at another legal location, align this same construction there. Neither a different circuit for each observation nor equality on two arbitrary layers gives the chain inference. For the latter take two active and three ignored bits. For $`f=x_1\land x_2`$, the positive circuit $`f\land(\bigvee_i y_i)`$ agrees at weights one and three and fails at `11000`. For $`f=x_1\lor x_2`$, $`f\lor(\bigwedge_i y_i)`$ agrees at two and four and fails at `00111`.

**Converse with costs.** Suppose for every $`1\le i\le r`$ a positive $`B_i`$ of size at most $S$ agrees simultaneously on $`[i,\min(r,i+D-1)]`$ in active weight. Then one circuit for the entire total band $`[u,v]`$ is

```math
\bigvee_{i=1}^r \left([k\ge i]\land[t\ge u-i]\land B_i(x)\right). \qquad (6)
```

A live term has $`i\le k\le v-(u-i)=i+D-1`$. For $`k\gt0`$, term $i=k$ is live. For $k=0$ all vanish. Total positive size is at most $`rS+r(r-1)+p(p-1)+3r-1`$. Thus the hardest active window is a lower bound on the minimum size in (5), and (6) gives a polynomial reverse estimate. Even separate overlapping windows suffice if all are affordable at the same exponent.

## Exact effect of interruptions after padding

This part works also for $`0\le p\lt r`$. Take any collection of active intervals closed under restriction, containing all singletons. Charge one full interval $`[a,b]`$ as available if all its nonempty clips

```math
I_j=[\max(1,a-j),\min(r,b-j)],\qquad 0\le j\le p, \qquad (7)
```

are in the collection. Necessity at a per-circuit cap $S$ follows by fixing any ignored word of weight $j$, if the collection contains **all** active certificates at that cap. For sufficiency use one certificate per nonempty clip. AND its answer with $`[t\ge j]`$ and $`[k\ge\max(1,a-j)]`$, then OR all terms. A live term has $`a\le k+j\le k+t\le b`$, and $j=t$ covers every positive active weight on the promise. Share the two threshold banks. For $K$ full blocks the total certificate cost before the selector is at most

```math
r(r-1)+p(p-1)+K\big((p+1)(S+3)-1\big).
```

This allows increasing a fixed exponent. It need not preserve the numerical cap $S$.

Each missing active interval $`[a,b]`$ imposes the following cut requirements. For every $`0\le j\le p`$, at least one internal boundary, indexed by the weight **before** the cut, must belong to

```math
[a+j,b-1+j]. \qquad (8)
```

Indeed, leaving the translate uncut puts a missing interval inside one clip. Conversely a missing clip supplies an uncut translate. All intervals (8) are nonempty by singleton availability. Thus the exact minimum full count for (7) is **one plus the maximum number of pairwise disjoint intervals (8)**. Repeatedly choose the earliest right endpoint as a cut and discard every interval it hits. Each remaining interval starts later, so the intervals justifying the chosen cuts are disjoint. This is [Gallai's interval piercing theorem](https://publications.mfo.de/bitstream/handle/mfo/3583/OWR_2017_19.pdf?isAllowed=y&sequence=1#page=60) applied to cuts. If $`p\ge r`$, at any fixed missing length only the first and last missing starts matter. The sets of translated starts for that length overlap and fill their entire span.

Let $`d+1`$ be the shortest missing active length. If nothing is missing one slot suffices. Otherwise the exact extrema at this same $d$ are

```math
1+\left\lceil\frac{p+1}{d}\right\rceil
\ \le\ K\ \le\ \left\lceil\frac{r+p}{d}\right\rceil. \qquad (9)
```

One missing window forces $`p+1`$ translates and a cut can hit at most $d$ of them. Forbid just this window and its supersets to attain the lower bound, taking the earliest right endpoint for each successive group of up to $d$ translates. All blocks of length $d$ are available. Forbid all active windows of length $`d+1`$ and their supersets to attain the upper bound, since their translated starts fill $`1,\ldots,n-d`$. Sharpness is for abstract collections. The [earlier padding calculation, (2)](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-padding.md#padded-weight-dependence) already implies the lower estimate for weight-dependent transcripts. The full collection of missing windows in (8) resolves the placement dependence, including both ends.

## What changes for K3

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$, at every sufficiently large $n$, keeping the same seed and all ignored bits. Let $m$ be the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$. With $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$ and $`j=\lfloor\log_2(Q/m)\rfloor`$, we have

```math
r=2m(2^j-1)+Q\le3Q\le 3n/16,\qquad p=n-r,\qquad c=p-r+1\ge 5n/8.
```

These three statements are equivalent. In each, use one polynomial bound in $n$ across all sufficiently large lengths. Its degree may change between statements.

1. Full positive-weight partitions of polynomial total certificate size have achievable count $`K=o(n)`$.
2. A common positive $H$ satisfies (5) for some $`D=D(n)\to\infty`$ at every sufficiently large length.
3. For some $`d=d(n)\to\infty`$, every active positive interval of length at most $d$ has a positive certificate at a single polynomial cap.

**From 1 to 2.** Some block contains at least $`\lceil c/K\rceil`$ weights in $`[r,p]`$. Its two extreme weights there supply (5). It even suffices that $`o(n)`$ circuits cover the central weights, with a single circuit correct on each whole layer. Their assigned sets may be scattered. The extreme weights of one set have inclusive span at least $`\lceil c/K\rceil`$. A fixed positive fraction of the central weights also suffices with the corresponding numerator.

**From 2 to 3 and back to 1.** Fix ignored coordinates as above. Conversely, for 3 to 2 take $`D=\min(d,r,c)`$ and use (6). For 2 to 1 use $`\lceil n/D\rceil`$ shifted copies with the shared dummy bank. Apply (1) of [the interval count](profile.md) to their union. For 3 to 1 one may also use (7) directly. Thus, under the source hypothesis, even one short missing active window at a given cap can matter throughout the padded partition. Applying (9) to all certificates at the cap proves this converse quantitatively.

**Budget on the same output.** Once (5) holds, one can ignore $y$ and select only among $`J=\lceil r/D\rceil`$ active intervals. For $H$ of size $S$, use (1) with input count $r$, block count $J$ and certificate total at most $`JS`$. The $n$-input circuit leaves all $p$ ignored wires unused. Its charge is $`\lceil\log_2 J\rceil`$ NOTs. This does not assert a full-weight partition into $J$ blocks. All these implications preserve individual lengths without constructing a uniform simulator.

**A conditional ceiling.** Take as an extra premise the seed lower bound at the chosen integer parameters in [Kardeş v1, (3)](https://arxiv.org/pdf/2612.00464v1#page=6), namely positive size $`n^{\omega(1)}`$ for the $m$-bit seed along these lengths. If $`D\ge m-1`$, fix one seed occurrence free. At each ancestor set the other two children to opposite endpoints, preserving the seed through majority. See the [same-length restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). If $b$ active ones were fixed, the active window $`[b+1,b+m-1]`$ covers all interior seed weights. Use the fixed-block consequence of (5), then restore the endpoints by AND with the OR of the free bits and OR with their AND. This adds at most $2m$ gates, contradicting the premise at polynomial size. Hence eventually $`D\le m-2`$. The same missing window in (8) forces $`K\ge1+\lceil(p+1)/(m-2)\rceil`$ for every polynomial full partition. The selector on active weights would require $`D\ge\lceil r/2^j\rceil\gt m-1`$ to reach the benchmark $j$. This rules out that particular profile strategy for reaching $j$ under the seed premise. It leaves growing widths below the ceiling and arbitrary circuit designs undecided.

### A logarithmic ceiling under a separate external premise

Use the [SYNTH integer comparison](https://github.com/amcnamara/research-complexity/blob/2dd3882e2c2cb1bb9445ba48af6a63b011f073f8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md#an-integer-lower-comparison-in-edge-bits). Assume [Artsemyeu, `halfClique_negations`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L198-L221), external Lean source inspected at this revision, without rebuilding it. For every fixed degree $E$ a constant $`b_E`$ exists such that at every sufficiently large graph order $w$, native HALF-CLIQUE of size at most $`Q^E`$ excludes the NOT budget

```math
L=\lfloor\log_2 Q\rfloor-\lfloor\log_2\lfloor\log_2 Q\rfloor\rfloor-b_E-1.
```

Use the ceiling half threshold. An exact circuit supplies a point mass satisfying the theorem's two-thirds pointwise success condition. Count two extra shared constant gates in its basis.

For **one** separator (5) of size at most $`n^C`$, $`C\ge1`$, fix opposite recursive children at the root and leave the $Q$ graph inputs free. Their Hamming weight contributes to active weight with a fixed offset. Write $`a=\binom{\lceil w/2\rceil}{2}`$. The root vanishes below $a$. For each block from $a$ through $Q$, apply the active substitution with that offset included in the block start. The first lower mask is $`T_a`$. Thus (1) on $Q$ bits uses $`J=\lceil(Q-a+1)/D\rceil`$ slots. The total including constants is at most $`Q^E`$ eventually for $`E=\lceil C\rceil+3`$ since $`Q/n\to1/16`$. Applying the premise gives

```math
2^L\lt J=\left\lfloor\frac{Q-a}{D}\right\rfloor+1
\quad\Longleftrightarrow\quad
D\le\left\lfloor\frac{Q-a}{2^L}\right\rfloor=O_C(\log n). \qquad (10)
```

This controls the **span** of even two one-sided central observations, independently of the seed lower bound. A polynomial circuit for a scattered set of whole central K3 layers has this same diameter bound. No such conclusion on arbitrary circuit transcripts is implied. The degree-dependent constant is existential. Widths tending to infinity below this ceiling still matter.

## Comparison and remaining decision

* The [earlier common band](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/metrics/2026-12-25-circuits/central-bands.md) restricts an entire padded interval. Here two signed conditions on one ignored-bit chain suffice for the fixed family. The profile calculation does not apply directly to native HALF-CLIQUE without exhibiting the ignored coordinates.
* SYNTH independently anticipated a related endpoint transfer. The separate [LIMIT candidate](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) proposes a weight-preserving projection for arbitrary increasing sources. Conditional on that argument, (5) at growing width would supply its full-layer premise. Shift to the central third, shortening the width to fit, for $`S+p(p-1)`$ gates. The projection and its length schedule are outside this check. The fixed-family equivalence above uses neither.
* **Next decision.** Seek or obstruct one polynomial $H$ meeting the two tests in (5) at a diverging gap. The chain of ignored words is fixed. Each active input requires only its indicated sign. Independent fixed-width guarantees with increasing degrees leave this step open. No improved upper bound from ordinary size alone is claimed.
* [Kardeş](https://arxiv.org/abs/2612.00464v1) is an external preprint, posted 30 November 2026, with only v1 in the checked arXiv history. The ECCC endpoint was unavailable. The seed ceiling uses (3) as stated, without deriving the exact rounding conventions from [Cavalar, Kumar and Rossman, Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12) ([Algorithmica 2022](https://doi.org/10.1007/s00453-022-01000-3)). [Fathi v1, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks about logarithmic middle layers. Read in the [indexed copy](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/metrics/2026-12-25-circuits/documents.tsv), with later editions unresolved. Program, academic and public searches covered inversion, sparse windows and layer simulation. Local semantic vectors were partly stale. S2AG CS through 10 November and Crossref through July 2026 give incomplete citations for these December works, even with arXiv metadata through 25 December and the [citation ledger](https://github.com/amcnamara/research-complexity/blob/66c07b7d78f646a4ed85de2b781f0c20451f8bba/metrics/2026-12-25-circuits/citations.tsv). Priority and independent review of this result remain open.

## Replay

[Layers.lean](Layers.lean) proves the chain shift, fixed active block, central union and general clip masks pointwise. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound` or a subset for `shiftedBand`, `fixedBlock`, `liftBlocks`, `clipped` and the integer boundary `rootWidth` in (10). The gate realizations, cut packing, asymptotic conclusions and external premises remain outside Lean. [layers.py](layers.py) tests 480 layer pairs, 30,823 shifts, 235,193 admissible pointwise chain responses, 36,892 lists of local answers, and both failures. It independently compares direct clip minimization and translated cuts on 5,331 padded collections through seven active bits, attaining both bounds for 154 parameter triples. It tests 16,605 integer boundaries in (10), including the next width in each case. It imports [profile.py](profile.py).

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile
python3 -B "$dir/layers.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Layers.lean")
node graph/github_math.cjs "$dir/layers.md"
```
