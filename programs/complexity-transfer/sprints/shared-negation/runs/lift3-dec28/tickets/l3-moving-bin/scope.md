# Moving the band with growing input sets at each output

**Candidate · circuit.** Here is a single physical separator with [the reviewed all-order budget](scale.md#all-sufficiently-large-orders-and-the-reviewed-subsequence), strict [reversals at every shift](order.md#different-comparisons-at-every-shift), and a quantitative obstruction for **positive maps of any gate count** subject to the following input conditions. Use [the exact residual and original costs](activation.md#physical-comparison). Fix one implementation before any restriction. The same proof separately gives the reviewed subsequence budget.

Use either type of [one-sided cover](cover.md#cover-promises-and-scope) of a canonical band of at least two ranks. In particular a single direct translation must work on all required inputs of both signs. Let $`1\le T=o(P)`$. For **each map separately** allow the following.

* Choose up to $cP$ exceptional source coordinates used anywhere, for small enough fixed $`c\gt0`$. For each of the $P$ physical outputs $o$, choose a further input set of size $`d_o`$. The output is an increasing Boolean function of those inputs and the exceptional coordinates. Require $`\sum_o d_o^2\le PT`$. All inputs and functions can be different for each map. This is a condition on which original variables can affect the outputs, even through shared producers.
* At a reserved socket of a free large task, fix all other source variables arbitrarily. For a **positive** cover, every zero of an output as a function on this socket must be certifiable by fixing at most $`q_*-1`$ of its permission bits. For a **negative** cover impose the same condition on ones. Here $`q_*=2^{32784}`$ is the original fixed alphabet. A certificate forces the output value on the full remaining cube. Only sockets disjoint from the exceptional coordinates need obey the condition.

Reading at most $`q_*-1`$ bits of each such socket per output suffices for either sign. For a positive cover, a conjunction of positive clauses each using at most this many bits of that socket also suffices, irrespective of the number of clauses. For a negative cover use a disjunction of positive terms with that bound. The other parts of the map can be unrestricted within the displayed input bounds. In particular every positive map with at most a sufficiently small constant times $P$ binary gates fits at $T=1$, by taking all raw gate inputs as exceptional. The separate [small gate proof](cover.md) also permits signed gates.

There are constants $`\delta,\gamma\gt0`$ uniform over the maps, bands and $T$. If every target satisfies $`h_i-l_i\lt\delta P/T`$, then a cover requires

```math
                       m_{\rm maps}\ge 2^{\gamma P/T}.               \qquad (20)
```

Thus if each interval receives its own cover with $`2^{o(P/T)}`$ maps, the disjoint packing has size $`O(T)`$, even pooling all bands, targets, controls and both orientations. Each cover can choose its source after seeing the full circuit. A direct move by wires and constants retains the literal receiving price $`S=P^8`$. For gates, calls and combining tests charge actual joint size [as before](cover.md#cover-promises-and-scope). We prove (20) even without imposing that last price condition on the maps.

## One circuit with the strict comparisons

Use (18) with $u=7$ and $`B=2^{32}`$. Choose the [active density and the available prefix](../l3-certified-windows/translation.md#restoring-a-fixed-template) so $`4F\le N\le P/B`$, $`N=\Theta(P)`$. Indeed there is a fixed linear supply of exterior incidences before discarding active ends. Shrink the fixed active fraction enough, and truncate the available list. All three large tasks still have linear order, and the number of logarithmic trials is still $`\Theta(P/\ell)`$. Use the following perturbation in place of $`b_1`$ in (18).

```math
                 b_1=B\left(e+2\sum_{t=1}^N s_t a_{i(t)} b_{j(t)}\right).
                                                                    \qquad (21)
```

As in the reversal test, use one unmarked reserved socket per chosen permission, disjoint from the prefix. Take **two lists of linear length** $r$ each, leaving room for $e,f$. Use the first $N$ pairs from the cyclic matchings $`(i,i+d\bmod r)`$ for $`d=0,1,\ldots,r-1`$ in order. The pairs are distinct for large $P$ and each input appears in at most $`\lceil N/r\rceil=O(1)`$ of them. All constants may depend on the fixed installation. This bounded multiplicity will matter for growing $T$.

Now $`|x_{\rm phys}|+b_1\le P+B+2BN\le4P`$ eventually. The price and actual search in (18) apply unchanged. The perturbation adds an **integer** after dividing by $B$. On the two equal-weight, equal-rank rectangle settings for pair $t$ versus $e,f$, the added integer is respectively zero versus one before $t$, two versus one from $t$ on. The other floors agree. Thus every two distinct prefix lengths reverse a strict comparison on the same physical circuit.

This implementation also allows the [old grid](order.md#the-old-compensated-grid-on-this-same-circuit) on its stated fixed-witness comparison. There is no leading cell to clip here. Lift the old guards of width $w$ to $`p_0+b`$ by the same OR over possible nonnegative $b$ values and clip above and below by the actual score cuts. For $u=8$ an old bin is an interval of $8w$ ranks and the same trial calculation applies with the smaller constant for $`w\le c_1\ell`$. Thus the earlier fixed-control path still gives order $`P/\ell`$ while translations of the **full** source can fail. The lower price of a trial uses only the original premises.

## Two ways to hide a change in one socket

Use the connected graph $G$, charges $x$ and choice of $`s=\Theta(P)`$ reserved sockets from [the common test](cover.md#a-common-distribution-and-its-neighbors). This time use fixed names. Each site independently chooses its critical setting with probability $1/2$, otherwise a random alternative. Interpret a pair $(i,j)$ at a site as an edge from left symbol $i$ to right symbol $j$. Neighbors of the site allow only the two used symbols inside $G$, only zero outside. Every other symbol has marginal zero. All these cycle cells are internal to the owner.

**Positive cover.** Use the outside sites. The critical setting is just the edge $(0,0)$. An alternative replaces it by the three edges

```math
                     (0,i),\quad (i,i),\quad(i,0)
```

for uniform $`i\ne0`$. These three give the same available marginals and total by setting all three coefficients equal. Consider also their union with $(0,0)$, still with the very same possible marginals and total. The equations on unused symbols force the three path coefficients to agree. Deleting the critical edge at a critical site leaves the socket empty and makes every success fail. For a sampled alternative the auxiliary change will instead **add** $(0,0)$, leaving the sign unchanged.

**Negative cover.** Use the inside sites. Keep $(0,0),(1,1)$ and use a path from left zero to right one with all intermediate symbols unused. Take the alternating path

```math
            L_0,R_2,L_2,R_3,L_3,\ldots,R_{q_*-1},L_{q_*-1},R_1 .
```

Choose a distinguished edge $`e_*`$ of that path. The critical setting omits just $`e_*`$. An alternative omits just one uniform **other** path edge. There are $`2q_*-4`$ alternatives. With any nonempty set of path edges missing, all coefficients on the remaining path are forced zero. Every component with an edge has an unused degree-one endpoint, so this follows by elimination. With the path intact, coefficients one along the path give exactly the two marginals and odd total of $(0,1)$. Thus on an odd charge assignment, adding the missing critical edge at a critical site repairs the failure by the [three-corner argument](cover.md#a-common-distribution-and-its-neighbors). For a sampled alternative the auxiliary change will **remove** $`e_*`$, leaving the sign unchanged.

For both laws the permitted projections agree for all random settings and all auxiliary changes, since only the two marginals and total leave the site in the local equations. Each critical neighbor changes rank by at most one. The same path relabelling proof applies to the remaining charge bits after eliminating these site variables. Therefore **one prefix length suffices** in each orientation, again at $R=a+1$ on the positive samples and $R=a$ on the negative samples. The critical neighbors are in the band too. All the actual sign requirements used below lie in $X,Y$ on the source installation.

## Independent changes despite repeated wires

Fix a single map sound on every opposite input. Remove sites touched by exceptional inputs, leaving at least $`\beta P`$ for a fixed $`\beta\gt0`$ by decreasing $c$. For each remaining site $i$ let

```math
              w_i=\sum_{o\ \mathrm{reading\ site}\ i}d_o .
```

Summing charges output $o$ at most $`d_o`$ times, so $`\sum_i w_i\le PT`$. At least $`\beta P/2`$ sites have $`w_i\le 2T/\beta`$. Greedily choose $`\lfloor\lambda P/T\rfloor`$ of these so that no output reads two chosen sites. Each selection deletes at most $`1+2T/\beta`$ candidates. Take a sufficiently small fixed $`\lambda\gt0`$. Fix the site settings off this selection. Fix also every charge bit touched via an exceptional coordinate, or via any input of an output reading a chosen site. At most $`cP+2\lambda P/\beta`$ charge bits are fixed, since each original permission uses at most one charge bit. There remain $`\Omega(P)`$ independent bits before prescribing parity. The selected random settings are still independent, and each output reading a selected site is now a function of just that site's permissions.

Call a selected site responsive if some output differs between its critical setting and its critical neighbor. This status and a witnessing output are fixed before the selected settings are drawn. At a nonresponsive site, choosing the critical setting precludes coverage for every remaining assignment of the sampled parity, by collision with its required opposite neighbor. If at least half the selection is nonresponsive, the probability of coverage is at most $`2^{-\Omega(P/T)}`$.

Otherwise at each responsive site there is a probability bounded below by an absolute $`\theta\gt0`$ of drawing an alternative where the auxiliary change flips the witnessing output.

* On the positive test the output is zero at the empty socket and one at the critical edge alone. A zero certificate at empty includes that edge. At most $`q_*-2`$ other coordinates occur in the certificate. The $`q_*-1`$ alternative triples are disjoint, so one triple avoids them. With that triple the output is zero and adding the critical edge makes it one by monotonicity.
* On the negative test the output is one on the intact path with its two base edges and zero with $`e_*`$ missing. A one certificate on the intact setting includes $`e_*`$. Some other path edge escapes that certificate. Omitting just this edge keeps the output one, while further removing $`e_*`$ makes it zero by monotonicity.

One can take $`\theta=1/(4q_*)`$ including the alternative probability. For $b$ responsive sites the number $Z'$ of these flips is a sum of independent indicators. The estimate $`\mathbb E[2^{-Z'}]\le(1-\theta/2)^b`$ gives

```math
                \Pr[Z'\lt\theta b/2]
                      \le \exp(-(1-\ln 2)\theta b/2).
```

Outside this exception, perform the indicated changes simultaneously, obtaining low and high representatives. On positive samples the low one is the original, on negative samples the high one is the original. All witnesses occupy distinct outputs, and all other outputs are monotone along the change. Thus the raw increase is at least $`\epsilon P/T`$ for fixed $`\epsilon\gt0`$. It holds for **all** remaining parity assignments, since the witnessing outputs use only the fixed inputs and selected site settings. The auxiliary words may depend on the map. The distribution being covered was fixed independently of every map.

## Reading the actual word

Now hold the site choices fixed. The two images give a label gap of at least $`\lfloor\epsilon P/(BT)\rfloor`$ in (18), since $R$ and (21) are increasing. Take $`\delta=\epsilon/(2B)`$. For sufficiently large $P/T$ the [single threshold test](cover.md#the-two-floors-allow-one-threshold) contains every covered point and no point of the opposite parity if $`h-l\lt\delta P/T`$.

The score before flooring is a sum over bounded sets of physical inputs, each input in a bounded number of summands by (21) and the fixed grouping. After composition with the map and fixing the indicated bits, a summand on a set $A$ has support size at most $`\sum_{o\in A} d_o`$ in the remaining charge variables. By Cauchy–Schwarz the sum of squared support sizes is at most

```math
                   \sum_A |A|\sum_{o\in A} d_o^2=O(PT).
```

Thus the interaction graph on $`\Omega(P)`$ bits has $O(PT)$ edges, leaving an independent set of size $`\Omega(P/T)`$. After fixing the other bits the single threshold is linear. By [the singleton calculation](Cover.lean) its mass on the prescribed parity is at most $`2^{1-\Omega(P/T)}`$. This estimate holds on every fixing. Averaging and including the two exceptional probabilities gives the exponential bound per map, after decreasing $`\gamma`$ to absorb constants. The union bound proves (20).

## Scale and remaining alternatives

At $u=7$ one decision of size $`O(P^6)`$ has $`k\le\lceil\ell\rceil-17`$ on every sufficiently large order. At $u=8$ a separate $`O(P^7)`$ decision has $`k\le\lceil\ell\rceil-18`$ on [the same subsequence as before](scale.md#all-sufficiently-large-orders-and-the-reviewed-subsequence). Both fit eight, and respectively every fixed degree above six or seven. Neither cost depends on $T$ or a desired saving.

For a bounded mean square the packing is bounded even for subexponential lists. With $`d_o\le P^\nu`$ for any fixed $`0\lt\nu\lt1/2`$, and the socket condition, polynomial lists pack only $`O(P^{2\nu})`$. More generally this route cannot prove $`\Omega(P f/\ell)`$ disjoint intervals for any $`T=o(P f/\ell)`$ at the stated list size. Take $`1\ll f\le\ell`$, including $`f=\sqrt\ell`$ or $`f=\ell`$. For polynomial lists one needs $`P/T\gg\ell`$ or the explicit constants of (20). A single direct move needs no such extra margin.

The [conditional leading weight test](scale.md#what-if-a-growing-saving-is-found) also uses this argument for bounded $T$, with a sufficiently small fixed bucket fraction. For growing $T$, buckets of length a small constant times $P/T$ would add $`O(\log_2(2T))`$ NOTs, so that conditional comparison would lose a growing allowance. No such loss occurs in (18)–(21).

These bounds leave open a local positive output able to certify connectivity or disconnection using many entries of one socket. In particular saturating a whole group's projected space can erase changes invisible to that projection. There is also no conclusion about a reduction that splits **both** signs without one common sound side, or a hardness argument choosing fresh restricted sources. The first missing implication for the unrestricted lower goal is the existence and price of suitable hard comparisons on those remaining inputs.

## A limitation of the certificate test

For the negative test one may relax the bound on a one certificate at each socket to $`2q_*-4`$, the number of alternatives. The argument only uses that some other path edge is missed after including $`e_*`$. For these particular local tests the thresholds cannot be raised further without a new idea. At the outside site the OR of all $`q_*`$ left-zero entries changes on the critical deletion but stays one on every alternative and its extension. At the inside site the AND of all $`2q_*-3`$ path entries changes on the critical addition but stays zero on every alternative and its further deletion. These are examples of individual outputs, with no asserted cover.

[Socket.lean](Socket.lean) proves that a certificate for the sensitive output includes the critical coordinate and must leave an alternative invisible under the disjointness and size conditions. [scope.py](scope.py) checks local projections including the unit bit, both certificate calculations, the examples at the next size, cyclic matchings with strict reversals across floors, and a finite selection test. The packing estimate and asymptotic realization are by hand.
