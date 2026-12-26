# Hidden phases against arbitrary negative mixtures

Use the [direct law and mean positive gap](../sim-limit-uniform/rounding.md) at `08cddb74b7dcd8e6c26295f29389bb1e90a058fa`. Let $`Y_u`$ be the minimum when just the yes population has to be a uniform multiset of size $`u`$, repetitions allowed. The no population is arbitrary. Both populations are fixed across all middle weights, and the only disclosed information is the weight. Write $`H`$ for the unrestricted minimum and $`H_m`$ for the minimum with at most $`m`$ distinct sources per side with arbitrary masses. At ambient order $`V`$ put $`N=\binom V2`$, $`R=(\log_2 N)^{3/2}`$ and

```math
M=\min(m,N),\qquad A=\min(M,R),\qquad
J_m=\sqrt{A(1+\log(M/A))}.
```

Suppose every band of $`D`$ consecutive weights at order $`V`$ has an exact positive HC circuit, with one polynomial bound across all orders and starts, $`1\le D\le(\log_2 N)^{O(1)}`$. For any $`1\le m\le N^a`$ with fixed $`a\ge1`$, we will construct a **single law** of worst-case polynomial costs satisfying

```math
\begin{aligned}
H=Y_{2m}&=0,\qquad H_m=0 \ \text{for }m\ge2,\\[0pt]
\min_{1\le u\le m}Y_u &\asymp Y_m\asymp
\min\left\{\frac{DR}N,\frac{J_m}m\right\}.
\end{aligned} \qquad (7)
```

## Phase length and number of types

Use [hidden phases (5)–(7)](../sim-limit-hidden/phases.md) and [the sign matrix (9)](../sim-limit-hidden/groups.md#the-matrix) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c`. There are $`4s=\Theta(R)`$ disjoint phases of $`B_0=\Theta(N/R)`$ consecutive middle weights after discarding at most three phases. At each weight within such an interval the probability of selecting it is at least a constant $`c_0\gt0`$ for **each** word. The whole address distribution depends only on the weight. Each continuation is clipped to zero below and one above its retained interval. Hence the other addresses, including constants at unused addresses, contribute zero to the signed difference. Trimming to a shorter interval preserves the pointwise probability there. We will count the loss in coverage separately.

For integers $`G,k,d\ge1`$ put $`P=2^d`$, and divide each retained interval of length $`GL\le B_0`$ into $`G`$ blocks of $`L`$ positions, $`P`$ dividing $`L`$. Each block has $`P`$ ordered leaves of $`L/P`$ positions. In each block create $`k(P-1)`$ active yes types and include one additional slack type in block zero only. Take the [displayed yes sources and comparator no](blocks.md) of (1)–(6). The target mixture on these yes graphs is

```math
n_0=Gk(P-1),\qquad
\pi_{\rm active}=\frac1{2m}\ \text{per type},\qquad
\pi_* = 1-\frac{n_0}{2m} . \qquad (8)
```

Here are choices for all sufficiently large orders. Put $`p=2^{\lfloor(\log_2 b)/8\rfloor}`$, $`k_0=\lfloor s/2048\rfloor`$ and $`b=\lfloor\delta V\rfloor`$ as in the placement.

* If $`m\lt2k_0p`$, take $`k=d=G=1`$ and $`L=p^2`$.
* Otherwise take $`k=k_0`$, $`P=p`$ and

```math
G=\min\left\{\left\lfloor\frac m{2kP}\right\rfloor,
\left\lfloor\frac{B_0}P\right\rfloor\right\},\qquad
L=P\min\left\{P,\left\lfloor\frac{B_0}{GP}\right\rfloor\right\}. \qquad (9)
```

In both cases $`n_0\le\max(1,m-1)`$, $`n_0=O(N)`$, $`GL\le B_0=o(b^2)`$, and $`(k(P-1)+1)L=O(Rp^3)=o(b)`$. Thus [the local tests](blocks.md) apply. Also $`L\ge p\gg D`$. Shortening the intervals will cost a factor $`GL/B_0`$. We have

```math
\frac{GL}{B_0}\frac{\sqrt{kd}}m
\ \gtrsim\ \min\left\{\frac{D}{B_0},\frac{J_m}m\right\}. \qquad (10)
```

Indeed in the small case $`GL/m\gt p/(2k_0)\gg D`$. In (9) we have $`\sqrt{kd}\asymp\sqrt{R\log N}\asymp J_m`$ since $`m\ge 2k_0p`$. If $`GL\ge B_0/2`$ this suffices. Otherwise the bin length cap must have been attained, $`L=P^2`$, since rounding $`B_0/(GP)\ge1`$ down retains at least half. Also $`G\lt\lfloor B_0/P\rfloor`$, since that many blocks of length at least $`P`$ would retain at least half. Thus $`G\ge m/(4kP)`$, giving $`GL/m\ge P/(4k)\gg D`$. This proves (10) even for intervals whose relative length vanishes.

## Two lists and two orientations

Fix $`s`$ sign rows $`\epsilon_j\in\{-1,1\}^k`$ with $`s^{-1}\sum_j|\langle\epsilon_j,v\rangle|\ge c\|v\|_2`$ for all real $`k`$-vectors. This is the sign estimate above, applicable since $`s\ge2048k`$. Reuse these rows in every block. For each $`j`$ use four phases, two lists denoted by $`+,-`$, each with forward and reverse orders. The following profiles are the [dyadic comparison (9)–(13)](../sim-limit-uniform/dyadic.md) at `08cddb74b7dcd8e6c26295f29389bb1e90a058fa`, used locally.

In a block index the active types by $`(I,i)`$ for internal intervals $`I=[l_I,r_I)`$ in the binary subdivision of $`[0,P)`$ and coordinates $`1\le i\le k`$. With midpoint $`c_I`$ and leaf $`t`$ define

```math
A_I(t)=\tfrac12([t\ge l_I]+[t\ge r_I]),\quad
B_I(t)=[t\ge c_I],\quad
h_I(t)=2(A_I(t)-B_I(t)).
```

The pair $`p^+_{j,I,i},p^-_{j,I,i}`$ is $`A_I,B_I`$ in that order for sign $`+1`$ and swapped for sign $`-1`$. Hence $`h_I`$ is one on the left half, minus one on the right half and zero elsewhere, and $`2(p^+-p^-)=\epsilon_{j,i}h_I`$. The slack entry is zero in its block. Make the subsets $`S_g`$ in (5) by a fair choice of the first or second threshold of each $`A_I`$, using the same coin for all entries. Each $`B_I`$ uses its own single threshold. Repeat a leaf's subset over all its positions. The list increases under inclusion. A reverse phase uses the reverse order of the same construction of subsets in (5), so it implements the complementary membership probabilities. Only the marginal probabilities of the two phases are needed.

Choose a comparator index independently with law $`\pi`$. Give the no type recognized by $`T`$ the displayed forward bit of this index and the corresponding reverse bit on the reversed list, by the last step in [the positive construction](blocks.md#comparisons-on-all-sources). Off its own block that index uses zero before its block and one after. These are increasing lists in their respective orientations. Averaging gives exactly the displayed $`\pi`$-mixture on the comparator no. The actual circuits use only positive gates after the address. Neither the lists nor the comparator coin are disclosed.

## What arbitrary mass can cancel

Take **any** multiset of $`u\le m`$ yes sources, and **any** no population. Write $`\lambda`$ for the no mass passing $`T`$ and $`n_{g,I,i}`$ for counts of positive sources assigned by (4). These counts can have repetitions. They exclude the slack and all unassigned sources. Put

```math
x_{g,I,i}=n_{g,I,i}/u-\lambda/(2m).
\qquad \lambda\ge\tfrac12\ \Longrightarrow\space
|x_{g,I,i}|\ge 1/(4m). \qquad (11)
```

A zero count leaves $`\lambda/(2m)`$. A positive count contributes at least $`1/m`$ against at most $`1/(2m)`$. There is **no** constraint that the assigned yes mass equal $`\lambda`$.

At any forward position in block $`g`$, use the specified bits in (5) as lower bounds on yes and upper bounds on no, with the comparator modification. Call their mean difference $`d^\sigma`$ for list $`\sigma`$, holding the sign row and position fixed. At the matched reverse position the specified difference is exactly $`-d^\sigma`$ since the specified bits are complementary on each individual source. Thus the two actual ideal differences in this mode are bounded **below** by these quantities. Writing $`t`$ for the leaf,

```math
\begin{aligned}
d^\sigma &= b_0+\sum_{I,i}x_{g,I,i}p^\sigma_{j,I,i}(t),\\[0pt]
2(d^+-d^-)&=\langle\epsilon_j,Z_g(t)\rangle,\qquad
Z_{g,i}(t)=\sum_I h_I(t)x_{g,I,i}.
\end{aligned} \qquad (12)
```

The baseline $`b_0`$ contains all neutral forward bits on unassigned yes and noncomparator no graphs, the off-block assigned and target contributions, and the slack. All of these are independent of the list. Indeed even the neutral bit $`[z\lt z_g-4L+t']`$ depends only on source count, block and the full offset $`t'`$, with identical offsets in the two forward phases. That is why the second line holds for arbitrary no mixtures. It is applied to bounds on the means, without subtracting two lower bounds on actual outputs.

For $`\lambda\ge1/2`$, at a uniform leaf the successive contributions to each coordinate are fair signs times magnitudes at least $`1/(4m)`$ chosen from the preceding path. By [the variable-amplitude walk estimate (11)](../sim-limit-uniform/dyadic.md#average-absolute-discrepancy) the mean absolute endpoint is at least $`\sqrt d/(32m)`$. For clarity, the absolute endpoint after the remaining constant steps is convex in its starting point after averaging the steps. Averaging that convex function over two opposite shifts increases with the absolute shift. Induct from the leaves and use the second and fourth moments of a simple walk. Applying the sign estimate and $`\|v\|_2\ge\|v\|_1/\sqrt k`$ gives in **every** block

```math
\mathbb E_{j,t}|\langle\epsilon_j,Z_g(t)\rangle|
\ \gtrsim\ \sqrt{kd}/m . \qquad (13)
```

There is no additional factor $`1/G`$ since every block gives this much and the blocks have equal lengths.

## Price of unmarked no graphs and exact zero

Use equal probabilities for the list mode above and a clip mode. In the retained interval of each phase take $`M_0=\lceil GL/D\rceil`$ consecutive clips of length $`D`$ except possibly the last. Pick one uniformly. On it use the supplied positive HC answer OR $`T`$, using an enclosing band if needed. Return zero below and one above. A single clip covers the weight, giving conditional mean difference $`a_0=(1-\lambda)/M_0`$ on the true core.

In both modes use independent continuation coins and the same address procedure. For each list the two signed differences after hiding the address, placement and coins are bounded below by

```math
\frac{\rho}2(a_0+d^\sigma),\qquad
\frac{\rho'}2(a_0-d^\sigma),\qquad \rho,\rho'\ge c_0 . \qquad (14)
```

Keeping the favorable orientation gives positive parts summing to at least $`c_0(a_0+|d^\sigma|)/2`$. With both lists this is at least $`c_0(a_0+|\langle\epsilon_j,Z_g(t)\rangle|/4)`$ by (12). If $`\lambda\lt1/2`$ the clip term gives order $`1/M_0`$. Otherwise (13) applies. The $`4sGL`$ retained weights constitute a fraction $`\Theta(GL/B_0)`$ of all middle weights. Thus the ideal lower bound for **every** denominator $`u\le m`$ is

```math
\Omega\left(\frac{GL}{B_0}
  \min\left\{\frac1{M_0},\frac{\sqrt{kd}}m\right\}\right)
\ \gtrsim\ \min\left\{\frac{DR}N,\frac{J_m}m\right\} . \qquad (15)
```

This uses (10) and $`GL\ge D`$. The positive part is taken only after the hidden averages in (14). In particular, the proof does not assume equal probabilities in the paired phases.

For equality in the ideal comparison use (8) on displayed yes sources and a single comparator no. Both modes agree in expectation at every weight. Now with probability $`\eta=N^{-a-3}`$ replace the entire draw by $`T`$ alone. Ideal differences on the comparison pair are then $`-\eta`$ everywhere. After substituting the implemented core marks the total error in each difference is at most $`2^{-\Omega(V)}\lt\eta`$. This gives exact zero for $`H`$ and $`Y_{2m}`$, and for $`H_m`$ when $`m\ge2`$. Every other ideal difference changes by at most $`2\eta+2^{-\Omega(V)}`$, negligible in (15). No response has been conditioned on decoder success.

For an upper bound repeat the bare half-clique and use the empty no. Only the clip mode separates them on the true core, giving at most $`O(GL/(B_0M_0))=O(DR/N)`$ plus decoder loss. The other upper bound at $`u=m`$ follows from $`H=0`$ and [rounding (4)](../sim-limit-uniform/rounding.md#application-at-the-original-order). This proves (7).

## Gate and verification costs

The address tests spend $`\lfloor\log_2\log_2 N\rfloor`$ NOTs to locate a bucket and the rest of $`\lfloor\log_2 N\rfloor`$ on fresh tests. At any frozen transcript prefix, even an unreachable one, each next test reduces to one positive OR of ANDs of polynomial total size. Both sides of each NOT are available for positive selection of continuations. There are at most $`N`$ transcripts. All clipping, comparator and type operations after the address are positive, with polynomially many gates even if copied for each transcript and interval. The band circuits have a common polynomial bound. All sampling is finite, preselected independently of the input. The construction uses worst-case polynomial actual and total prefix description sizes with the same per-draw NOT budget as the original law.

[Mixtures.lean](Mixtures.lean) checks cancellation in (12) with a common baseline, complementary bounds, the two pairs in (14), the mass split and the integer short-phase implication in (10). [mixtures.py](mixtures.py) uses integer numerators for 35,745 small count and mass comparisons, four exact ties and 72 larger cases, including unequal address probabilities, arbitrary neutral bits and repeated types. It checks 22,016 parameter choices. These checks use all sign patterns in small dimensions. The existence of the small fixed matrix, general graph and gate arguments, asymptotics and prior implications are hand proofs.
