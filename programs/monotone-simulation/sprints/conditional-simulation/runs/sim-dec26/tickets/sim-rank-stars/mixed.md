# The earlier noisy planting supports both kinds of score together

The [two-group proof](blocks.md) uses independent outsiders for simplicity. The same star argument works on the [earlier random graphs](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/plant.md#a-random-graph-with-room-for-cross-edges) at their original starting weight. This matters for combining the arguments. A successful pivot in the [bounded-arity packing](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/packing.md#many-gains-simultaneously) has **both endpoints outside the core**. The star advances use only cross edges.

## Claim and accounting

Fix a positive integer $a$ and let $`\xi=1/(16\cdot 3^{2a})`$. Take $`1\le b\le n^\xi/16`$ with $b$ a positive integer. Allow a polynomial pool of tests, each an arbitrary increasing Boolean function of

* one arbitrary increasing value on the full star of each vertex, as in [the row lemma](rows.md), and
* one additional score $H$, a nonnegative weighted sum of increasing Boolean features on at most $a$ edges apiece. There is no bound on occurrences.

The choices are specific to each test. The second component can thus include weighted triangles, which read edges outside any one star. The test can simply threshold the sum of both parts. For a more general increasing combination the lower bound still grants it for free.

Use the [scheduled implication](blocks.md) with at most $b$ selected tests. Optionally, require the no input to preserve **also** a witnessing increasing guard $G$ chosen on that yes. Set $`q_*=\lceil n/1024\rceil`$. Assume there is a fixed dictionary of at most $`(4/3)^{v/8192}`$ sets of $`q_*`$ edges. At every required yes a joint choice of tests and guard must work such that either

* fewer than $`q_*`$ edges are pivotal to the true guard at that input, or
* a dictionary member is contained in that input.

Here “pivotal” means deletion alone makes the guard false. A constant true guard implements the original no-guard version. The dictionary can represent raw conjunctions or DNF guards with the stated total term bound.

**Mixed obstruction.** There is a constant $`\kappa_a\gt0`$ such that for all large native lengths no such representation exists on any nonempty subsequence of $`1\le K\le\kappa_a n/b`$ pairs. Use (5) with the replacements

```math
W_0=\binom h2+\left\lfloor\frac{n-\binom h2}{3}\right\rfloor,\qquad
m=8192b,\qquad L=4m+cb.
\qquad (7)
```

Here $`c=\lceil 1/\gamma\rceil`$ for the gain constant below. Hence $`Kb=\Omega_a(n)`$ globally. This accepts the [supervisor's dictionary argument](https://github.com/amcnamara/research-complexity/blob/809a9abb7675213f6b35b8ff9a40c697da01af30/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-122218-alignment.md) with a new deletion margin. The earlier dictionary result used jointly light edges. This deduction combines the dictionary with unrestricted occurrences and full stars.

## One draw of the graph

Sample the core $C$ by independent fair membership and give all edges independent uniform marks of permanent zero, permanent one or optional. Inside $C$ override by one. Let $X$ be the initial graph, $P$ the optional edges outside the clique and $`P_{\mathrm{out}}`$ those with both endpoints outside $C$. Condition on $`|C|=h`$ and $`|X|=W_0`$. Together these cost at most $`(v+1)(n+1)`$ in probability by the two binomial modes.

Use [the parent packing lemma (2)](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/packing.md#the-graph-and-the-assertion) with parameter $`16b`$, arity $a$ and $`p_0=\lfloor n/(512b)\rfloor`$. Its simultaneous high-probability estimates include uniqueness of the core clique in $`X\cup P`$ and give the following for the polynomial list of scores $H$.

* For any $`x=X\cup U`$, $`U\subseteq P`$, order all edges by decreasing $`D_e=H(x)-H(x\setminus\{e\})`$ and let $`T_\ell`$ be the value at position $`\ell`$, starting at one. For $`\ell\ge p_0`$ with $`T_\ell\gt0`$ there is a record of anchor vertices $S$ and optional pivots $Q$ with $`|Q|\ge\delta\ell`$.
* For a core edge $e$ missing all anchors and any $`Y\subseteq P`$,

```math
H((x\setminus\{e\})\cup Y)\ge H(x)-D_e+\gamma T_\ell|Y\cap(Q\setminus U)|.
\qquad (8)
```

Here $`\delta,\gamma\gt0`$ depend only on $a$. The record family has logarithmic size $`o(n/b^2)`$. The total number of edges incident to anchors from at most $`b(1+\log_2 n)`$ records is $`o(n)`$, by the parent's bound of $`(2a)^2 n^{1/16+o(1)}`$ vertices per set. Crucially, $`Q\subseteq P_{\mathrm{out}}`$. Every pivot receiving a positive allocation at a node avoids that node's anchors by the discarding rule. Success requires all its unanchored vertices to be outsiders. Every pivot saved in $Q$ has positive successful allocation. This uses the construction of the records, beyond the inequality in (8).

Two other high-probability properties will be used.

1. No dictionary member is present in $`X\cup P`$. A fixed member has a matching of at least $`q_* /(2v)\ge(v-1)/4096`$ edges by greedy removal. Before conditioning, each matched edge is present independently with probability $`1/4+(3/4)(2/3)=3/4`$. Summing over the dictionary and paying for both count conditions gives vanishing failure. For DNF choose any $`q_*`$ edges of every sufficiently long term for the dictionary. Pivotal edges lie in every satisfied term, so a true guard with many pivots would have such a member present.
2. We have $`|P_{\mathrm{out}}|\ge n/32`$, and the row estimate (2) holds for cross additions starting at $X$ as follows.

Given just the core with $`|C|=h`$, $`|P_{\mathrm{out}}|`$ is binomial with mean $`\binom u2/3`$. Each core row has counts $`w_z,o_z`$ of permanent ones and optionals on cross edges, individually binomial with mean $`u/3`$. Except with exponentially small probability the outside bound holds and all these counts lie between $`u/4`$ and $`5u/12`$. Use binomial concentration and a union bound. At each row take an independent uniform ordering of the outsiders, marking the first $`w_z`$ permanent one, the next $`o_z`$ optional and the rest zero. Given the counts and core this gives precisely the requisite law. At level $r$ use the first $`w_z+rm`$, for

```math
0\le r\le J'=\lfloor u/(12m)\rfloor.
```

For the first conditioning in [the row proof](rows.md#two-separate-conditionings), fix only a particular center's membership and its two counts, in addition to the core size. These counts have the same distribution for every such core. Given its final row too, the outsider identities there are still uniform. The final outsider count lies between $`u/4`$ and $`u/2`$. For the second conditioning, fix the core, all cross counts and just the end sets for one transition. The last batches at its centers remain conditionally independent uniform subsets. Both estimates therefore apply with unchanged constants, even though the actual row sizes vary. The bound on total failure of the row estimates is smaller than every inverse polynomial for the stated $b$ and polynomial list. Conditioning on $`|X|=W_0`$ now costs at most $`n+1`$. Intersect with the other good events by a union bound. All choices of rows and records are now fixed.

## Advance with no initial shift

Keep the two groups of size $`4t`$ from [the block proof](blocks.md#alternating-two-groups), all initially at level zero. In the first block of $t$ steps advance two fresh vertices of $A$ per step, leaving $B$ alone. At block end $A$ is split between zero and one. For each $`0\le r\lt J'`$, the pattern is

| Block | Active group at start | Additional advances during this block |
|---|---|---|
| $`2r`$ | $A$ uniform at $r$ | For $`r\ge1`$, finish $B$ from $`r-1`$ to $r$ |
| $`2r+1`$ | $B$ uniform at $r$ | Finish $A$ from $r$ to $`r+1`$ |

As before, finish the other group by two lower rows per step. All $`2tJ'=\Theta(n/b)`$ steps are available. Make up the weight per step in (7) with exactly $`2m+cb`$ outside edges during the first block and $`cb`$ thereafter. They leave the rows of core vertices unchanged.

At a retained equality exclude all active edges with an endpoint loss for a chosen star value, all pivots of the chosen guard and the following edges for each chosen bounded-arity score. Exclude its first $`p_0-1`$ positions and every edge incident to the anchors of its positive records at $`p_0,2p_0,4p_0,\ldots`$ up to $n$. The number of available edges left is greater than

```math
2t^2-h^2/64-q_*-n/512-o(n)\ge n/512
```

eventually, since $`t/h\to1/8`$ and $`h^2/n\to1/2`$. The star loss bound uses (4). The dictionary property forces fewer than $`q_*`$ guard pivots. The same deletion must now be paid for in every selected score.

## Keeping enough outside edges

Keep all record sets $Q$ of size at least $`\delta p_0`$ together with $`P_{\mathrm{out}}`$ in a family $`\mathcal Q`$. Decrease $`\delta`$ to at most one if needed. Require $`|Q\cap U|\lt|Q|/2`$ for every member. At fixed $b$ this already holds for all sufficiently small $`\kappa_a`$ by $`|U|\le KL`$. For growing $b$ we adapt [the capacity and potential argument](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/chains.md#an-exact-hit).

For one selected score, process the remaining eligible edges in its loss order. At a positive loss in original position $z$ take the inspected index $`\ell\le z\lt2\ell`$. There are at least $`\delta z/4`$ fresh pivots in the corresponding $Q$. Assign $c$ distinct such pivots to this edge, using each pivot for at most $`H_*=\lceil8c/\delta\rceil`$ edges in this score. Fewer than $`cz`$ assignments have been made so far, so at most $`\delta z/8`$ pivots are full. The rest suffice since $`z\ge p_0\to\infty`$. By (8), $`c\gamma T_\ell\ge D_e`$ pays for the loss. Zero loss needs none.

Draw an eligible edge uniformly. Include the union of its assignments and fill the required outside count uniformly from remaining fresh outside edges. At omissions or overshoots choose any legal active pair and use only uniform outside fill. Each outcome preserves the block rules. At a hit, deletion and these additions preserve every selected value and guard. The same rank induction as in [the exact-hit proof](blocks.md#exact-hits-only) applies.

No cross advance touches any $Q$. Before uniform fill at least $`n/128`$ fresh outside edges remain, since the dummy set had more than half unused and $`cb=o(n)`$. Each outside edge has conditional inclusion probability at most

```math
512H_* b/n+128L/n=D b/n,\qquad D=512H_*+128(32768+c).
```

Use $`\lambda=\delta p_0/L`$ and $`\Phi(U)=\sum_{Q\in\mathcal Q}\exp(\lambda|Q\cap U|/|Q|)`$. Each exponent increases by at most one, with conditional mean increment at most $`\lambda Db/n`$. Since $`\exp(x)\le1+2x`$ for $`0\le x\le1`$, some outcome multiplies the potential by at most $`1+2\lambda Db/n`$. Choose $`\kappa_a`$ so $`K\le2tJ'`$ and $`K\le n/(16Db)`$. Through all original steps the potential stays at most $`|\mathcal Q|\exp(\lambda/8)\lt\exp(\lambda/2)`$ because $`\lambda=\Theta_a(n/b^2)`$. This maintains every half bound. The final rank contradiction proves the mixed claim.

The construction and estimates here are hand deductions using the pinned packing proof. In particular the extension requires the outside location of the saved pivots. A bound giving only many fresh edges anywhere would leave open whether the mandated cross orders survive.
