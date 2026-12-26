# An obstruction to recycling data in separate later uses

Let $`R=\log_2 N`$ and $`K=\lfloor N/R\rfloor`$. Use the full [model and notation of (1)](product.md). The following hypotheses concern specific physical positions. No order or independence across samples from different laws is needed.

## First case

At stage $i$ fix a set $`S_i`$ of physical data positions. Every flag occurs there, at least once, in each forward component. Extra positions and other copies can be anywhere. Assume the following.

1. Under $`P_i`$, the data on $`S_i`$ are independent of the outside positions. Dependencies **within** the data are unrestricted.
2. For each $i$, among positions of $`S_i`$ whose **next** use is at a specified later $j$, there is at most one. Pairwise intersections of size at most one suffice. A position may be used at arbitrarily many stages.
3. The number of ones on $`S_i`$ under $`P_i`$ is fixed per stage, or supported in some interval of $`O(R)`$ consecutive integers.

At **some fixed polynomial price** and error $`N^{-2}`$ such lists cannot exist for large $N$. This excludes even lists with larger mean gain at that price. It applies to a schedule chosen first and filled by independent draws for the current data and arbitrary pin histories, including random projections subject to these conditions. The middle assumptions are the positive-test gaps themselves. The only weight hypothesis is on the measured yes data. In particular the result applies to trying to repeat a fixed two-weight pair in this way, regardless of its weight difference.

The next formulation weakens all three conditions. It also allows many large overlaps, including a bounded number of consecutive uses of a whole block.

## Selecting the times of observation

For each measured stage $i$ choose a **deterministic** set $`T_i`$ of positions. Select for each $`u\in T_i`$ a time $`j_i(u)\in\{i+1,\ldots,K+1\}`$. Time $`K+1`$ means no observation. The intervals of links from $`P_i`$ up to $`P_{j_i(u)}`$, for a single physical $u$, must overlap with multiplicity at most $b$ including the final link to all ones. Any fixed $b$ is allowed. In (2) use these times and $`T_i`$ in place of next uses and $`S_i`$. The proof there is unchanged, as is (3) with the following modification. The sum of the positive changes on all the selected intervals is at most $`b(N+2KN\epsilon)`$, by charging the **positive parts** on individual links, including the last one.

At any actual observation time $j$ require that the law on $`B_{ij}\cup R_{ij}`$ under $`P_j`$ is bounded above in positive tests by the product of the **individual** marginals on $`B_{ij}`$ times the joint law on $`R_{ij}`$, to error $`\eta_{ij}`$. Thus several positions can be observed together if independent on that side. A single position only needs the comparison with the positions still to be observed or set high. Taking the product comparison only for ordinary threshold tests on the total of the remaining bits at every integer cutoff is enough, since fixing earlier observations merely changes a cutoff. In this version (2) is used only for those tests.

Let $`m_{i\lambda}`$ count the flags of component $`\lambda`$ that have **no** occurrence in $`T_i`$, and put
```math
\begin{aligned}
d_i &=\sum_{u\in T_i}(p_{j_i(u),u}-p_{iu})_+ ,\\[0pt]
e_i &=\sum_{u\in T_i}(q_{iu}-p_{j_i(u),u})_+ ,
\qquad q_{iu}=\Pr_{Q_i}[x_u=1].
\end{aligned}
```
The second differences are bounded by the sum of the **negative** changes from $`Q_i`$ to the observation. Hence for any set $I$ of measured stages
```math
\sum_{i\in I}(d_i+e_i)\le b(N+4KN\epsilon). \qquad (8)
```
The middle links are included. A position used for a control at another time has no separate budget.

## A finite inequality

At stage $i$, suppose under $`P_i`$ the count on $`T_i`$ is below $`a_i`$ with probability at most $`\tau_i`$ and has mean at most $`a_i+L_i`$, where $`L_i\ge0`$. Put $`\delta_i=2(K-i)\epsilon+\sum_{j=i+1}^K\eta_{ij}`$. Take any $`l_i\ge 2000`$ with $`\tau_i+\delta_i\le e^{-l_i}`$. At price sufficient for unary counts and [(5)](both.md) for each component with the **same** integer $t$, one necessarily has
```math
(t+1)(1-\epsilon)\le
\mathbb E_\lambda m_{i\lambda}+d_i+e_i+
20000\left(l_i+\frac{(L_i+d_i)^2}{l_i}\right). \qquad (9)
```

Indeed the upper product of (2) now consists of individual bits. Its mean is at most $`a_i+L_i+d_i`$. Its lower tail at $`a_i`$ is at most $`e^{-l_i}`$ by (2). Write $`r_u=p_{j_i(u),u}`$. Equation (4) at block width one bounds its variance $`\sum_{u\in T_i} r_u(1-r_u)`$. With the physical reference bit chosen high exactly at $`r_u\ge1/2`$, the mean number of missing high positions under $`P_i`$ plus present low positions under $`Q_i`$ is at most
```math
d_i+e_i+\sum_{u\in T_i}\min(r_u,1-r_u)
\le d_i+e_i+2\sum_{u\in T_i} r_u(1-r_u) .
```
In each component separately choose one representative per visible flag and use its physical reference bit, assigning zero to the remaining flags. Distinct flags use distinct representatives. Their two exceptional counts in [(7)](both.md#consequence-on-laws) are bounded by the corresponding physical counts plus $`m_{i\lambda}`$ in total. Use (7) **before** averaging. Although the chosen flags and the separating tests may depend on the component, the physical counts average to the two very native expectations above by the common index law. This proves (9). In particular it does not require solving matching by a positive circuit on logarithmic bands.

## At the requested length

Fix $`\rho,c\gt0`$, $`J\gt1`$, a multiplicity $b$ and a constant $C$. Suppose $`|I|\ge\rho K`$, and at these stages
```math
L_i+\mathbb E_\lambda m_{i\lambda}\le CR,\qquad
\tau_i+\sum_{j=i+1}^K\eta_{ij}\le N^{-c}.
```
Then at $`\epsilon=N^{-J}`$ there is a fixed $A$ such that no list meeting these conditions survives price $`\lfloor N^A\rfloor`$ for large $N$. To see this choose $`l_i=\min(c,J-1)(\ln N)/2`$. Equation (8) gives some $`i\in I`$ with $`d_i+e_i\le 10 b R/\rho`$ eventually. The right side of (9) is at most $`C'R`$ with $`C'`$ independent of the price degree. Set $`t=\lceil 2(C'+1)R\rceil`$. Formula (5) on at most $N$ flags, the ordinary polynomial size of matching, and $`2N^2`$ counting gates fit one fixed polynomial. This contradicts (9). The first case follows with $`b=1`$ and zero exceptional and dependence errors.

More quantitatively, for this deterministic choice of times the test only requires the upper-tail comparison (2) at **one** cutoff per measured stage. If the relevant inequalities fail by a total inverse polynomial amount, they identify a dependence of later bits on the unrevealed remainder. If the active weight is allowed to spread, the parameter $`L_i`$ must be retained. Constant bounds on the number of **different** weights alone need not bound this parameter.

## What this excludes

Consider an array of disjoint groups of stages, each consisting of up to $b$ repetitions of an arbitrary set. If distinct groups' sets meet in at most one position, record each position at the first stage of the next group containing it. The tested overlaps within a group can be the **entire** data set. Each position spans at most $b$ intervals at once. Thus the first conclusion continues to hold for this schedule under hypotheses 1 and 3. In particular pairwise intersection size by itself is not the relevant bound.

Conversely, a data set used intact indefinitely, with strong dependence among its bits, need not admit any cheap selection of these observations. Nor need a random placement of a component put all but logarithmically many of its flags in one such measured region. The [ordered-map comparison](https://github.com/amcnamara/research-complexity/blob/f21ca43e2cebfdfd13b02edc1e61a321bffb279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap/result.md) instead uses pointwise ordered bridges with independent pivot draws in (16), or entropy and a particular balanced raw law in (5) of its routing argument. The present obstruction uses neither of those assumptions. Independence in its first case refers only to one side at a time. It is an extra hypothesis on the native marginals.
