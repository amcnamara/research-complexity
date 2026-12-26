# Degree-dependent winners on dispersed star forests

**Confirmed for regime 2.** I checked [spread.md (19)–(23)](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/spread.md) at `e8c419eeb943b61ddfd4011765430f28010aa9d0` through the union on one band. There is a common reference distribution of **labelled degrees** for each old weight. Each entry can produce every typical vector with at least half its reference probability. The graphs themselves may vary by entry. That distinction is enough to use an arbitrary choice of winner from the vector. No degree selector is needed inside the circuit.

**Scope and exposure.** The pin matches all 15 SHA-256 values in the manifest for `sim-synth-carriers` and its return. I used `git show` for the pinned files. My statement-only freeze recorded substantial exposure through `sim-check-scattered`, including earlier reviews of placements, band arguments, proof restrictions and sampling. I may have seen related statements or hints. I had not deliberately checked this precise implication. I tested a winner that exploits the entire vector, concentrated requests, nearly saturated forests, overlaps, endpoint weights and the charge for a single circuit. The higher density regime, exact NOT selector, negative examples and later extensions are outside this verdict.

## Statement checked

Use labelled HALF-CLIQUE at order $V$ with $`N=\binom V2`$ and threshold $`K=\lceil V/2\rceil`$. Assume eventual ordinary size at most $`N^A`$. At every sufficiently large order also assume one integral $`w\in[N/3,2N/3]`$ and one list of $`L\le N^D`$ entries of size at most $`s\le N^C`$. Each is a binary AND/OR DAG on genuine edge and complement rails. Count every gate including input inversions once, with free constants, wiring, sharing and fan-out. Every entry rejects every false graph at $`w+g`$, where $`g=\lceil\sqrt{\log_2 N}\rceil`$.

Each entry $j$ has a star forest $`E_j`$ with $`m_j\ge N^\beta`$ edges, at most $`m_j N^{-\xi}`$ per component. For each labelled degree vector of true graphs at $w$, one entry works on **every** such graph of that vector. For each graph there is an accepting proof requesting at most $`m_j N^{-\gamma}`$ distinct negative labels from $`E_j`$. A proof chooses a true child at each used OR and takes both at each used AND. I used the [rail convention](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/demand.md) and the order of quantifiers in [degrees.md (11)](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/degrees.md). The list premise suffices for the proof. The ordinary size bound alone does not supply it here.

All six exponents are fixed and positive. At old order $v$ take

```math
r=\binom v2,\quad d=1+\lceil\sqrt{\log_2 r}\rceil,\quad
\eta=\min(\beta/8,1/16,\gamma/8,\xi/4),\quad
V=\lceil r^{4/\eta}\rceil.
```

At every sufficiently large $v$ and for each band of at most $d$ consecutive weights in $`[0,r]`$, the bound verified is $`8dL(r+1)(s+1)`$ positive binary gates, using the list at that $V$. The answer is exact on the band for labelled HC with threshold $`\lceil v/2\rceil`$, unconstrained elsewhere.

## A common degree histogram

**Capacity.** Here $`N=\Theta(r^{8/\eta})`$, $`g=O(\sqrt{\log r})`$ and $`g\ge d-1`$. Use (13) with $`\Delta=1/16`$ and no density offset. A star forest has $`m_j\le V-1`$ and each component has size at most $`m_jN^{-4\eta}`$. Thus no entry needs the single-star option. Put

```math
b=2\left\lfloor\frac{V N^{-\eta}}{32(r+1)}\right\rfloor,\quad
b_j=2\left\lfloor\frac{\min(m_j,V/16)N^{-\eta}}{2(r+1)}\right\rfloor,\quad
B_*=(r+1)b.
```

Since $`\min(m_j,V/16)\ge m_j/16`$, $`b_j=\Theta(m_j N^{-\eta}/r)`$, uniformly after rounding. In particular $`b_j/r\to\infty`$ by $`\beta\ge8\eta`$ and $`r=\Theta(N^{\eta/8})`$. Also $`B_*\log V=o(V)`$. These estimates allow $`a+g\le2r\le b_j`$ eventually for every old weight $a$.

**Compatibility.** I rechecked the [record construction](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) and [star layout](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md) with the OR rule of the pinned extension. Use $r$ data groups and one ignored reserve group with $b$ slots each. The increasing predicate on slots is HC of the data-group ORs. A certificate consists of membership bits for $`\lceil v/2\rceil`$ old vertices. Check the count and require the appropriate OR for every pair of members. The compatibility description uses $`O(B_*\log V+v\log v+r)=o(V)`$ local gates. It specifies graph constants.

Use parts for the slot bits, guessed bits and each gate's consistent local assignments. Join records of distinct parts when their common wires agree and require output one by a singleton. Add $`B_*`$ singleton anchors. Each slot's value-one record has one conditional link to its assigned anchor, with the other anchor links high. This makes each slot a single edge even under fan-out. A transversal witnesses an accepting subword of the high slots. Monotonicity gives acceptance on the actual slots, and an actual witness fills a transversal. The argument also covers unused reserve positions. Repeated use of an anchor for several slots does not change the condition on any of their links.

Complete to $K$ parts with fully joined singletons. The core has $`p=K+o(V)`$ vertices. Each misses only $`o(V)`$ core neighbors. The $`z=V-p`$ spares are independent, each missing the same two private padding singletons. A clique using a spare meets at most $`K-2`$ core parts, so cannot attain $K$. Even a false old input just short of the threshold stays false with all available spare links and arbitrary reserve changes.

**Row totals.** Fix an old weight $a$. On this layer the core has $B$ edges including exactly $a$ high slots. Reattaching a slot moves one conditional link while preserving the number of other links. Thus $`B=\binom p2-o(V^2)`$ is fixed. For the required cross links,

```math
X=w-B,\quad \frac{X}{pz}=2\frac{w}{N}-\frac12+o(1),
\quad h=\left\lfloor\frac{X}{p-2}\right\rfloor,\quad
D_0=p-1+h,\quad D_1=D_0+1 .
```

The fraction lies between $`1/6-o(1)`$ and $`5/6+o(1)`$ at both parities, giving linear slack in the cross counts. At all slots low, compensate each value-one record for its missing core links by adding that many to its baseline of $h$ cross links. Give every anchor $h$ plus its number of slots. Each has degree $`D_0`$ initially. The total anchor increment is exactly $`B_*`$. Each value-one record has an invariant deficit, including its one missing anchor link. Other exceptional rows take $h$. The two private rows take zero.

Give disjoint groups of $`\lfloor p/8\rfloor`$ ordinary singleton rows $h$ and $`h+1`$ cross links, respectively. After rounding the baseline, the total adjustment is $`O(V)+o(V^2)`$. Distribute the balance evenly over the remaining $`\Omega(V)`$ ordinary rows, a change of $`o(V)`$ per row. All counts fit. Use consecutive intervals of a cyclic list of spares, continuing the count between rows. A row makes at most one lap. The degree of each spare depends only on $X$ and its fixed place in that list.

No data group raises more than one slot. Use disjoint anchors across groups. Raising $a$ slots therefore changes exactly $`2a`$ distinct endpoints from $`D_0`$ to $`D_1`$. All other degrees have a common multiset. Denote the final counts of these classes by $`n_0,n_1`$, with $`p_s=n_s/V`$ bounded below by a positive constant for $`s=0,1`$. Let $`\mu`$ be uniform on labellings of the entire final histogram, including any other degrees. The initial law $`\nu`$ is uniform with counts $`n_0+2a,n_1-2a`$. Its represented graph has weight $`w-a`$. Both laws are independent of the entry and of which old edges are high.

## Common typical vectors

For each entry separately assign whole star components greedily to a lightest one of $`r+1`$ bundles. If the maximum component size is $`d_*`$, induction gives a load range at most $`d_*`$. Thus each bundle has

```math
k_i\ge m_j/(r+1)-d_*\ge m_j/(2(r+1))
```

eventually. Their vertex sets are disjoint. Write $`k_{i,ss}(u)`$ for the number of bundle edges with both labels of class $`D_s`$ in vector $u$.

For (20) I used an independent check by **whole components**. Generate independent indicators of class $`D_s`$ with probability $`p_s`$ before conditioning on their total. Each star of size $l$ contributes a count between zero and $l$, of mean $`lp_s^2`$. Contributions across components are independent and $`\sum l^2\le d_*k_i`$. Hoeffding at deviation $`k_i p_s^2/(16r)`$ gives failure at most

```math
2\exp\left(-\frac{k_i p_s^4}{128 r^2 d_*}\right).
```

Conditioning the count of labels to be $`n_s`$ costs at most $`V+1`$ since it is a binomial mode. This yields the marginal under $`\mu`$ for that class. The [vertex exposure argument](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/reach.md) in the source also suffices, since the sum of squared degrees in a bundle is at most $`2k_i d_*`$. With the weaker $`d_*\le m_jN^{-2\eta}`$ the exponent still dominates a constant times $`N^{2\eta}/r^3`$, a positive power of $N$. A union over $`2L(r+1)`$ tests leaves a set $G$ of mass at least half eventually. No independence across forests or degree classes is used.

**Actual draw.** Pick $j$ uniformly, sample an initial vector from $`\nu`$, and sample $`b_j`$ distinct edges uniformly from the $`00`$ edges of each bundle. Abort to zero on insufficiency. Place each selected center on a separate anchor and each selected leaf on its own value-one record. An isolated edge has fixed orientation. These placements are consistent since different components are vertex disjoint. Unselected slots can use fresh anchors, since there are as many anchors as slots. Complete the rows as above and label all remaining roles by matching their initial degrees. Every prescribed role has degree $`D_0`$ and the initial counts agree. This works before the live positions are chosen.

Each data group independently makes one uniformly chosen designated edge live with rails $`(x_i,0)`$. All other data slots are genuine low. In the reserve, give $`a+g`$ uniformly sampled designated edges rails $`(0,0)`$, leaving all others genuine low. Fixed positions elsewhere receive both genuine constants. Each change applies to every occurrence of that label.

## Checking (21)–(22) by choosing edges first

Fix any old true input of weight $a$ and its set $S$ of high indices. Work at one fixed entry. For a final vector $`u\in G`$, mark one $`11`$ edge per bundle in $S$. These edges have $`2a`$ distinct endpoints. Lowering all their labels yields an initial vector $`u'`$. Each changed bundle gains at most $`2d_*`$ edges of type $`00`$, even if an endpoint is a hub. Unchanged bundles, including the reserve, keep their counts. Uniformly in the marks,

```math
b_j\le k_{i,00}(u')\le (1+1/(8r))k_i p_0^2.
```

Indeed $`b_j/k_i=O(N^{-\eta})`$, $`r d_*/k_i=O(r^2N^{-2\eta})=o(1)`$, and (20) holds with slack $`1/(16r)`$. Thus **every** tuple contributing to this final vector avoids abort.

For an independent comparison, first sample the marks uniformly from the full bundles indexed by $S$, one per bundle, independently. Then sample $`\nu`$ conditioned on having class zero at all marked endpoints and raise them. This experiment uses $S$ only in the analysis. Let $`P_0`$ be the probability of this conditioning event under $`\nu`$ for any fixed tuple. Let $`P_1`$ be the corresponding probability of all endpoints being class one under $`\mu`$. Sampling without replacement gives

```math
P_0=\prod_{l=0}^{2a-1}\frac{n_0+2a-l}{V-l}\ge p_0^{2a}=x,
\qquad
P_1=\prod_{l=0}^{2a-1}\frac{n_1-l}{V-l}\le p_1^{2a}=y .
```

For fixed marks the other labels are uniform with the same remaining counts before and after raising. Thus the auxiliary law is also uniform final labelling conditioned on the marked endpoints being class one. If $R$ is its mass at $u$, then

```math
P_1 R=\mu(u)\prod_{i\in S}\frac{k_{i,11}(u)}{k_i}
\ge \frac{15}{16}\mu(u)y.
```

Here (20) gives a factor at least $`1-1/(16r)`$ per high bundle after normalization, and $`a\le r`$. In particular $`R\ge15\mu(u)/16`$.

For each compatible tuple $t$, denote the joint masses of $`(u,t)`$ in the auxiliary and actual laws by $`R_t`$ and $`A_t`$. In the actual procedure each eligible high edge is live with probability $`(b_j/k_{i,00}(u'))/b_j`$. All choices in zero and reserve groups sum to one for this initial vector. Thus

```math
A_t\prod_{i\in S}\frac{k_{i,00}(u')}{k_i}=P_0 R_t .
```

The product on the left is at most $`(8/7)x`$. Indeed $`(1+1/(8r))^{-a}\ge(1-1/(8r))^a\ge7/8`$. It follows that $`A_t\ge7R_t/8`$. Summing over the disjoint marked events gives at least $`105\mu(u)/128`$ actual mass, more than the half required. Empty products give the same comparison at $`a=0`$. The ratio $`P_0/P_1`$ equals the source's factorial ratio, which checks its direction. The actual distribution retains all abort mass at the zero answer. There is no renormalization on successful placement.

## A graph-dependent proof and one positive circuit

**Coverage.** For each fixed true input the preceding calculation realizes every good vector by a true graph of weight $w$. Choose a winning entry for each such vector by the hypothesis. Even if this entry minimizes the probability of that vector, its actual mass there, conditional only on buying that entry, is at least $`\mu(u)/2`$. For a graph so obtained choose a witnessing proof from the graph and entry. Its negative requests form a set $T$ of labels. The argument never enumerates or samples all proofs.

Condition on the layout through designation and role assignment, and on the resulting physical graph. Every old zero leaves its entire group low under any live choice. Hence its still hidden live edge is uniform over the $`b_j`$ designated edges, and the suppressed reserve positions remain a uniform subset. These choices leave the graph and chosen proof unchanged. Used positive leaves stay true. A high live edge never needed its complement. Only zero live positions and suppressed reserve positions can remove a requested negative. Since the groups are disjoint and these positions all lie in $`E_j`$, the conditional conflict probability is at most

```math
\frac{(1+a+g)|T\cap E_j|}{b_j}
\le \frac{(1+a+g)m_jN^{-\gamma}}{b_j}
=O(r^2 N^{\eta-\gamma})=o(1).
```

This uses the full forest in regime 2 and implies (23). It holds even if all inexpensive requests concentrate on one bundle. A surviving proof still accepts by induction over used gates with the same substitutions at every occurrence of a label. Summing over good vectors gives success at least $`(1/2)(1/2)(1/2)/L=1/(8L)`$ from their common mass, the profile comparison, proof survival and the uniform index choice.

**Soundness.** For any false old word of weight $`t\le a+g`$, the physical graph has weight $`w-a+t`$. Raise exactly $`a+g-t`$ suppressed reserve bits. They are available even at $`t=0`$ and ignored by the predicate. The graph remains false, now at exactly $`w+g`$. Its genuine rails dominate every supplied rail coordinatewise. In particular the supplied pair $`(0,0)`$ is below both the genuine low pair $`(0,1)`$ at a live zero and the genuine high pair $`(1,0)`$ at a raised reserve. Positivity in both rails and upper-layer rejection force every draw to reject. Intermediate weights need no accuracy premise.

**Band union.** I used the per-layer accounting in [stars.md](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-carriers/stars.md) and rechecked the [TABLE union through (21)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md). For one old weight $a$, sample $`q=8L(r+1)`$ independent draws. The probability of missing any true word on this layer is at most $`2^r\exp(-(r+1))\lt1`$. Fix a successful list. If the layer has no true graph the zero answer suffices. The assumed lists are nonempty since a threshold clique fits at each sufficiently large central weight.

For a band of $`l\le d`$ weights take one such list per weight. Every false input in the band has weight at most $`a+d-1\le a+g`$ for **each** selected $a$. Every true input is covered by the list for its own weight. This includes bands touching zero or $r$. Use one binary OR over all copies. If the band is nonempty the cost is bounded by

```math
lqs+(lq-1)\le dq(s+1)=8dL(r+1)(s+1).
```

The same bound holds for the empty promise by a constant. Only the selected entry is bought in each copy. A live positive rail is a wire, with a zero negative rail. All other rails are constants. The original gate count already includes input inversions, and no inversion survives the substitutions. All placements, proof choices used in the analysis and sample lists require no runtime computation. The fixed enlargement gives a polynomial in $r$ with one exponent for all starts and sufficiently large orders since $`L\le N^D`$ and $`s\le N^C`$.

This supports the [reuse obligation](../../../../../../OBLIGATIONS.md) under the additional list condition. What remains open here is whether the ordinary size hypothesis provides this common choice of inexpensive entry at each labelled degree vector with the required forest parameters. A price statement for separate graphs would change the quantifiers at the coverage step.

## Verification and replay

From the repository root run `python3 -B programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-degrees/stress.py` and `sh programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-degrees/check-lean.sh ../math`. The latter takes a built Mathlib project as its argument.

* [Transport.lean](Transport.lean) verifies the finite product estimate, the $`105/128`$ comparison given the counting identities and numerical bounds, summation over a vector-dependent winning entry, and the flattened OR cost. [check-lean.sh](check-lean.sh) also retrieves and hashes the pinned `Spread.lean` and checks it. The relevant parent results are `backward` and `twoEnds`. All printed axioms are within `propext`, `Classical.choice` and `Quot.sound` for Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal. The probability space and counting identities, graph construction, concentration, conditioning, asymptotics and complete circuit implication are hand proofs.
* [stress.py](stress.py) compares 60,960 placements to the experiment choosing the raised edges first. It checks 30,063 profile identities with a third degree class and three overlapping forests. On the union of their supports, 211 input/profile pairs occur at every entry and 16,325 are absent at some entry. Even the smallest total success across separate entries can overstate the sum of the profile minima. This is a finite diagnostic of the simultaneous estimate, outside its promised large-order range.
* The script also checks 74,844 request counts, 456 reserve completions and 4,500 histogram cases including different anchor loads, both parities and the two central endpoints. The miniature core uses copied input records to isolate the degree calculation. For $`\beta=\gamma=1/4`$, $`\xi=1/8`$, $`\eta=1/32`$ it checks 21 instances of the enlargement with integer roots and nearly saturated components. Among the tested orders $`v=4,\ldots,13,31,128,1025`$, the convenience estimate $`g\le r`$ fails at 4 through 9. It holds eventually by the logarithmic estimate above.
* I replayed `backwards()` in the pinned `spread.py` and obtained 11,352 inverse probabilities and 9,640 marked placements. These arithmetic tests establish no asymptotic thresholds.

## Prior work and scope of comparison

[Jukna and Lingas, STACS 2019, Lemmas 2.2–2.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=6) bound the function of a monotone subcircuit and the probability of retaining an implicant with controlled negation width. Their source computes a monotone function. Here only upper-layer rejection is assumed for all entries. The reserve completion supplies soundness and the proof price is restricted to one forest. [Kardeş v1, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) uses multipartite compatibility for a different predicate. The current argument additionally controls individual slot edges and the entire degree histogram. [Lemma 5.1 of the same preprint](https://arxiv.org/pdf/2612.00464v1#page=10) puts the band width in the size exponent under an ordinary-size premise.

The component count uses [Hoeffding 1963, Theorem 2](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=4). For the related bounded differences estimate see [Warnke v1, Theorem 1](https://arxiv.org/pdf/1212.5796v1#page=2). The elementary exposure argument in the pinned dependencies uses the vertex degrees as coordinate bounds.

The shared program and cumulative searches for labelled degrees, star forests and monotone clique bands also located the earlier common-forest review. I checked the actual versions of TABLE and LIMIT linked above. The programs and papers indexes used vectors where available. Stale local history, artifact and DOI vectors fell back to lexical results. I checked titles, references and citing records including arXiv 2612.00464 and 1212.5796 and DOIs `10.4230/LIPIcs.STACS.2019.41`, `10.1016/j.jcss.2022.05.003`, `10.1017/S0963548315000103`, `10.1017/CBO9781107359949.008`, `10.1080/01621459.1963.10500830` and `10.1007/BF02579324`. The local snapshots cover S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 updated through 2026-12-25 and the July 2026 Crossref to arXiv links. Some lists were empty or truncated. The Kardeş and Hoeffding identifiers lacked local S2AG matches. The cited versions govern the comparisons. Other editions and priority remain open.
