# When the branch pins range over all opposing words

There are two separate questions. How many branch words may appear at centers, and on which domain do their counted ranks hold? Use [the same K3 notation](cylinder.md#fixed-inputs-and-cuts), $`L=\log_2 n`$. All claims here concern exact nonuniform circuits.

## The whole-window implication without a pin count

Suppose the mixed cones come from polynomially many fixed ordered tests on a **common** central window. For test $i$, include its positive placement and price in $`s_i`$. The image of every window input belongs to the counted list and has the right label there. Allow arbitrarily many centers **within** each test. Require a down-cone to consist of inputs mapping below a first yes, and an up-cone to consist of inputs mapping above a last no, using that same test. These conditions ensure the corresponding ranks on each cone. Positive preimages are allowed. No counting bound on the branch words is needed.

Let $H$ be the AND of first cuts, $J$ the OR of last cuts. Compute the positive bits
```math
C=\bigwedge_i [r_i\ge1],\qquad V=\bigvee_i [r_i\ge m_i].
```
Rank comparisons are even score thresholds. Everywhere on the window, $`J\le f\le H`$. Where $`C=0`$, $H$ is exact, and where $`V=1`$, $J$ is exact. All first-yes down-cones have $`C=0`$, and all last-no up-cones have $`V=1`$. Consequently where $`C=1,V=0`$ we are exterior, regardless of how many centers were used or which labels we test.

Suppose a positive bit $F$ is exact just on the exterior throughout the desired consecutive subwindow of $d$ weights. For example take the AND or OR of one-sided rank tests covering its exterior. There need be no relation at all between $F$ and $f$ on the cones. There is an encoding with three addresses on the **whole** subwindow. Use address zero when $`C=0`$, address two when $`C=V=1`$, and address one elsewhere. Its five score cuts in order are

```math
C\lor H,\quad C,\quad C\land(V\lor F),\quad C\land V,\quad C\land V\land J . \qquad (18)
```

These are exactly the comparisons of twice the indicated address plus $f$. Their total price is $`S=O(|F|+\sum_i(s_i+1)+1)`$. If $`F\ge f`$ throughout, two addresses suffice. Take address $V$ and use
```math
V\lor(H\land F),\qquad V,\qquad V\land J . \qquad (19)
```
Indeed where $`V=0`$, either $H$ or $F$ is correct and both are upper bounds. Dually for $`F\le f`$ use address $C$ with cuts $`C\lor H,C,C\land(J\lor F)`$. This proves a one-NOT conversion in the latter two cases by binary readout, and at most two NOTs in (18). It also handles having one correct **direction** of coverage across the full subwindow without needing an answer of the other type on the exterior.

### Consequence for arbitrary starts

For $`k=3`$ in (18) or $`k=2`$ in (19) apply [the enabled ballot construction](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-graph-for-many-ballots-with-one-edge-per-data-bit). For any increasing bit on $r$ inputs of ordinary size $s$ with
```math
4s+2(r+1)+2+2\sqrt{k(r+1)}\le v/2,
```
this gives one positive answer on any specified $`\ell\le\min(r+1,\lfloor d/k\rfloor)`$ consecutive weights. Its size is at most $`TS+T(T-1)`$, $`T=8(r+1)k^4`$, taking $S$ to bound the cost of any odd comparison.

Here the use of **three**, without rounding to four, warrants explanation. Use $k$ disjoint copies in the cited placement, successively enabling them, for a total range of $`k\ell`$ weights. At each stage only the current ballot matters since earlier ones are no and later ones disabled. Denote the simultaneous address on that stage's yes and no variants by $`u_i,v_i`$. At the transition from the current no to the next yes, all data bits stay fixed and just one enable rises. The even comparisons in (18) or (19) imply $`v_i\le u_{i+1}`$. The sum of the $k$ odd comparisons equals the address plus the true bit. Thus
```math
\sum_{i=0}^{k-1}(u_i+1-v_i)\ge k+u_0-v_{k-1}\ge1 .
```
The [independent pairs and rounding proof](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction) uses only this inequality, $`k^2`$ stage and threshold choices and the positive price $S$. It gives the stated exact bound. No power-of-two assumption on $k$ is needed.

For example, for every large multiple of four $r$ choose $`v=640r,n=8v^2`$. This suffices for every increasing $r$-bit function of size at most $r$. Thus if $d$ diverges at all large lengths with one fixed polynomial price, the universal middle width diverges. Under the ordinary polynomial hypothesis the [padding implication](lift.md#scope-and-scale) yields growing positive widths at **every K3 start**, with one polynomial degree, on a changed schedule of lengths. For the [bounded branch lists](cylinder.md#a-full-graph-cube-outside-the-cones) the earlier conclusion needs no such rescaling or division by $k$. It also applies to arbitrarily many bounds each stable under one edit toward changing its vote. Such a bound can never equal the relevant maximal low or minimal high word.

## The largest geometric union and separate center promises

Now allow **every** opposed branch pair, and let every direct mixed word on every layer of the window serve as a center of its own label. Equivalently for the argument, exclude at least all these words when asking about the residue. This is a stronger concession to the geometry than the pin lists in (3). With separate recounting on each singleton total layer, the concession can actually be realized by one signed source. We do **not** assume that the resulting local center ranks are valid on the whole window.

For $`1\le d\le L^2`$ a necessary test for a positive answer on even this remaining exterior is the seed version of (5). Put the global graph full and one branch low, and set the two recursive children of the other branch to opposite constants so its fresh seed determines $f$. All words of the window on that restriction are incomparable with every permitted mixed center. Indeed the graph distance to the nearest mixed weight is at least $`Q-T_v`$ of order $v$, and comparable words within the window differ in at most $`d-1`$ bits. This also handles the plain nested centers with global graph weight in the middle third. The same argument works at the empty graph with one branch high. Ignored prefixes now give exactly (5) with the seed in place of HC and $`m_0`$ in place of $Q$. As in (4), one-sided validity only at one extreme and coverage at the other already suffice.

Conversely a seed answer with this interface supplies both branch votes by [the block shifts](lift.md#one-shifted-prefix-per-piece) for each seed followed by the positive majorities. Write $X,Y$ for these votes on the window. On that promise
```math
A=\mathrm{Maj}(X,Y,[|G|\gt T_v]),\qquad
B'=\mathrm{Maj}(X,Y,[|G|\ge W_v]),\qquad A\le f\le B' . \qquad (20)
```
They coincide with $f$ except possibly at opposed inputs of mixed graph weight. Here $`W_v,T_v`$ are the first yes and last no graph weights in [the layout notation](redesign.md#keeping-both-labels-at-every-address). In particular (20) is exact on the geometric exterior.

### Attainment under the ordinary hypothesis

Assume polynomial ordinary K3 size $`s_0`$. One fixed seed has ordinary size at most $`s_0`$ by the restriction just given. Take any fixed $`C_0\gt0`$ and $`d\le C_0 L/\log_2 L`$. Each seed interval of width at most $d$ has a positive answer of size
```math
(m_0+2)^{d+O(1)}(s_0+1)=n^{O(1)}
```
by [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), also [Fathi v1, Lemma 29](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf). Here $`\log m_0=O(\log L)`$. The exponent can depend on $`C_0`$ and the ordinary degree. Apply (6) with the seed replacing the graph and sum the prices over all seeds and shifts. This gives (20) at one polynomial degree.

Use [the weight addresses and reset (12)](redesign.md#setting-the-ends-before-preserving-keys) with $A,B'$ from (20) in place of $`A_0,B_0`$. On every opposed mixed input, $`A=0,B'=1`$, so the address is still total weight minus the start. Both labels occur at each of the $d$ addresses. Thus there are exactly $d$ actual runs on the window. Every remaining no goes to zero and every remaining yes to the last address. Two full-window endpoint cuts of this source now suffice on the stated exterior. The source costs at most the price of (20) plus $`O(d(s_0+n^3+1))`$ by sharing the individual weight comparisons.

On all opposed mixed words of **one** total layer there is just one address. Recounting there makes both labels centers at their respective ends. The same holds separately in every direct mixed singleton. Only $d$ local lists are needed, including all branch pins in each. On the larger window, however, those same words have all $d$ different ranks. Thus the construction has neither common validity for those recounted center ranks nor a decrease in the charged global count by this method. The exterior alone at this expanded set of centers cannot be substituted for (3) or (18).

## Even unrestricted pins do not rescue global validity

Finally keep all opposing mixed centers in central layers, and take cones by comparison even beyond their windows. Allow every branch pair. The first list must now accept yes inputs throughout the exterior. In the **full graph** seed restriction above, every input with ignored bits zero is incomparable with all centers. It is lighter than any center, while the graph is too heavy to lie below one. A seed no at the desired central weight also lies outside all cones. The graph is still too heavy, and both branches are low so no opposing center can be below it. By the AND at ignored zero, first coverage there would compute the entire seed positively.

Dually take the **empty graph** seed restriction with one high branch and ignored bits all high. Its weight exceeds every center and its graph cannot contain a mixed graph. A seed yes at the desired layer has both branches high, so no opposing center is above it. OR at ignored one would compute the entire seed. Both conclusions contradict [Kardeş (3) and the estimate after (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at polynomial price. The two failures also give the same endpoint vector at the same total weight. This last pair need not have the same graph weight. The [stronger observation obstruction](cylinder.md#a-decoder-that-also-sees-almost-all-edges) uses the fixed opposed cylinder.

## Checks

[Pins.lean](Pins.lean) checks (18), the upper case of (19), (20) and the extreme weight inequality, using only `propext` and `Quot.sound` in Lean 4.19.0 at trust zero. [pins.py](pins.py) checks 188 common-region cases and 233,464 graph-weight and vote cases. There were 75,780 mixed cases in which the per-layer rank success fails on the full window. The ballot extraction, branch placement and resource implications use the hand argument and cited dependencies.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Pins.lean")
python3 -B "$dir/pins.py"
node graph/github_math.cjs "$dir/pins.md"
```
