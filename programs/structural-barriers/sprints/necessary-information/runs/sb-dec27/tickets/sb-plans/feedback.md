# What does completing an earlier pair reveal about the future?

[All-interleaving replay](replay.md) · [Information needed to recover the plans](information.md)

This is the sequential entropy test in the forecast. It identifies a necessary direction of information flow near the local lower bound and a failure of a proposed pointwise comparison. The counterexample below is a conditional distribution. It does not construct a protocol.

## Expected change at one step

Use [the parent marking experiment](https://github.com/amcnamara/research-complexity/blob/c927dca9f00c8ee8d2567424a7427dc777cfead7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pilot/pilots.md#replay-in-the-actual-decision-order) on the **original** tree. Here there is no second execution. Mark with density $`r_0=4/(1+3^k)^2`$, so $`\gamma/r_0=o(1)`$. Use uninformative pair signs on marked groups and the residual channel elsewhere. Initial data $H$ include tapes, all signs and simulation seeds as there, the marks $S$, and all unmarked truths. Give the analyst additionally the true third bits $C$ of all marks. The marked pairs are independent uniform under the actual law given $`H,C`$. Reveal them one at a time at requests beyond the local pair limit, appending any remaining groups at termination. The next index and plan are known at each step.

Draw $Z$ on the marks from the reconstructed answers using fresh independent answer errors of probability $1/3$ and inversion, independently of the rest given $`B,W,S`$. Do not reveal it to the tree or use it to choose an index. At a step with past $G$ (including $`H,C`$), write $i$ for the next index, $`x_i`$ for its true pair and $J$ for the set of indices remaining after it. Define the three numbers in this context, in nats,

```math
b=D_{\rm KL}(P_{Z_i\mid G}\Vert U_8),\qquad
u=I(Z_i;Z_J\mid G),\qquad v=I(x_i;Z_J\mid G),
```

where $`U_j`$ denotes the uniform law on $j$ atoms. Use lower-case quantities conditionally on the given past. Let bars denote expected sums over steps divided by $`nr_0`$.

Consider the divergence from uniform of the remaining fresh triples given the past. By the chain rule, before this step it equals the divergence for $`Z_J`$ plus $`b+u`$. Revealing $`x_i`$ increases that divergence for $`Z_J`$ by $v$ in conditional expectation. Hence telescoping to the empty set gives

```math
\bar b+\bar u-\bar v
=\frac{\mathbb E|S|\ln 8-\mathcal H(Z\mid H,C)}{nr_0}
\in [0,\kappa+o(1)],\qquad
\kappa=\ln2-h(13/27).
\qquad (10)
```

Here $h$ is binary entropy in nats. The upper bound is [the parent estimate (8)](../sb-pilot/feedback.md#entropy-of-the-fresh-sample). The fresh sample given $H$ has entropy deficit $`o(nr_0)`$ by coupling with the actual uniform triples. The additional third inputs have at most $`nr_0(\kappa+o(1))`$ nats of information about the report given $H$, since the backward third error is a parity of three answer errors.

For completeness, put $`D_i=(\widehat a_i\oplus\widehat c_i,\widehat b_i)`$, $`w_i=c_i\oplus\widehat c_i`$, and $`l_i=o_i\oplus D_i\oplus(c_i,0)`$ for preliminary sign pair $`o_i`$. By [the two marked identities (5)](../sb-pilot/pilots.md#replay-in-the-actual-decision-order) the marked means of $`F_i\tau(l_i)`$ and $`F_i(-1)^{w_i}\tau(l_i)`$ are $`A+o(1)`$ and $`-3A/10+o(1)`$. These use the private plans by [the plan comparison](../sb-pilot/controls.md#a-distinct-timing-condition). Substituting $`Z_i`$ for the reconstruction gives means $`A/9+o(1)`$ and $`-A/10+o(1)`$, since the characters have weights two and one in answer coordinates. The common nonzero mass tends to $1/2$ by (5) of the replay applied to the preliminary signs, which are independent uniform on marks given the report, tapes, word and fresh sample under the reference.

The two tests on $`Z_i`$ are defined given the past. Under uniform $`Z_i`$ they are independent fair signs conditional on being nonzero. Lower bound $b$ by the conditional divergence on this branch times its probability. Apply binary Pinsker separately to the two signs by subadditivity, then Cauchy–Schwarz across the steps with the branch probabilities as weights. This gives

```math
\bar b\ge(1/81+1/100)A^2-o(1),\qquad
\boxed{\bar v-\bar u\ge(1/81+1/100)A^2-\kappa-o(1).}
\qquad (11)
```

Thus at $`\rho=128/81+o(1)`$, where $`A\ge10/27-o(1)`$, the true pair must supply over $0.002379$ nats more per expected mark about **future fresh samples** than the current fresh sample does, up to vanishing terms. This comparison allows arbitrary adaptive interleaving. The underlying conditional variables concern the same chosen report. A nonpositive difference in the limit would already exclude the local floor.

## Why pointwise comparison fails

Fix the pilot signs and third bit, and use coordinates $`(l,w)`$ for the local reconstruction. Let $l$ range in the order $`00,10,01,11`$ within each of $`w=0,1`$. Translate the true and fresh values to the same origin. The eight-by-eight backward matrix $K$ has entry for row $`(l,w)`$ and column $`(l',w')`$ equal to

```math
K_{(l,w),(l',w')}=\frac1{27}
\begin{cases}
8 & l=l',\ w=w',\\[0pt]
1 & l=l',\ w\ne w',\\[0pt]
2 & l\ne l',\ w=w',\\[0pt]
4 & l\ne l',\ w\ne w'.
\end{cases}
```

For the true pair the channel $M$ is the rowwise restriction to $`w'=0`$ and renormalization, because the true third bit was already exposed. In the ideal local comparison take a row distribution $`\mu`$ for the reconstruction conditional also on a future observation. The proposed comparison would need to control

```math
g(\mu)=D_{\rm KL}(\mu K\Vert U_8)-D_{\rm KL}(\mu M\Vert U_4).
\qquad (12)
```

In fact averaging (12) over real contexts with $`\mu=P_{(l_i,w_i)\mid G,Z_J}`$ gives $`\bar b+\bar u-\bar v+o(1)`$. The fresh law is exactly $`\mu K`$. To justify $`\mu M`$, condition additionally on the report and apply the chain rule to the actual pair reveals against the backward law. The normalized divergence is at most $`\gamma/r_0`$. The fresh future is drawn independently given the report and tapes, so including it at each step does not change that conditional divergence. Averaging away the report and using Pinsker gives vanishing mean variation. Entropy is uniformly continuous on four atoms. The actual pair without the future is uniform given $G$, as used for $v$.

Already on a point mass at $`w=0`$, (12) is about $-0.06265$ nats. The following mixture also passes the signed constraints at the local floor. In a context with plan $+1$ take

```math
p=\frac1{108}(14,21,7,14,\ 13,26,0,13).
```

The opposite plan interchanges $10$ and $01$. Averaging the two signs fairly gives an independent uniform $l$ at each $w$, with third-error masses $`14/27,13/27`$. For the positive plan $`pM=U_4`$, and the two signed means are $10/27$ and $-1/9$. Thus even knowledge of this plan need not change the true pair marginal. This mixture is the limit suggested by the [long-report local sampler](../sb-thresholds/coupling.md#a-stochastic-rule).

With no further information $`g(p)\approx0.0030830\gt\kappa`$. Now give an auxiliary observation identifying the whole row on $`w=0`$ and only the value of $w$ on $`w=1`$. Take the true pair and fresh sample conditionally independent via $M,K$ given the row, independently of this auxiliary observation. The average of $g$ after conditioning becomes

```math
g_*=\frac{14}{27}g(e_{00,0})+
\frac{13}{27}g\big((0,0,0,0,\ 1/4,1/2,0,1/4)\big)
\approx-0.0236672 .
```

Here $`e_{00,0}`$ is a point mass and the four point-mass values at $`w=0`$ coincide. Show this observation with independent probability $`(g(p)-\kappa/2)/(g(p)-g_*)`$, about $0.10243$, using a distinct blank symbol otherwise. The resulting average of (12) is exactly $`\kappa/2`$, inside the allowed interval (10). Thus the local mean constraints plus the scalar telescoping budget alone cannot exclude the floor. In a real protocol the auxiliary variable would have to come from the as-yet-unrevealed groups of a **single** report. This compatibility is absent from the calculation. No claim of attainability follows.
