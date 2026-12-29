# Combining decisions from different references

**PRODUCT · circuit · candidate obstruction.** On [the full data test](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7`, one inexpensive comparison for each comparable reference does not suffice for a shared list of inexpensive decisions. Here is a quantitative obstruction to the latter approach on **either** sign, including arbitrary sharing between physical gates. It concerns the values of decision signals. No witness or chosen proof has to be output.

## The construction this tests

A signed reference $X$ at the bottom of a band gives cheap upward comparisons. For a negative reference in binary span, choose a uniform linear functional taking one on the target and annihilating all columns enabled at $X$. At any negative extension $Y$ within $d$ weight steps, the additional constraints cut the affine space by codimension at most $d$. A sample therefore still annihilates $Y$ with probability at least $`2^{-d}`$. The OR of enabled violations passes all positives. In the opposite direction use a positive reference at the top, a uniform supported solution, and the AND of its support. See [the joint cone calculation](../l3-observation-height/cones.md#down-and-up-at-all-references) at `015a464f8935aa45d34778848a2e6b083213a95c`. With both signs of the reference available, $`O(P2^d)`$ common seeds suffice by a union bound. The quoted joint price is $`O(P^3 2^d)`$ including computation from signed references. Even $`d=\lceil\ell\rceil`$ looks cheap.

An attempted monotone conversion uses exact opposite literals on the bottom layer, e.g. $`[|Y_{-i}|\ge a]`$ at weight $a$, and shares all the computed scores as the input moves up. If a trial rejects a top negative, then **every** bottom subword must give it a compatible comparison. For example a trial ORing raw violations masked by monotone flags at the lower input must still cover each flagged violation at the upper input. One fixed lower reference and a different successful seed for each extension do not supply this quantifier order. We test much more general comparisons below. In the descending version the dual step uses absence flags or the order-reversed circuit.

## What is excluded

Use the fixed ordered split host, singleton charge, full closures, cost and residual $Z$ of [the return](return.md) at `ee958e882af4c8bdeb1493d3672acc638de13ac8`. Consider any interior interval $`[a,a+d]`$ of $`w=d+1`$ weights, with $`1\le d\le C_1\ell`$ for fixed $C_1$. Use the physical embedded test (1) with paths high for this lower bound. It contains a restriction with disjoint lists of raw ports $L_i,R_i$ for $`1\le i\le n`$, $`n=\Theta(P/\ell^3)`$, and additional ports setting any desired permutation $\pi$. The lists are fixed before the circuit. Write $x$ and $y$ for their two bit vectors. The settings of all other ports may be used freely in defining the following comparisons.

First take the **negative** case. A family of $J$ names has to serve all required negatives on the top layer of the restriction. A name can be an actual output of a trial, e.g. a gate whose zero is used in a final conjunction. More generally allow *any* assignment of names to negatives. Its selection can use the entire input and every gate value.

* Each name has a fixed set $E$ of at most $`n^{2-\delta}`$ pairs of left and right indices, for fixed $`0\lt\delta\le1`$. This set precedes the switch settings. The names may have completely different sets.
* Fix the switches and all other ports outside the two lists at their tested upper settings. For each lower reference of weight $a$, consider just the top words above it at those settings. In the negative case require at most $r$ comparisons **per name and reference**. Each comparison passes every required positive in this cone. Every negative served by this name in this cone must fail at least one. No requirements on the other comparisons' answers there. Take $`1\le r\le d`$.
* Each comparison thresholds a real score with either sign of coefficient allowed. The score may sum arbitrary functions of arbitrary subsets of the two lists, provided a summand seeing both $L_i$ and $R_j$ has $`(i,j)\in E`$ for each such pair. Entirely unrestricted functions on either side alone are allowed. All summands and the threshold may depend on the reference and on **all** fixed ports including the switches. It suffices that such a representation exist on these top words. No cost for it is assumed.

In the **positive** case serve bottom positives, using top references and bottom words below them. Each comparison rejects all required negatives there. At least one passes each assigned positive. The two cases use separate restrictions in the same full data cube. The centered tests are always in the band. The references used below themselves have the sign of the words served.

For either case set $`h=\lfloor d/(r+1)\rfloor`$. For some constant $`c_2\gt0`$ and all sufficiently large $P$,

```math
 J\ \ge\ \frac{\binom{\lfloor c_2n^\delta\rfloor}{h}}{2(h+1)r}. \qquad (5)
```

The factor two even allows the extra filter below. Without a filter the proof only needs the graph placement and sparse substitution. A fixed collection of $J$ gates, with the comparison property for their respective zero sets or one sets, costs at least $`J-P-2`$ gates even with unrestricted common producers. Repeated use of the **same** signal is counted once when the property holds for the whole set assigned to it. If different uses have different comparison guarantees, use the following explicit more general price.

Suppose a name consists of up to $j$ physical signal names from a circuit of size $s$, with order, repetitions and a polarity for each, and no other choice before the reference. Then $`J\le(2(s+P+2)+1)^j`$ by padding. The comparison rule can vary arbitrarily with that tuple. This includes implicit combinations if only those names have to be fixed. At $`s\le P^b`$, fixed $`b\ge1`$, if $`h\to\infty`$ then

```math
 j\ \ge\ (\delta/b-o(1))h .
```

This follows from $`\log_2 n=\ell-O(\log_2\ell)`$ and $`\binom kh\ge(k/h)^h`$. Thus even for $`r=o(d)`$, a bounded number of gate names cannot suffice at any fixed degree, including eight, on **any** diverging-width subsequence. In particular $r=1$ requires $`2^{(\delta/2-o(1))d\ell}`$ names. A trial valid by one reference-dependent linear form is a special case with $`E=\varnothing`$. The same conclusion holds for arbitrary threshold scores on the raw bits, with freely chosen weights on each cone.

## A programmable restriction of the independent data

Here and below the graph of data sockets is fixed. The following small binary matrix is installed **once** inside its free permission cube by the [sparse comparison](../l3-short-bands/band.md#finite-comparison) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`. Each matrix bit occupies one permission, hence one raw physical port.

Take $n$ a power of two and use $`O(n\log_2 n)`$ switches and wires to join $n$ left terminals to $n$ right terminals in any prescribed permutation. For completeness use the recursive [Beneš construction](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/a077d107440d56fc20038bb47be93cf3_MIT6_042JF10_rec10.pdf#page=2). Pair inputs and pair outputs, make one edge per requested connection between the corresponding pairs, and color each even cycle of this bipartite degree-two multigraph alternately. Route the two colors through two copies of the network of half the size. Each input and output pair sends one wire to each color. A switch enables either two straight links or two crossed links on four distinct ends. At size one use a single link. Consequently all active connections are disjoint paths, and all settings used have identical weight.

Use a coordinate per wire end with binary incidence columns for active links, pinning permanent joins on. Modulo these columns each routed path has just one independent unit. In fact on a connected path the link sums span exactly the even vectors. Write $u_i$ and $v_j$ for the terminal units before taking the quotient. The two tests use these columns and targets.

| Served sign | Left column | Right column | Target | Success |
|---|---|---|---|---|
| Negative | $u_i$ | $`v_j+e_*`$ | $`e_*`$ | $`\bigvee_i (x_i\land y_{\pi(i)})`$ |
| Positive | $u_i$ | $v_j$ | $`\sum_i u_i`$ | $`\bigwedge_i(x_i\lor y_{\pi(i)})`$ |

For the first line an occupied pair adds to the target. Without one, a target sum would need some right column selected and no left column to cancel its path coordinate. The second line follows by independence of the path coordinates. The auxiliary test below can be omitted entirely for the plain bound. Its size when used is logarithmic. The total number of columns plus incidences fits the sparse substitution by taking the constant in $n$ small enough.

Choose one enabled end from each matched pair according to a mask $`A\subseteq[n]`$, using the left end exactly on $A$. These $`2^n`$ words all have the served sign. Set the exterior weight to meet $a+d$ in the first line and $a$ in the second, using the margins of (1). The same pins work for every switch setting used and leave at least $d$ padding ones and $d$ padding zeros. For two distinct masks of equal cardinality, exchange their entire right sides. Both crosses have the same physical weight as the originals, and each contains **both** a double and an empty pair. Both have the opposite sign. All these inputs and the comparable references used below are in the physical residual by (1). This argument needs independent data and only one path setting. It does not constrain errors off the interval.

## An optional broad filter

Allow a separate monotone circuit of size at most $`P^b`$, $b$ fixed, to remove some of the endpoint words from the naming requirement. For negative service it may remove its zeros, provided it passes positives at a specified lower rank $`a+d-g`$. For positive service it may remove its ones, provided it rejects negatives at $`a+g`$. Here $`d\lt g=O_{b,C_1}(\ell)`$ is supplied below. This additional one-sided guarantee applies **only** to this extra filter. A full one-sided test qualifies. It suffices to impose the guarantee on the auxiliary inputs in this argument. The rest of the DAG has no extra obligations. One may pool many filters into one by AND respectively OR, charging the pool size.

We use the three [Lift2 lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc` for this enhancement. Take an abstract auxiliary socket instance on $`t=\lceil C_2\ell\rceil`$ owners from the packing, with $`m_0=\Theta(t)`$ columns. Use the [hard class argument](../l3-short-bands/obstruction.md#two-controls-used-to-choose-the-data) at `fefb8c24e73b83066f3f20d0670864713de975d1` with the following scale change. The row set $R$ has weight $u$, and separating it from all table columns costs more than $`2^{2\gamma t}`$ for fixed $`\gamma\gt0`$. The clipped control through $`u+d`$ costs at most

```math
 O\left(m_0^3\sum_{i\le d}\binom{m_0}i\right)
 \le O\left(m_0^3(e m_0/d)^d\right)\lt 2^{\gamma t}
```

eventually by taking $C_2$ sufficiently large compared with $C_1$ and all fixed graph constants. Indeed $`d/t\le C_1/C_2`$ and $`z\log_2(1/z)\to0`$ as $`z\to0`$. It rejects the lighter columns too. Conjunction over weight classes now gives a single class $Q$ at $`u+g`$, $`g\gt d`$, still costing more than $`2^{\gamma t}\gt (m_0+1)(P^b+1)`$, increasing $C_2$ beforehand.

For negative service join this auxiliary predicate to the first line by OR. Identify the two target units, keeping all other rows disjoint. In a sum reaching the target one summand must reach its target. For positive service join it to the second line by AND using direct sum, concatenating targets. The targets and matrices remain sparse. Set the endpoint exterior using $Q$ for negative service and $R$ for positive service. For a fixed permutation there exists **one** auxiliary word of that class on which at least half the masks survive the filter.

Indeed in the first case otherwise every column in $Q$ is rejected by the filter for at least half the masks. Fix a mask killing at least half the remaining columns by averaging, and repeat at most $`m_0+1`$ times. Every such cofactor accepts all of $R$ by the lower-rank condition with the same pins. Their AND is too cheap. For the second case use the upper-rank condition on $Q$ and cover $R$ by accepted rows instead, taking OR. This also shows why a cheap circuit that handles one entire sign on a wider set of ranks cannot simply be assumed to dispose of these comparisons. The hypothesis on the extra rank is essential to this proof.

## One permutation and a different set for each name

Assume $`J\le 2^{O(\ell^2)}`$ with a sufficiently large constant depending on $C_1$, since larger families satisfy (5) immediately. Choose a uniform permutation. For a given name and $`l=n/2`$, the chance of at least $l$ matched pairs in $E$ is at most

```math
 \frac{\binom{|E|}l}{n(n-1)\cdots(n-l+1)}
 \le (4e n^{-\delta})^{n/2}.
```

Conflicting sets of $l$ pairs have probability zero. Take a permutation avoiding all these events by a union bound. Fix the surviving auxiliary word if using the filter.

For each name discard the matched indices with $`(i,\pi(i))\in E`$. On the remaining indices join $i,j$ if $`(i,\pi(j))`$ or $`(j,\pi(i))`$ belongs to $E$. There are at least $n/2$ vertices and at most $`n^{2-\delta}`$ edges. In a random ordering keep vertices earlier than all their neighbors. The expected size is the sum of the reciprocals of one plus their degrees, at least the squared vertex count divided by the vertex count plus twice the edge count by Cauchy–Schwarz. Fix an independent set $I$ of size $`k=\lfloor c_2 n^\delta\rfloor`$, say $`c_2=1/16`$. Thus $`E\cap(I\times\pi(I))=\varnothing`$. Different names can have disjoint such sets. When $`E=\varnothing`$ throughout, just take $`k=n`$.

## Count at each common reference

Fix a name with served masks $F$. At any center $`C\subseteq[n]`$, consider flips $`S\subseteq I`$ of size $h$ such that $`A=C\mathbin{\triangle}S\in F`$. Group them by $`|C\cap S|`$, giving at most $`h+1`$ classes. The masks in one class have equal cardinality.

Suppose $`r+1`$ flips occur in one class. Their union $W$ has size at most $`(r+1)h\le d`$. For negative service remove both ends on $W$ (one enabled per pair), retaining the common bits elsewhere, and clear $`d-|W|`$ padding ones. This gives one bottom reference below all these words **and all their crosses**. For positive service enable both ends on $W$ and add $`d-|W|`$ padding ones for a top reference. The references retain the served sign.

Each of the $`r+1`$ masks has a successful comparison for its name at this same reference. On the tested words all variation is inside $I$ and $`\pi(I)`$. No summand of a comparison can see both varying sides, so its score splits into an arbitrary left value plus an arbitrary right value. Two different masks cannot use the same comparison. Their diagonal scores add up to exactly the sum on the two crosses, which both require the opposite inequality. This is the elementary [two-sum threshold obstruction](https://arxiv.org/pdf/1603.00329#page=7) applied **after** the choice of reference. Equivalently, orient strict comparison toward the served label, absorb the threshold, and rank the finitely many values as integers. Own pairs require $`p_s\lt q_s`$ and the two crosses require $`p_s\ge q_t`$ and $`p_t\ge q_s`$. The contradiction proves that each class has at most $r$ flips.

Sum over all centers. Every mask of $F$ has exactly $`\binom kh`$ inverse flips by the same symmetric difference. Therefore

```math
 |F|\binom kh\le 2^n(h+1)r.
```

The surviving masks number at least $`2^{n-1}`$. Summing over the names proves (5). When $h=0$ the estimate is vacuous. [Tags.lean](Tags.lean) checks the local contradiction and this double count assuming the stated comparisons on the small families. It does not assume common comparisons between centers.

## Escape and scope of the lower test

On these programmed matching settings a single positive circuit can propagate each left input forward through both options at each switch, masking by enabled links and taking OR at the receiving ends. For negative service OR the final pair ANDs with the right signals. For positive service AND the pair ORs. The circuit costs $`O(n\log_2 n)`$ actual gates simultaneously for every permutation and every terminal setting. The routing selects different joint interactions after the controls change. A sum of preassigned sparse cross terms need not do this. For one known matching the terminal calculation alone uses $`2n-1`$ gates, though a single threshold on the raw ports already fails.

With the optional auxiliary, all free path and neutral padding assignments and all programmed permutations, use the known fixed weight of the active switch controls. Sort the remaining nonauxiliary free bits for their count. Use the [whole small-data calculation](../l3-short-bands/whole.md#combine-the-small-intervals-by-positive-gates) at `5c2c1ef862ee7c0b47fe59baf73d16b01e5bced5` for $`m_0=\Theta(\ell)`$, then combine the auxiliary and matching answers by the stated OR or AND, and AND with the path decision. This costs

```math
 O\left(P^2+(m_0+d+1)m_0^3\sum_{i\le d}\binom{m_0}i\right).
```

It is $`P^{2+o(1)}`$ for $`d=o(\ell)`$, including the halfway test, and polynomial with a fixed possibly large degree for $`d=O(\ell)`$. One cannot charge the number of implicit cases as additional physical gates. The calculation uses the fixed sparse lists outside the terminals and switches, and only programmed settings on the switches. There is no claim of correct answers at arbitrary other data permissions by this escape.

For a selector using consecutive rank bins and the comparison property on a whole interior bin of each large width, the necessity of bounded width at fixed degree excludes **every diverging saving** by that design. More precisely, covering a linear interval by consecutive bins each with this property on its interior subintervals forces linearly many bins, hence $`\ell-O(1)`$ binary digits if each needs a distinct word. A bin wider than the logarithmic test can be restricted to the test when the property is inherited. For the halfway width $`\Theta(\sqrt\ell)`$ and logarithmic width with bounded $r$ and fixed $\delta$, (5) already exceeds every fixed polynomial. The comparison property need not follow from arbitrary rank selection, much less from an arbitrary choice of NOT gates. Neither an unconditional new lower bound on the original separator nor a growing full-host upper saving follows.
