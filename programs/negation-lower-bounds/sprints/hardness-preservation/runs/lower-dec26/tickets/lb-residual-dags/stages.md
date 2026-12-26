# A stage with more deletions than the drop in the minimum

**Graph capacity.** Use the fixed K3 parameters of [the comparison problem](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compare.md) and [the density reduction](density.md). Suppose $`bm\le Q`$ and one graph on $w$ vertices receives arbitrary data from a joint positive circuit of polynomial size in $n$ on $b$ independent seed words. Write $J$ for the presence of a clique of size $`K=\lceil w/2\rceil`$. Assume there are fixed polynomial-size positive cofactors $`A\le B`$ with

```math
\bigvee_{\ell=1}^b h(x_\ell)=A(x)\lor(B(x)\land J(x)) \qquad (18)
```

whenever at most one word wins. Then

```math
bm\le Q/4+o(Q). \qquad (19)
```

No edge format is required. We prove (19) by contradiction on a subsequence with $`bm\ge (1/4+\delta)Q`$ for fixed $`\delta\gt0`$. We use the lists $`I,E_i`$ and the **one** set of physical edges $`\mathcal E`$ of [(4)–(5)](density.md#two-successive-cutoffs). We have $`|I|m-|\mathcal E|\ge\delta Q/2`$ eventually.

## Minimizing supports in nested masks

Let $`\mathcal H`$ consist of all qualifying supports, the images of $`1,\ldots,k`$ under polynomials of degree below $c$ over $`\mathbb F_m`$ having at least $`k/2`$ distinct values. The seed accepts exactly the sets containing one of these supports. The family is invariant under invertible affine relabellings by postcomposition. Use the same $`z,p`$ as in the density reduction, taken sufficiently small that

```math
m^c z^{k/2}\le 2^{-k},\qquad
m^c (2p)^{k/2}\le 2^{-k},\qquad
m^c 2^k p^{k/4}\le 2^{-k}.
```

This is possible since $`c\log m=O(k)`$. Take $`r_0=p/2`$. For a fixed integer $`T\ge1`$ to be chosen, set $`r_t=r_0+t p/(2T)`$ for $`0\le t\le T`$. In a single word use one random polynomial image $Y$ and one independent nested mask process. At each density choose $`S_t`$ minimizing

```math
d_t=|S_t\setminus R_{r_t}|,\qquad
S_t\in\mathcal H,\quad S_t\subseteq R_{r_t}\cup Y.
```

Break ties by a fixed order. If $Y$ itself fails to qualify, put all $`S_t=\varnothing`$ and $`d_t=0`$ for the experiment. This exceptional event has probability $`o(1)`$ by the expected $`O(k^2/m)`$ pair collisions. With probability $`1-o(1)`$ every support meets $`R_p`$ in fewer than $`k/4`$ positions by the third density bound, using at most $`2^k`$ subsets of each of at most $`m^c`$ supports. Consequently

```math
k\ge d_0\ge d_1\ge\cdots\ge d_T\ge0,\qquad
\Pr[d_T\ge k/4]=1-o(1). \qquad (20)
```

The monotonicity is deterministic, since any earlier candidate remains available and the number of its positions outside the mask can only fall.

At stage $`t\lt T`$ apply [the preservation lemma](preserve.md) with $`r=r_t`$, $`v=r_{t+1}`$, $`u=(r+v)/2`$, $`S=S_t`$ and $`Z=S_t\setminus R_r`$. The reserve density remains $`r_0`$. Its two inputs (10) have the following property. If $Y$ qualifies and

```math
|M|\gt d_t-d_{t+1}, \qquad (21)
```

then $P$ wins and word $i$ of $N$ loses. Indeed a support in $`N_i`$, pulled back under $`\phi`$, would lie in $`R_v\cup Y`$ and would use at most $`d_t-|M|\lt d_{t+1}`$ positions outside $`R_v`$. This is impossible even if some deleted positions reappear in $`R'_v`$.

## Ensuring both graph answers

All other words of $N$ lose with probability $`1-o(1)`$ by $`b2^{-k}=o(1)`$. Also

```math
A(P)=0,\qquad B(N)=1 \qquad (22)
```

with probability $`1-o(1)`$ simultaneously for every deletion set at the sampled stage. Here only one uniform affine map is used, independently of the samples defining the supports. To see the first assertion, $A$ on the isolated word is bounded by $h$ from (18). Dominate $`P_i`$ by $`R'_p\cup Y'`$. These transformed samples are independent of one another with their original laws. Apply [(1)](density.md#an-estimate-with-a-multiplicative-constant) to the isolated cofactor after fixing $`R'_p`$, with another mask of density $p$ for comparison. The mean acceptance is at most $`2m^c(2p)^{k/2}+n^{-\omega(1)}`$.

For the second assertion fix the other words at any losing masks. On the remaining word $B$ dominates $h$ by (18), so accepts a random image with probability $`1-o(1)`$. By [the output-label argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) it accepts a product mask of density $`r_0`$ with probability $`1-o(1)`$, uniformly over these restrictions. Indeed the label of (2) before the output reduction has acceptance at most $`1/3`$ on the image unless it is identically one. Apply this to the reserve $`R'_{r_0}`$ and use monotonicity. Thus under (21) and the high probability conditions, (18) forces $`J(P)=1`$ and $`J(N)=0`$.

## A constant fraction of covered positions

The key is a lower bound **independent of the number of stages**. At any one stage use any deterministic sets $`F_e`$ from [the preservation lemma](preserve.md#sampling-and-claim). Their $`O(\log m)`$ size bound can have a constant depending on the stage and the requested error. Let $`L_t`$ count positions of $`Z'`$ covered by (11). We show that for some $`\gamma\gt0`$ depending only on $`\delta,r_0`$,

```math
\mathbb E L_t\ge\gamma k \qquad (23)
```

for all sufficiently large lengths. The length threshold may depend on all fixed constants.

Mark one member of each nonempty $`F_e`$. Discard marked positions as candidates. Every incidence of an unmarked position $x$ with $`F_e`$ has $`d=|F_e|\ge2`$. Give it cost

```math
-\ln(1-(1-r_0)^{d-1}).
```

The total cost per edge is at most a finite constant $`C_0`$ depending only on $`r_0`$, since $d$ times this expression tends to zero. Thus over all remaining positions of the words in $I$ the cost is at most $`C_0 Q`$. Total incidences are $`O(Q\log m)`$. Discard positions with cost above $`8C_0/\delta`$ or more than $`(\ln m)^2`$ incidences. At least $`\delta Q/4`$ candidates remain for large $n$. Discarding a candidate places no restriction on the bits of the masks.

Fix a remaining candidate $`x=(i,j)`$ and take the word to be $i$. Under independent mask bits as in $W$, the chance of covering $x$ is at least

```math
\beta=\exp(-8C_0/\delta).
```

Indeed the requirements that the reserve hit $`F_e\setminus\{x\}`$ are increasing. Their conjunction has probability at least the product by positive association, obtained inductively by conditioning on the last bit and using nonnegative covariance of two increasing functions of that bit. Every density is at least $`r_0`$. This argument does not yet condition on a position of $Z$ mapping to $j$.

Fix the outside masks $O$. Let $`b_x(O)`$ be the conditional success probability with a fresh word mask at density $`r_0`$. The required bits in word $i$ belong to a fixed set $`H_x`$ excluding $j$, of size $`O((\log m)^3)`$. For each $`a\in\mathbb F_m`$ let $`U_{a,j}`$ be the fraction of the $`m-1`$ maps

```math
\phi_s(y)=j+s(y-a),\qquad s\ne0,
```

for which the actual transformed reserve covers $x$. Over the original mask, conditional on $O$, this fraction has mean $`b_x(O)`$ and variance at most $`|H_x|^2/(m-1)`$. For fixed $s$ there are at most $`|H_x|^2`$ multipliers with intersecting preimages of $`H_x`$, by ratios of nonzero differences from $j$. Disjoint preimages give independent indicators. This is the [affine variance argument](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md#small-sets), now averaged over positions.

By Chebyshev the expected number of $a$ with $`U_{a,j}\lt b_x(O)-\beta/16`$ is $`O((\log m)^6)=o(k)`$. This is small even if $Z$ uses every such exceptional position. Using independence of $Z$ from $O$, (20), and $`\mathbb E b_x(O)\ge\beta`$, we get

```math
\mathbb E\sum_{a\in Z}U_{a,j}
\ge \mathbb E|Z|\cdot\mathbb E b_x(O)-k\beta/16-o(k)
\ge k\beta/8 .
```

A uniform affine map sends each $a$ to $j$ with probability $`1/m`$, uniformly among the displayed multipliers conditional on doing so. Distinct $a$ cannot map to $j$ simultaneously. Hence $x$ contributes at least $`k\beta/(8m)`$ to the expected count given word $i$. Summing over candidates and dividing by $`|I|`$, using $`|I|m\le Q`$, proves (23) with $`\gamma=\delta\beta/32`$. This expectation is for **one common map**, even though we computed it one candidate at a time.

## Choosing the stage and the two probes

Choose $`T\gt4/\gamma`$ first and use $`\tau=\gamma/4`$ in the preservation lemma. These choices are legitimate because the bound in (23) uses only the initial reserve density and the capacity gap. For each stage take $M$ to be all covered positions of $`Z'`$ outside $`B_*`$. By (12) and (23) its expected size is at least $`3\gamma k/4-o(k)`$. Now sample $t$ uniformly in $`0,\ldots,T-1`$ independently of the word and the samples. By (20),

```math
\mathbb E[d_t-d_{t+1}]=\mathbb E[d_0-d_T]/T\le k/T .
```

Thus the expected value of $`|M|-(d_t-d_{t+1})`$ is at least $`\gamma k/2-o(k)`$. It is bounded above by $k$, so (21) holds with probability bounded below. All high probability conditions for (10)–(22) together fail with probability $`o(1)`$, since the number of stages is fixed. We can meet them together with (21).

The same graph must now reject $N$ by (18) and contain the original passing clique of $P$ on $N$ by preservation. This contradiction proves (19). Only the proof samples a stage. The circuit gets one query and no random choices, advice about a stage or permission to change wiring between the probes.
