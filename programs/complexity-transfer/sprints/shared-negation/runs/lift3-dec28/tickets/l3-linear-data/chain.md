# One decision for a linear number of data permissions

**PRODUCT · circuit · candidate.** Here all data permissions of one connected expanding socket graph vary independently. An exact shared representation of the clipped decisions costs one binary minimum or maximum per gate, up to a separately charged weight calculation. This reduces the question at every width to a circuit with one integer output. The resulting fixed-width bound does not give one polynomial degree for a diverging width.

## A physical restriction with room to vary the offset

Use the [brief](../../../../SPRINT.md) and [ordered split family](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`, the pin for all Lift2 links below. Freeze all labels, links, split trees, matching, requests and the singleton charge at the first core vertex before choosing the circuit. For $`P=16v`$ let $`\ell=\log_2 P`$. Accept all of the upward closure $U$ of coherent binary rows and reject all of the downward closure $V$ of common two-entry edge tables satisfying the charge equations. Require zero error, with other values free. Count every physical binary AND, binary OR and unary NOT once, including any input complements. Inputs, constants, wires, fan-out and depth are free. All circuits are nonuniform.

Let $`w=d+1`$ count weights, with $`0\le d=O(\ell)`$. Fix any physical interval $`[a,a+d]\subseteq[v+\epsilon P,P-\epsilon P]`$ for fixed $`0\lt\epsilon\lt1/4`$. Take **two** sets of $`T=\Theta(P)`$ owners in the winning set of the [core placement](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. First make the core path constant small. Then take $`T/P`$ small enough to have at least two marks in the selected tree and $`15z\le\epsilon P/4`$ for the total number $z$ of used physical vertices. The winning count is at least a fixed positive multiple of $`v/T`$. Both induced owner sets have positive expansion and so do their connected socket graphs after retaining cycles and internal links.

* **Data.** Use the [full direct predicate](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` on the first graph $G$, with $`q=2^{32784}`$. All $`m=\sum_i q^{\deg_G i}=\Theta(P)`$ tuple permissions $x$ are free. Write $`f(x)`$ for feasibility of binary coefficients on permitted tuples, with matching endpoint marginals for each edge label and unit total at one socket. All totals are odd by connectivity. This is binary target span with one column per permission and at most four nonzero entries per column.
* **Paths.** In the second graph use the [sparse substitution](../l3-short-bands/band.md#finite-comparison) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`, [checked here](../l3-review-band/review.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. Put $w$ equal-length paths between two common endpoints with disjoint interiors. Their $`p=\Theta(P/\ell^2)`$ edges, rounded to a multiple of $w$, are independent permissions $y$. Choose a sufficiently small constant in $p$. Use binary incidence columns, target the sum of the endpoints, and a spare zero column. A path sums to the target. If none is intact a separating cut excludes the target. Thus the decision $`B(y)`$ is an OR of path ANDs. The embedding uses affine binary lists on a subdivision. An odd sum of allowed local tuples stays in each affine list, so unrestricted coefficients do not introduce extra solutions. Outside its used sockets keep each zero tuple enabled.
* **Padding.** Use all nonzero-tuple positions on the unused sockets of the second graph, the spare, and all extra ports at the $`v-z`$ physical exterior vertices with zero star enabled as independently adjustable padding $z'$ of length $N$. These positions are neutral. On failure even the unrestricted exterior cannot repair the inconsistent equations. On success the zero rows there suffice.

The two branches carry the same forced unit from the core. Success gives membership in $U$. For failure one may relax the neutral socket permissions **inside** their socket graph first. Failure persists by the affine-list argument. At the physical level the tuple gates still describe affine choices, and summing an inconsistent system gives slopes for one common pair of table entries per edge. The local right sides differ from the fixed charge by an even vector supplied by offsets on a spanning tree. This gives $V$. The long common path also retains the [residual conditions](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779`. We impose no pruning requirement on these words.

Consequently the test is the total bit $`f(x)\wedge B(y)`$ restricted to

```math
 A\le |x|+|y|+|z'|\le A+d,\qquad A=a-D, \qquad (1)
```

where $D$ is the fixed physical weight. Every named bit occupies one port and the substitution costs no gates. Every used physical vertex has at least one fixed port enabled. Thus $`v\le D`$ and $`D+m+p\le v+15z`$. Since $`N\ge15(v-z)`$, we have

```math
 A-p-m\ge 3\epsilon P/4,\qquad N-(A+d)\ge3\epsilon P/4 .
```

All data weights can meet (1) with the paths intact. These margins also allow transferring a spare bit to a missing edge. Fixing the other paths each with one missing edge makes that edge decisive at the same total weight. The construction keeps a full data graph, while list restrictions on the second graph, core wiring and exterior zero stars weaken the physical promise.

## What sharing across the offsets costs

Let $S$ be the minimum monotone size on (1). Let $`L=m+w`$ and

```math
 H(x)=|x|+w f(x),\qquad 0\le H(x)\le L.
```

For $`1\le t\le L`$, the test $`[H(x)\ge t]`$ clips $f$ to weights $`[t-w,t-1]`$, returning zero below and one above. This is the [Lift2 shift](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#the-shift-by-a-whole-interval). Let $J$ be minimum joint monotone size for **all** these Boolean outputs. Define $R$ to be minimum binary min/max DAG size computing the **one** value $H$ on the chain $`0,\ldots,L`$, given the data as endpoint inputs $`Lx_i`$ and any constant chain elements. The integer interpretation charges no arithmetic because every gate simply selects one predecessor. It will be used only via the following conversions.

Let $`Q(n)`$ denote a cost for all positive thresholds of $n$ bits. One may take $`n(n+1)`$ by the prefix recurrence or $`O(n\log_2^2(2+n))`$ by [Batcher sorting](https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter9.pdf#page=23), with each comparison paid as AND and OR. Then

```math
\begin{aligned}
 R&\le S+Q(m+L)+2, & S&\le R+Q(N+p)+p,\\[0pt]
 J&\le LR, & R&\le J+2L .
\end{aligned}
\qquad (2)
```

**From one band.** Fix the paths high and order the padding once. For each $t$ enable a prefix of $`A+w-p-t`$ padding bits, possible by the margins. A padding wire in position $i$ now equals $`[A+w-p-i\ge t]`$. It represents a constant clipped to the chain. The circuit is correct at weights $`t-w\le |x|\le t-1`$ for that $t$. Take its AND with $`[|x|\ge t-w]`$ and OR with $`[|x|\ge t]`$. This handles **every** off-band behavior. Obtain both guards at once by sorting the data wires and $L$ formal wires $`[j\ge t]`$, $`1\le j\le L`$. Their total is $`|x|+L+1-t`$, so take thresholds $`L+1-w`$ and $`L+1`$. Replace AND by minimum and OR by maximum, including in these guards. By induction every wire at threshold $t$ is the corresponding Boolean value. This establishes the first bound for $R$ with one copy of every old gate.

**From the chain.** In (1) put $`t=A+w-|y|-|z'|`$. On the promise $`1\le t\le L`$ and $`t-w\le|x|\le t-1`$. For each constant $j$ use $`[|y|+|z'|\ge A+w-j]`$. Feed raw data and replace min/max by AND/OR once. Finally AND with $`B(y)`$. Each distinct threshold is shared. No sign of the padding count is inverted.

**Outputs.** Evaluating at each threshold separately proves the first bound on $J$. Conversely take the maximum over $t$ of the minimum of $t$ and the endpoint-valued bit for cut $t$. That recovers $H$ and costs fewer than $`2L`$ additional operations. In particular at a literal $`P^8`$ cap, separately publishing all cuts could lose a full power. The first line of (2) loses only the additive costs shown. These are comparisons of implementations, with no lower bound presuming that $J$ outputs are actually exposed.

## Transfer to the physical problem

A physical monotone separator on this interval gives (1) for free. Conversely fix all paths high in (1) and select a legal padding weight to read any band of at most $w$ data weights. For the whole-host return of [the checked comparison](../l3-short-bands/band.md#one-copy-back-on-the-whole-host) use a supplying instance with $`m=\Theta(P_0\log_2^2 P_0)`$ for a **receiving** port count $`P_0=16v_0`$. Freeze one interior data band as just described. The receiving column at each port is its charge times the target basis vector plus the four addressed edge basis vectors. Common table coverage is exactly annihilation of the enabled columns by a functional taking one on the target. Thus target span is a total extension of the required answers.

Embed these sparse columns into the data graph once. Let $`K=2^{\lceil\log_2\lceil(P_0-v_0+1)/w\rceil\rceil}`$. Below weight $`v_0`$ suppress the answer. Else the quotient of weight minus $`v_0`$ by $w$ selects the amount of neutral padding **inside the data graph**. Complemented digits with $`w2^i`$ repetitions at position $i$ supply this shift. All path and outer padding pins can stay fixed. The reviewed price is at most

```math
 S + P_0(P_0+1)+4(K-1)+\log_2 K+1
```

including $`\log_2 K`$ NOTs. A common polynomial bound at diverging $w$ would give a growing saving at some fixed degree. For the literal receiving cap the displayed sum must be at most $`P_0^8`$. A fixed supplying exponent below eight suffices eventually. Equality to the enlarged supplier's eighth power alone does not provide the slack. There is no implication here from an arbitrary signed circuit back to a monotone band.
