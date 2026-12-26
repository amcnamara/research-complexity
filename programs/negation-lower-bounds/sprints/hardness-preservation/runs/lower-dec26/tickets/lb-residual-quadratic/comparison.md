# One comparison for nonnegative polynomial thresholds

Keep the [fixed polynomial image seed](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/result.md#the-physical-model) $h$. Fix $`t,r\ge1`$ integers and $`\sigma,A\gt0`$, independently of length. An observer $j$ computes an arbitrary increasing Boolean function $`F_j`$ of at most $`m-\sigma k`$ slots, each a constant or

```math
[P(X)\ge b],\qquad
P(X)=\sum_{1\le |e|\le r} w_e[e\subseteq X],
\qquad w_e\in\mathbb R_{\ge0},\quad b\in\mathbb R .
\qquad (19)
```

Different slots may use unrelated supports, weights and thresholds. Only a separate positive control $`g\le h`$ on the full cube has a gate bound here, at most $`n^A`$ binary AND and OR gates, allowing arbitrary depth and sharing. Wires, fan-out and constants are free.

**Claim.** At all sufficiently large lengths, there is one pair with

```math
h(P_*)=1,\qquad h(N_*)=g(P_*)=g(N_*)=0,\qquad
F_j(P_*)\le F_j(N_*)\quad(1\le j\le t). \qquad (20)
```

The symbols $`P_*,N_*`$ denote words. For $`r=2`$ the summands of (19) include **both** singleton and pair terms in each threshold. The same proof covers arbitrary nonnegative coefficients up to each fixed degree, since powers of Boolean variables collapse to the first power.

## One charge per root position

Take a small constant product density $`\rho`$ as in [the background construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) and small enough for (24) below. Use [the split](split.md) and [the per-slot rules](deletion.md), removing constants. For observer $j$ let $`q_j(T)`$ count the positions outside the first vertices protected at cutoff $T$ by (16). Since a slot protects at most one point,

```math
q_j(T)\ge \sigma k,\qquad
\#\{\text{unprotected slots of }j\}\le q_j(T)-\sigma k.
\qquad (21)
```

Indeed at least $`m-q_j(T)`$ slots are needed to protect those distinct positions. This accounts for duplicates as well.

Suppose there are infinitely many counterexamples to (20). Take the lower cutoff $`T_0`$ of (16) fixed and pass to subsequences successively over the fixed set of observers.

1. If some fixed $`T_j\ge T_0`$ gives $`q_j(T_j)\ge\delta_j m`$ along a subsequence for some $`\delta_j\gt0`$, retain it. Treat all slots of this observer locally.
2. Otherwise $`q_j(T)=o(m)`$ for every fixed integer $`T\ge T_0`$. Set $`T_j=T_0`$, reserve all slots protected there and treat the others locally.

All earlier decisions persist under further subsequences. Use the $`q_j=q_j(T_j)`$ positions as candidates. The number of local slots is at most $`C_j q_j`$ for a fixed $`C_j\ge1`$ by (21) and the case distinction.

In each local slot charge a candidate of rank $l$ in the root order an amount $`1/l^2`$. There are no charges below the root. The sum is at most $`2C_jq_j`$ so at least $`q_j/2`$ positions have charge at most $`4C_j`$. Call them eligible. For each such $x$ let $`J_x`$ be the conjunction of its local tests for this observer. The rank bound after (18) and positive association give

```math
\Pr[J_x(R')=1]\ge v:=\min_j\exp(-4C_j C_{T_j})\gt0. \qquad (22)
```

Since the root has at most $`rD`$ vertices, each charged occurrence costs at least $`1/(rD)^2`$. Every test reads $`O_{r,T_j}(D)`$ bits away from $x$. Thus the conjunction reads only $`O(D^3)`$ such bits, allowing constants that depend on the chosen subsequence.

Independently of the row experiment below, draw disjoint lists $`H_j`$ of eligible points, of common length $`h_0=\lfloor\sigma k/(4t)\rfloor`$. Choose each point uniformly among the remaining eligible positions in observer order. At least $`q_j/4`$ choices remain per draw. Hence $`\Pr[x\in H_j]\le4h_0/q_j`$. For any fixed lists, the fraction of passing tests in each has expectation at least $v$, and so is at least $`v/2`$ with probability at least $`v/2`$. Positive association gives a simultaneous probability of at least $`(v/2)^t`$. The tests for an eligible point can be different for different observers before the lists are drawn.

## Private rows and control

Use $`a=(t-1)2^t+1`$ and a sufficiently large fixed number $L$ of images $`Y_i`$ of independent uniform polynomials of degree below $c$, with union $U$. Take the product background $R$ independently. With probability $`1-o(1)`$ the [overlap bound](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [common minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) and [extension over the background](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) give these objects.

* A set $`R\subseteq X\subseteq R\cup U`$ contains winning supports $`W_i`$ of size at most $k$.
* Each $`K_i\subseteq (Y_i\cap W_i)\setminus R`$ has size at least $`k/3`$ and misses every other witness. On varying just these private sets inside $X$, acceptance is equivalent to at least one of them being full.

Choose all objects from the background and images alone, using empty sets on failure for the estimates. Relabel everything by one independent uniform invertible affine map, denoting images by primes. The seed is preserved by postcomposition. Apply [the embedding (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) with the uniform lower bound for passing fractions, $`h_0=\Theta(k)`$ and the polylogarithmic test supports excluding the tested point. That argument works for every sufficiently large subset of a successful row, so it applies to these choices fixed before the map. With probability at least a constant $`\kappa\gt0`$ there are $a$ retained rows with

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1
\quad (1\le j\le t).
\qquad (23)
```

The lower bound holds for every fixed choice of lists and survives averaging over them.

The relabelled background and image union retain their independent joint law. Conditional on $`R'`$ use [the positive transfer (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) for $`z\mapsto g(R'\cup z)`$ with second mask density $`\rho`$. The size hypothesis holds eventually for fixed $`L,\rho`$ since $`\log n=o(c)`$. The union of two independent masks has density at most $`2\rho`$, so $`g\le h`$ gives

```math
\Pr[g(R'\cup U')=1]\le m^c(2\rho)^{\lceil k/2\rceil}+O(m^{-2})=o(1).
\qquad (24)
```

This is the [earlier control bound](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons). Take $`\rho`$ small enough using $`c\log m=O(k)`$, before choosing $L$.

## Two exclusions before conditioning on successful hits

Work unconditionally on (23). The simultaneous estimates (11) already discard probability $`o(1)`$. In a local slot at most one test away from the first root vertex uses (14), since the requisite scale was chosen deterministically. Thus all the lower-tail exceptions from that use sum to $`O(m\cdot r m^{-32})`$ up to fixed factors.

For (17), a local slot of observer $j$ has $`|Z|\le K`$ by (11). If a listed point $`x\in W'_i\cap H_j`$ violates (17), the set $Z$ meets the list and contains at least two witness points. The first event has probability at most $`4Kh_0/q_j`$. The second has probability at most $`\binom K2 k(k-1)/(m(m-1))`$ by conditioning on the original sets and using the uniform affine map. The events are independent since the witnesses were chosen without the lists. Sum over all local slots and all original rows, obtaining

```math
\sum_j LC_jq_j\, O\left(\frac{K^3 h_0}{m q_j}\right)
=O(K^3/k)=o(1).
\qquad (25)
```

For the reserved slots of case 2, the holes avoid their first vertices. Fix any larger constant integer $`T\ge T_0`$. Those losing protection at $T$ are among the at most $`q_j(T)-\sigma k=o(m)`$ unprotected slots by (21). Apply the reserved use after (16) to them at $`T_0`$, costing $`o(1)`$. For those still protected, apply it at $T$, costing at most $`O_{\rho,r,t,L}(1/T)`$ over all slots and rows. The event being bounded is a pass **without the first vertex** among the originally reserved slots. Neither the slots, their first vertices, the row experiment nor $L$ and $`\kappa`$ change with this auxiliary $T$. Taking the limsup and then letting $T$ grow gives probability $`o(1)`$. In particular no lower bound for (22) at a growing cutoff is needed.

## One loser for all the answers

Take an outcome of (23) outside all discarded events. Delete the private sets of unretained rows from $`X'`$. For each assignment $`f:[a]\to[t]`$ also delete $`x_{i,f(i)}`$ in each retained row. The result $`N_f`$ loses. It contains $`R'\cup(W'_i\setminus\{x_{i,f(i)}\})`$ for each retained $i$. The control is zero throughout by (24) and monotonicity.

By (18) or the reserved rule, every slot of observer $`j=f(i)`$ is ordered from $`W'_i`$ to this $`N_f`$. Its readout is increasing, hence

```math
F_{f(i)}(W'_i)\le F_{f(i)}(N_f). \qquad (26)
```

Color each witness by its vector of $t$ Boolean answers. At least $t$ distinct rows share a color. Assign one of those rows to each observer and complete $f$ arbitrarily. Any one of the same-color witnesses and this single $`N_f`$ give (20), contradicting the counterexample sequence. This uses the [common color argument](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md). The witness supplying the bitwise order for one observer can differ from the witness supplying it for another.
