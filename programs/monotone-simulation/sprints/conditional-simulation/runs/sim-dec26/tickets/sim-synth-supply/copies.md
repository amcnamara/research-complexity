# An empty challenge within the simultaneous misses

**Stronger supply test across orders.** Keep [the exact old family, two orders and TABLE copy (1)–(2)](mark.md#orders-and-populations). Write $`P^\alpha_e(x,I)`$ for that copy's acceptance at rate $\alpha$. Everywhere here $e$ includes the **whole** paid representation with its polynomial menu. Its only required rejection is on the fixed TABLE layout at weight $`w+G`$. Fix any
```math
 0\lt\lambda\lt1/4,\qquad v^{-\lambda}\le\alpha\le1 .
 \qquad (12)
```
In particular $`2^{-G}`$ is allowed eventually. For every sufficiently large $v$ and every invariant family $U$ in [the second row](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md) consisting of simultaneous misses, suppose some entry of description length at most $`v^B`$ satisfies
```math
 \mathbb E_{x\in U} P^\alpha_e(x,\varnothing)\ \ge\ v^{-B}
 \qquad (13)
```
for one fixed $B$. This suffices for polynomial positive HC bands at **all** native starts of span $`\lceil\sqrt{\log_2 n}\rceil`$ on edge length $n$. The converse allows redesign. The implication itself needs no ordinary upper premise. The supply (13) is extra.

There is a barrier even to (13). At each sufficiently large order there is **one** qualifying invariant family on which every polynomial entry retaining rejection on just one additional layer in the range (21) below has success smaller than every inverse polynomial. In particular no exact ordinary HC representation, even after changing the gates arbitrarily while keeping that rejection, can supply this mean. An implementation deliberately correct only on the required layers remains possible.

### Relation to the earlier transfers

The original [one-gap substitution (19)–(22)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#small-changes-around-every-word-of-the-same-family) leaves a small freely programmable graph inside the misses. My interrupted test proposed replicating flags there and forcing a random hit. [TABLE at 23d6e73d7, (3)–(8)](https://github.com/amcnamara/research-complexity/blob/23d6e73d7d0deea3787b8f9a15c96f035def70c2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws/projection.md#a-coupling-that-hides-every-live-negative) gives a simpler first-position coupling across two full layouts. I use that coupling here. The upper supply in that proof is on the entire chosen law of lifts, which need not be invariant or occupy the stipulated fraction of $W$. Here we get the empty challenge conclusion on the restricted populations themselves. The extra arguments are the number of copies fitting at this density, the passage through the actual misses and the use of erased exterior links to test a later layer.

## A small variable graph and many copies per flag

Write $`\log=\log_2`$. For the parameters of [the old population](mark.md#orders-and-populations) take
```math
 q_0=\left\lfloor\frac{\sqrt{s}}{1000\log v}\right\rfloor,\qquad
 y=\lfloor q_0/2\rfloor,\quad u=\lfloor y^\theta\rfloor,\qquad
 0\lt\theta\lt1/2-2\lambda .
 \qquad (14)
```
For every base $`X\in W`$ and fixed weight $i$ on a $y$-vertex graph $Y$, the old substitution supplies a map with the following properties,
```math
 |\Psi_{X,i}(Y)|=a-i+|Y|,\qquad
 {\rm HC}_v(\Psi_{X,i}(Y))={\rm HC}_y(Y).
 \qquad (15)
```
It uses each input edge once. At a true $Y$ of weight $i$ the image is a simultaneous miss in $W$ at distance at most $`14s q_0`$ from $X$. To check this choice of width in the [original construction](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#why-all-the-indicated-tests-miss), $`G=o(q_0)`$, $`q_0=o(s)`$. The $`q_0`$ extras and the $`\lceil y/2\rceil+1`$ clique vertices with fewest residual contacts still cost at most $`2s q_0`$ contacts. The remaining extras have distinct missing partners. The two new blocks are joined to this remainder and to each other. Put $Y$ and isolates on the first block and no edges on the second. Missing pairs in the second outnumber $`q_0`$, so the missing count exceeds $s$ as required. Balancing the residual count uses the same $`7s q_0`$ bound. In particular the exterior padding links are untouched for all $Y$. All choices are fixed before the variable positions are filled.

Let $z$ be a graph on $u$ vertices, $`m=\binom u2`$ flags. Use an array with
```math
 l_0=\lfloor y/(16m)\rfloor,\quad L_0=l_0^2,\qquad
 \alpha L_0\ge v^{1/4-\theta/2-\lambda+o(1)} .
 \qquad (16)
```
For each flag create two independent vertex parts of size $`l_0`$ each. The $`L_0`$ pairs between them are its slots. All slots are distinct edge coordinates. We need the HC answer on $Y$ to be HC of the ORs of these arrays.

* Use $`\lceil u/2\rceil`$ guess parts with one choice per vertex name. Join guesses across different parts when the names differ.
* In the first part of each flag add two more vertices, one for each endpoint. Such a vertex is joined to every guess except guesses of that endpoint and to every member of its second part. It certifies omission. All unspecified pairs between distinct parts are present. There are no edges within parts.
* The graph uses $`2ml_0+O(u^2)`$ vertices before padding. Complete to $`\lceil y/2\rceil`$ parts by joined singletons and isolate all unused vertices. This fits for large $v$ since $`u^2=o(y)`$.

Every clique of the target size takes exactly one member of each part. If both endpoints are guessed it has to use a present slot. Otherwise an omission vertex works. Thus a true flag may use **any** slot independently of the other flags. This square number of choices per pair of parts matters to the exponent in (16).

Choose independently one uniform live slot in each array and set just it to $`z_j`$, leaving all other slots zero. With $C$ fixed edges $Y$ has weight $`C+|z|`$. For testing a layer $`|z|=h`$, compose (15) at $`i=C+h`$ and apply a uniform old vertex permutation. Denote the resulting word by $`x(z)`$. For every $z$ it has weight $`a-h+|z|`$ and the HC answer of $z$.

## Getting the right population

Draw $X$ uniformly on $W$, and independently draw $z$ from **any** law on true words of weight $h$. Write $\mu$ for the image law including the slots and final permutation. It is invariant and supported on the simultaneous misses. Conditional on $z$, slot choices and the permutation, each possible image determines its base up to $`14s q_0`$ edits. Hence its point mass is at most $`(r+1)^{14s q_0}/|W|`$. A probability bin $U$ of point masses in $`(2^{-j-1},2^{-j}]`$ for some $`0\le j\le r`$ has
```math
 \mu(U)\ge\frac1{2(r+1)},\qquad
 \frac{|U|}{|W|}\ge \frac1{2(r+1)^{14s q_0+1}}\ge 2^{-s^{3/2}} .
 \qquad (17)
```
At most half the mass is below the bins. The last inequality follows from $`\log(r+1)\le 2\log v`$ and (14). This is why the width was divided by a logarithm. For every nonnegative payoff its uniform mean on $U$ is at most $`4(r+1)`$ times its mean on $\mu$. The family is determined before choosing any response.

### Freezing the erasures

Independently in each array choose a uniform ordering of its slots and draw $`H_j\sim{\rm Bin}(L_0,\alpha)`$. The **first** slot is the live one. Use the first $`H_j`$ for a comparison mask. On a zero flag these constitute an ordinary independent product erasure conditional on the positive graph. On a one flag, conditional on the live slot, the other positions form a uniform order. Give a genuine independent mask there a count with law $`{\rm Bin}(L_0-1,\alpha)`$, using that order. Erasing the live negative in this case makes no difference since the live old edge is high. Erase elsewhere in the old input independently at rate $\alpha$. All assignments of TABLE groups, lift positions, high marks and guesses remain as in (2) and independent of these choices.

For the **circuit**, blank the negative at the live position of each array with $`H_j\gt0`$, keeping all fixed slots genuine. On a low flag this blanks a subset of the comparison erasure. On a high flag it costs nothing. On the remaining old coordinates we may keep any subset of the independent erasures. Thus for each true $z$, with either zero or one at each flag, the expected payoff on the circuit input dominates the original empty-challenge mean. In a group fixed by a guess there is no varying negative. Incompatible guesses at weight $a$ fail their guards. This comparison never conditions on a prior acceptance. It also follows by comparing just the **first** hit on zeros, dispensing with any density-ratio estimate.

After fixing all draws the only possible negative flag inputs are in
```math
 D_0=\{j:H_j=0\},\qquad
 \Pr[D_0\ne\varnothing]\le m\exp(-\alpha L_0).
 \qquad (18)
```
All guards on the old positive word remain in the circuit. Each TABLE copy rejects false words of old weight through $`a+G`$ by the [marked high group argument](mark.md#the-common-population-and-the-paid-circuit). In particular this applies to every false $z$ through $`h+G`$.

## Consequence at all starts

By (13) and (17) the average is at least $`v^{-B}/(4(r+1))`$. The probability in (18) is smaller than every inverse polynomial by (16). Some fixed draw with $`D_0=\varnothing`$ gives a positive separator accepting at least fraction $`v^{-B}/(8(r+1))`$ of the original true law, at size at most $`v^B+O(r^2+1)`$. This size includes the two guards. All copy choices are constants. No copy-selection gates or evaluations of the base graph are left.

Use the uniform law on each remaining nonempty set of true words at that layer. With
```math
 R_0=\lceil8(r+1)(m+1)v^B\rceil,\qquad
 T_0=R_0\big(v^B+O(r^2+1)\big)
 \qquad (19)
```
the OR of at most $`R_0`$ copies covers every true word at price at most $`T_0`$ since $`2^m\exp(-m-1)\lt1`$. An empty layer uses zero. Reject all false words through $`h+G`$. For a band OR the answers at starts in the band with the corresponding positive lower weight guards. All starts share the answers. As $v$ increases the widths in (14) are unbounded and successive **upward** steps are eventually at most one, even with the denominator and floors. Thus every sufficiently large $u$ occurs, with $`v=u^{8/\theta+o(1)}`$. All prices are polynomial at one degree. The converse uses a positive physical band at $N$ as in [the end of the transfer](mark.md#the-common-population-and-the-paid-circuit). This proves the unconditional equivalence of existence with the additional supply (13).

## A single later false layer rules out the mean

Keep $q_0,y$ in (14). Here change $u$ to $`\lfloor(\log v)^4\rfloor`$ and use $`m=\binom u2`$ flags. Let $`h=\binom{\lceil u/2\rceil}2`$. Use a uniform minimum true graph in (17). The resulting $U$ is one family per order, independent of the signed circuitry, guesses, erasure rate and later layer.

We need the following positive size fact. For any fixed polynomial price in $v$, a positive circuit on $u$ vertices rejecting **all** false inputs covers at most $`v^{-\omega(1)}`$ of the minimum true words. In fact the HC size bound is
```math
 2^\Lambda,\qquad \Lambda=\Omega(u^{1/4}\log u)=\omega(\log v).
 \qquad (20)
```
Use [Cavalar, Kumar and Rossman v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20) at $`\delta=1/12`$, clique size $`j=\lfloor(u/128)^{1/4}\rfloor`$ on $`j^4`$ vertices. Join a clique of size $`\lceil u/2\rceil-j`$ and isolate unused vertices. This fits and is a projection. If a circuit covers fraction $f\gt0$ of minimum true words, the OR of $`\lceil (u+1)/f\rceil`$ independently permuted copies can cover them all by the union bound on $`2^u`$ words. By positivity this decides HC. Thus the bound on $f$ follows.

For this $U$ and every fixed polynomial size cap, suppose $e$ rejects every false layout word at weight $`w+\Delta`$ for **any one** integer
```math
 m-h\le\Delta\le\lfloor\alpha r/100\rfloor .
 \qquad (21)
```
Then
```math
 \mathbb E_{x\in U} P^\alpha_e(x,\varnothing)\le v^{-\omega(1)} .
 \qquad (22)
```
This holds at (12), even whenever $`\alpha s/(\log v)^{19}\to\infty`$. The later rejection on its own suffices for (22). In particular it cannot be retained as an extra requirement alongside $`w+G`$ in (13). Equation (21) concerns physical words on the fixed TABLE layout with arbitrary matching values.

### Preserving enough blank zeros

Fix a menu pair $`c,J`$. There are two cases.

1. If $`|J|\gt v^2/100`$, a maximal matching in $J$ has at least $`\lfloor v/200\rfloor`$ pairs by endpoint coverage. The final permutation in $\mu$ sends a true clique to a uniform $k$-set. Compatibility requires that it contain no pair of this matching. The probability is at most $`(v+1)(3/4)^{\lfloor v/200\rfloor}`$ by including vertices with probability one half and conditioning on size $k$ at a binomial mode. The guard already gives (22) on $\mu$.
2. Otherwise reserve $`\lfloor v/10\rfloor`$ missing old links from each exterior vertex to the $p$ padding vertices of (15). There are enough, since $`p-3v/8\gt v/10`$ eventually. These positions are constant zero in the substitution. Even turning them all on leaves exterior degrees below $`k-1`$. After omitting $J$ and $c$, at least $`v^2/30`$ positions remain. Keep the blank live negatives at all these positions hit by the independent erasure. Except with probability $`\exp(-\Omega(\alpha v^2))`$, there are at least $`\alpha r/100`$ hits by the binomial lower tail. The choice of positions precedes the mask and is independent of the variable flag values.

In the second case, fix a draw with enough hits, and suppose the guards pass on a **false** $z$ of arbitrary weight. The represented word is $`x(z)\setminus J`$, since $c$ is high. Its weight $a'$ satisfies
```math
 a\le a'\le a-h+m,\qquad 0\le a+\Delta-a'\le\Delta .
 \qquad (23)
```
Raise exactly $`a+\Delta-a'`$ of the retained blank live positions. Each adds one to the physical weight and switches its data group high. The new old graph is contained in $`x(z)`$ plus the reserved links. It is false by (15) and the exterior degree bound. The genuine physical layout now has weight $`w+\Delta`$ and dominates the supplied rails. Rejection on that one layer proves rejection on the entire false flag cube. This argument uses no unpriced ability to alter a genuine negative.

The exception in (18) has probability smaller than every inverse polynomial since $`L_0=\Theta(s/(\log v)^{18})`$ here. Outside both exceptions each frozen circuit is positive, costs at most the entry price plus $`O(r^2+1)`$ and rejects all false flags. Apply (20), then average over all draws. The dominance comparison works for each fixed guess, including the discarded case of large $J$ by its guard. The estimates are uniform, so polynomial lists of copies, new polynomial menus and unions of their winning events still give a smaller than inverse-polynomial bound. The transfer factor $`4(r+1)`$ from (17) preserves it. This proves (22).

In particular if a supplied circuit at (12) meets (13) on this family, then at **each** later weight in (21) it has some false hit. The hits and proofs can differ with the weight. This differs from [the earlier common false chain](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/result.md#the-same-proof-on-the-false-side), which used a different population and masked law. No bound on the density of late hits is claimed.

## Narrower range using the separate sparse lower input

The following refinement assumes the [degree-three matching lower input at 377e003c, lines 92–107](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107). A bipartite host with $u$ vertices per side and $`m\le3u`$ allowed edges requires size $`2^{c_0u}`$ for positive circuits separating perfect matchings from all subgraphs without one, for a fixed $`c_0\gt0`$ and all large $u$. Passing between the host and complete array costs at most polynomial overhead by ignoring or setting unused inputs to zero. I take this premise separately and have not rebuilt its proof.

Suppose
```math
 R=\alpha s/(\log v)^4\longrightarrow\infty,\qquad
 \log v\ll u\le (\log v)R^{1/4},\qquad
 2u\le\Delta\le\lfloor\alpha r/100\rfloor .
 \qquad (24)
```
Here $`\log v\ll u`$ means $`(\log v)/u\to0`$. For each choice of $u$ there is one family giving (22) throughout the indicated range. In particular for any prescribed starting displacement growing faster than $`\log v`$ within that range of available erasures one may take $u$ sufficiently slowly growing relative to it. The family can depend on that choice.

Use the $m$ edge flags of the host and $`h=u`$. Again take $`l_0=\lfloor y/(16m)\rfloor`$ and $`L_0=l_0^2`$. For each left vertex use a guess part choosing an incident host edge, joining guesses across parts when their right endpoints differ. In the first part of a flag array add just one bypass vertex, incompatible with the guess of **that** edge and joined to every member of the second part. Other cross links are present except for the prescribed array slots. This realizes the existence of a perfect matching in the OR flags by the same transversal argument, with $`O(m l_0+u)`$ vertices before padding. Thus (15), (17) and the exterior refilling proof apply with the host predicate in place of the smaller HC.

There is a law on perfect matchings on which **every** positive separator of size at most $`2^{c_0u/4}`$ rejecting all negative flags wins at most $`2^{-c_0u/4}`$. Otherwise, on every remaining nonempty subset of perfect matchings under the uniform law one could cover more than that fraction. At most $`\lceil(m+1)2^{c_0u/4}\rceil`$ such copies would cover every perfect matching, contradicting the lower bound. Use this law in (17).

We now allow some unhit arrays. We have $`\alpha L_0=\Omega(R^{1/2})`$ by (24). Independence and a union bound show that for $`\tau=\min(1/4,c_0/8)`$,
```math
 \Pr[|D_0|\gt\tau u]\le 2^m \exp(-\tau u\alpha L_0)=\exp(-\omega(u)).
 \qquad (25)
```
A frozen circuit $C_0$ outside this exception uses negatives only in $`D_0`$. It rejects all false flag settings by (23). Form the positive circuit
```math
 \bigvee_{A'\subseteq D_0}
 \left([A'\subseteq z]\wedge C_0((z\setminus D_0)\cup A')\right).
 \qquad (26)
```
Each occurrence fixes all exceptional signs. This covers every old acceptance by using $`A'=z\cap D_0`$ and remains sound by containment. The size is $`2^{\tau u}v^{O(1)}\le 2^{c_0u/4}`$ eventually. This larger cost is only in the lower-bound comparison. Applying the host law, the same two exterior cases and (17) proves (22) under (24). The expansion in (26) supplies no polynomial upper bound.

## Checks

[Copies.lean](Copies.lean) checks the first-position inclusion, preservation and soundness in (26), (23) and the weighted bin inequality in (17). [copies.py](copies.py) checks 2,120 array rows, 92,464 prefix and sign cases, 4,096 Boolean expansion cases and 421,199 late weight completions. With [the same setup](mark.md#verification) and `Copies.lean` at trust zero only `propext`, `Classical.choice` and `Quot.sound` occur. Run `python3 -B copies.py`. The growth estimates, embedded distributions, full counting proofs and positive lower inputs remain hand arguments or attributed premises.
