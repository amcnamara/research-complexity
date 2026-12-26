# Counting supported prefixes on a heavier negative layer

The [two-weight bound](variation.md) can miss ports that present no address on most inputs. Here a port may be completely silent and need never give an address on any intermediate word used in a walk. The additional hypothesis concerns only the **number of supported choices on average or with high probability** on a specified layer of seed negatives. That layer is heavier than the required upper endpoint. The proof gives a necessary condition for avoiding the bound when no promise at all is imposed there.

## What is counted

Keep the [seed and explanation rules](cap.md#what-counts-as-a-step), $`1\le d\le K L`$ and an actual gate budget $`P_*\ge n`$. The compiled output need only accept weight $p$ yes words and reject weight $p+d$ no words. There are at most $`P_*`$ ports. A description at a port is a binary string of fixed length at most $`P_*`$, determining the cumulative deletion set and, if necessary, the name of a signed implementation. Pad shorter strings if needed. Alternatively allow $`P_*`$ implementations per set independently of the description. Each signed implementation has size at most $`P_*`$. A description can denote the same set as many other descriptions. All gate, wiring logic and choice costs in an upper bound are simultaneous.

For each port and prefix $v$, including the empty and full ones, let $`G_v`$ be a positive test of size at most $`P_*`$, with the port understood. At every low yes $X$, each description used at that port requires $`G_v(X)=1`$ at every prefix. Require this also of the terminal sets used by [the explanations](cap.md#what-counts-as-a-step). Distinct branches can rely on different descriptions at the same port. The tests can overestimate actual uses. We impose no compatibility between them elsewhere. For this lower bound we may grant separate small tests as a property of the interface. A proposed upper circuit must still buy any tests it actually uses.

For instance, given positive pairs $`u_{i,0},u_{i,1}`$ and a positive enable $e$, take

```math
G_v=e\land\bigwedge_{i\le |v|}u_{i,v_i}
\land\bigwedge_{|v|\lt i\le r}(u_{i,0}\lor u_{i,1}).
\qquad (1)
```

A single prefix test adds at most $2r$ binary gates to the wire supplier. Enlarge the price by a constant factor if needed. A hole anywhere silences the port. An enabled port with no hole and $g$ conflicts supports $2^g$ words. This counts all independent resolutions, even if some would later be cancelled. For a smaller count of legal prefixes one needs the corresponding small **positive** tests. We can also use prefix tests for the cumulative sets themselves when available, in which case multiple raw addresses need not count multiple times.

Let $`A(x)`$ be the maximum, over prefix lengths, of the number of firing port and prefix pairs at that length. For (1), the total number of supported full words over enabled ports bounds $A(x)$. A multi-output gate used by many paths with the very same code contributes once at that length. A scalar gate is not charged for the number of mathematical descriptions that could lead to its output.

## Statement

Fix $`0\lt\gamma\lt1/4`$. Use the uniform word $Z$ at weight

```math
v_* = p+\lceil m/\lambda^\gamma\rceil .
```

For constants $`C_\gamma,c_\gamma\gt0`$ the following holds for $`\log P_*\le H\le L\tau`$. Assume every weight $p$ yes has an explanation as above. Then

```math
\Pr[h(Z)=0,\ A(Z)\gt2^H]\le 2^{-C_\gamma H}
\quad\Longrightarrow\quad
\tau H\,2^{C_\gamma H/d}\ge c_\gamma c .
\qquad (2)
```

In particular a common polynomial price and any polynomial deterministic cap on negative inputs at this one weight force $`d=O(L/\tau)`$. The same holds for a polynomial bound on the **mean** over that negative layer, using the mean variant below. At $`d\ge\alpha L`$ for fixed $`\alpha\gt0`$, polynomial price would require

```math
\Pr[h(Z)=0,\ A(Z)\gt 2^{\epsilon L\tau}]\gt 2^{-C_\gamma\epsilon L\tau}
\qquad (3)
```

for a sufficiently small fixed $`\epsilon\gt0`$. With paired wires (1) and polynomially many ports, this forces $`\Omega(L\tau)`$ simultaneous conflicts at some enabled port with no holes on that event. This conclusion concerns the support signals. It does not count these conflicts as gates or allege any error in the separator.

## A positive test that is rare stays rare

Choose a small $`0\lt\theta\lt1/8`$ with

```math
(1-2\theta)(1/2-\gamma)/\gamma\gt1+8\theta .
```

Take $`j=\lceil4/\theta\rceil`$, $`D=\lceil4H/\theta\rceil`$, $`q=1/(8\lambda^\gamma)`$. In [the pinned lemma](cap.md#the-claim) take $`\omega=(j+2)\tau`$. Fix any pins $F$ of size $p-t$ for now. Let $`Z_F`$ be uniform at weight $`v_*`$ containing $F$. Use $`M=F\cup Y\cup R_*`$ from [the single larger word](cap.md#keeping-every-invocation-inside-one-larger-word).

For every fixed positive test $G$ of size at most $`2^H`$,

```math
\Pr[G(Z_F)=1]\lt 2^{-D}
\quad\Longrightarrow\quad
\Pr[G(M)=1]\le 2^{-(1+4\theta)D}.
\qquad (4)
```

The gain over the threshold $`2^{-D}`$ pays for testing many prefixes.

**Independent extra pins.** Let $B,N$ be independent sets with independent bits of bias $q$ on the full domain. The word $`F\cup B\cup N`$ can be uniformly extended to a $`Z_F`$ except with probability $`\exp(-\Omega(qm))`$. Indeed its expected number of ones outside $F$ is at most $2qm$, with room for at least $8qm$. Conditional on fitting, permutation symmetry off $F$ gives exactly the stated distribution after extension. By positivity, the mean acceptance of $`G(F\cup B\cup N)`$ is at most $`2^{1-D}`$. Call $B$ bad if the conditional acceptance over $N$ exceeds $`2^{-(1-\theta)D}`$. The bad probability is at most $`2^{1-\theta D}`$.

**One good choice.** Fix a good $B$. Apply the [biased closure and trimming argument](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/endpoints.md#separation-at-a-wide-gap) to $`x\mapsto G(F\cup B\cup x)`$. Use the largest even cutoff

```math
u\le 2(1-2\theta)D/\log(1/q)
```

and closure error parameter $`m^{-2u}`$. Here $`u=\Theta_\gamma(H/\tau)=o(c)`$. By [Cavalar, Kumar and Rossman v2, Theorem 1.3](https://arxiv.org/pdf/2012.03883v2#page=4), each closed gate has at most $`(C u\lambda/q)^\ell`$ minterms of size $`1\le\ell\le u`$ before trimming. The final approximant accepts $N$ with probability at most

```math
2^{-(1-\theta)D}+2^H m^{-u}\lt q^{u/2}.
```

The last step uses $`u\lambda\gg D`$ and the choice of cutoff. Thus no minterm survives. On a random image $Y$, each discarded term of size $`\ell`$ is satisfied with probability at most $`(k/m)^\ell`$. Consequently

```math
\Pr_Y[G(F\cup B\cup Y)=1]
\le 2^H\sum_{\ell=u/2}^u (C u\lambda k/(qm))^\ell
\le 2^{-(1+6\theta)D}.
\qquad (5)
```

Indeed $`u=O_\gamma(L)`$, so the base is $`O_\gamma(\lambda^{\gamma-1/2})`$. The leading exponent in the sum is at most $`-((1-2\theta)(1/2-\gamma)/\gamma-o(1))D`$, with $`H\le\theta D/4`$. This explains the restriction on $`\gamma`$.

**Intersection.** Couple $`R_*`$ to $j$ independent copies of $B$. Their intersection outside $F$ has expected size $`(m-|F|)q^j\gg 2t`$. Except with probability $`\exp(-\Omega(mq^j))`$ choose a uniform $2t$-set there, and on shortage choose one uniformly outside $F$. This gives the exact law of $`R_*`$ independent of $Y$. On success one good copy suffices by monotonicity. Choose the first such copy before sampling $Y$. All are bad with probability at most $`2^{j(1-\theta D)}`$. These two errors together with (5) prove (4). The use of several copies amplifies the bad-pin estimate without resampling the image.

## From the prefix counts to fixed lists

First take the tail hypothesis in (2), with $`C_\gamma`$ sufficiently large that $`C_\gamma H\ge3D`$. A uniform $Z$ is a seed yes with probability at most $`m^c(v_*/m)^{k/2}=2^{-\Omega(k)}`$. Choosing uniform $F$ and then $`Z_F`$ gives uniform $Z$. Thus for all but an $o(1)$ fraction of $F$ the exceptional event

```math
h(Z_F)=1\quad\text{or}\quad A(Z_F)\gt2^H
```

has probability at most $`2^{-D-1}`$. Here $`D=O_\gamma(L\tau)=o(k)`$. Fix such pins also satisfying [the pinned estimates](cap.md#a-fixed-choice-of-pins). For the mean variant instead assume $`\mathbb E[{\bf1}[h(Z)=0]A(Z)]\le2^H`$. Fix good pins with conditional mean at most $`4\cdot2^H`$ by Markov and conditional probability of a yes at most $`2^{-D-1}`$. In that case only a yes is exceptional.

Call a prefix frequent if its positive test has probability at least $`2^{-D}`$ on $`Z_F`$. At **each length**, the number of frequent prefixes summed over ports is at most $`2^{D+H+3}`$. Each contributes at least $`2^{-D-1}`$ to the expected count outside the exception. The latter is at most $`4\cdot2^H`$ in either version. One can also assume the mean bound just for each length separately on the original distribution, at a cost of one further factor $`P_*+1`$ for summing before fixing $F$.

Walk each binary prefix tree starting at the empty string, exploring children only at frequent nodes. Store the frequent full descriptions reached. Test all infrequent roots and all infrequent children of frequent nodes, even below a previously stopped path. This covers every first infrequent node. The entire collection of such boundary tests and stored descriptions has size at most

```math
P_*+3(P_*+1)2^{D+H+3}\le 2^{D+2H+O(1)} .
```

We charge this collection only in a counting argument. No upper circuit is being given all these tests. By (4) and $`D\ge4H/\theta`$ the chance **any** boundary test fires on $M$ is $o(1)$. Even the separate-length variant has this property. Since each test is positive, with high probability all words contained in $M$ can use **only stored descriptions**. Every omitted path meets a first infrequent prefix. No assumption of independence among calls, of a common path or of truth of subcalls on $M$ was used.

The stored descriptions yield fixed lists with log bound $`H'\le D+3H+O(1)`$ for sets, implementation choices and sizes. They depend on $F$ and the circuit, and precede sampling $M$. If the [pinned inequality](cap.md#the-claim) failed for those lists, the [larger-word conclusion](cap.md#keeping-every-invocation-inside-one-larger-word) would give with probability $`1-o(1)`$ some low yes inside the **same** $M$ lacking an explanation. The intersection has positive probability, which is impossible. Hence

```math
(j+2)\tau H' 2^{H'/d}\gt\epsilon_0 c
```

for fixed $`\epsilon_0\gt0`$. Enlarging $`C_\gamma`$ once gives (2) in either version. For $`H=O(L)`$, taking logs yields $`C_\gamma H/d\ge\tau/2-\log\tau-O(1)`$. For $`d\ge\alpha L`$ and $`H=\epsilon L\tau`$ with $`C_\gamma\epsilon/\alpha\lt1/4`$, the left side of the conclusion in (2) is $`O(L\tau^2\lambda^{1/4})=o(c)`$. This gives (3) and also a $`2^{\Omega(L\tau)}`$ lower bound for the mean on no words at polynomial gate price.

## Scope of the extra test

A circuit can always make its address rails all fire above $p+d$ by ORing in a weight threshold, without changing any required endpoint values. Excess ambiguity at $`v_*`$ alone therefore proves no problem with the original separator. The meaningful implication is that a cheap system with these explanations cannot **also** have a realization with tame support there. This holds even if the support is described by alternative small positive prefix tests containing all actually used descriptions. The argument needs none of the low completeness or upper yes variation hypotheses in [the first method bound](variation.md).

The two probability comparisons have different roles. Equation (4) moves a rare positive event from a negative test layer, up to the negligible yes mass already charged, to a word containing the planted image and a reservoir. Equation (3) of [the pinned proof](cap.md#the-request-estimate-with-sparse-noise) rules out short requests at residuals **inside** that word. Conditioning the latter estimate on observing the whole reservoir would expose information about the unknown image. Pruning first against a distribution keeps the lists fixed before the reservoir is drawn.

## Verification

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed
python3 -B "$p/pruning.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Pruning.lean")
```

[Pruning.lean](Pruning.lean) proves the incidence identity, frequent-prefix count and survival of every used path below the larger word when the boundary tests fail. The first two Lean 4.19.0 reports use `propext` and `Quot.sound`. The last also uses `Classical.choice`.

[The exact replay](pruning.py) checks 180 intersection laws including 1,071 thinned sets and 75 uniform extension laws. For 300 fixed-seed systems of positive pairs with partial enables, it counts 1,750 boundary prefixes and 49 stored descriptions. It verifies coverage in 72,544 nested pairs passing the larger-word test, including 265 with several codes at one port. Another 7,696 larger words hit a boundary and are excluded. The finite replay tests the coupling and the deterministic pruning step. The error exponent, application to the seed and asymptotic claims are hand proofs.
