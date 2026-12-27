# Shared positive tests for the neighbors of any chosen point

This is the cost step for the simultaneous product bound. Many different neighborhoods can use the same gates. In particular the marginal price of adding one more center is independent of the number, the mass and the price of the given tests.

## Setup

On $m$ raw bits let $`Y,Z`$ be nonempty sets with the prescribed labels one and zero. A positive circuit uses binary AND and OR, with constants, inputs, wires, fan-out and depth free. Use nonuniform minimum gate count $`S_0(P)`$ for a positive test $P$. Fix any common base charge $`a\ge1`$. Put $`d=m+1`$. For this note take one list of nonnegative weights on positive tests, with

```math
\begin{aligned}
T&=\sum_j w_j(a+S_0(P_j)),\qquad W=\sum_j w_j,\qquad f(x)=\sum_j w_j P_j(x),\\[0pt]
g(y,z)&=f(y)-f(z)\ge1,\qquad B(y,z)=\sum_j w_j(1-P_j(y))P_j(z).
\end{aligned}
```

The gap holds on $`Y\times Z`$. Take $`b\ge1`$ and assume $`(1+b)T\lt2^m`$. The complementary regime admits a direct circuit for the whole task. We have $`1\le W\le T/a`$. Pool equal truth tables before sampling.

Let $`\theta`$ be midway between the minimum winning and maximum losing scores. Put $`\delta_x=|f(x)-\theta|`$ on these points. The weighted Hamming pseudometric $`\Delta(x,x')=\sum_j w_j|P_j(x)-P_j(x')|`$ satisfies

```math
g(y,z)=\delta_y+\delta_z,\quad
\Delta(y,z)=g(y,z)+2B(y,z),\quad
1/2\le\delta_x\le W .
```

For each pair with $`B\le bg`$, direct an edge from the point of **smaller** $`\delta`$ to the one of larger $`\delta`$, breaking ties arbitrarily. Subsets of these edges are allowed.

**Shared circuit lemma.** At cost $`O((1+b)d^3T)`$ one can prepare positive wires with the following property. For **each** chosen point $p$ at most $`O(d^3)`$ additional positive gates suffice to give one output.

* At a losing center $p$, the output is one on every outgoing neighbor of $p$ and zero on **all** losers.
* At a winning center $p$, the output is zero on every outgoing neighbor of $p$ and one on **all** winners.

A center is a choice made in the circuit description. There is no extra input word. In particular these outputs can correct whole neighborhoods of vertices without committing to any value on the other vertices of the repaired label.

## The fine comparison

Use $`K=128`$ and $`L=4(K+1)(1+2b)`$. We prepare a single sampled count $N$ that satisfies

```math
\Delta(y,z)\le Lg(y,z)\quad\Longrightarrow\quad N(y)\gt N(z).
\qquad (1)
```

A draw selects $j$ with probability $`w_j/W`$. For $`X=P_j(y)-P_j(z)`$ on such a pair we have $`\mathbb E X=g/W`$ and $`\mathbb E X^2=\Delta/W`$. With $`\lambda=1/(2L)`$ the bound $`e^v\le1+v+v^2`$ on $`|v|\le1`$ gives

```math
\mathbb E e^{-\lambda X}\le \exp(-g/(4LW)).
```

Use $`J=\lceil 32LdW\rceil`$ independent draws. Markov's inequality gives failure at most $`e^{-8d}`$ for each pair. This is the relative reverse-weight sampling step of [the fixed extra penalty argument](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#why-a-little-extra-penalty-suffices), here used only on a subset of pairs.

## A comparison at a coarser scale

Consider a losing center $p$. Group its outgoing winners by $`D=2^{j-1}`$ with $`j=0,\ldots,m`$, taking $`\delta_y\in[D,2D)`$. For a nonempty group, put $`u=(1+2b)D`$. We have

```math
\delta_p\lt2D,\qquad
\Delta(p,y)\le4u\ \text{for every member},\qquad
f(z)-f(p)\le2D\ \text{for every loser }z.
\qquad (2)
```

The last inequality uses $`f(z)\le\theta`$. The orientation is essential for controlling this possible upward drift of a loser.

For the scale $D$, make one trial by sampling $`n=\lfloor W/(Ku)\rfloor`$ independent tests and let $`C(x)`$ count their ones. A zero-length count is constant zero. Use **the same count for all centers**. We compare $`C(x)`$ to $`C(p)`$.

* For a member $y$ the probability of $`C(y)\lt C(p)`$ is at most $`n\Delta(p,y)/W\le 4/K=1/32`$, by a union bound over disagreements.
* For a loser $z$ with $`\Delta(p,z)\gt4Ku`$, the probability of $`C(z)\lt C(p)`$ is **greater than $`1/6`$**.

For the second assertion put $`q=\Delta(p,z)/W`$. The distance assumption implies $`W/(Ku)\gt4`$, so $`nq\gt2`$. Each draw has a nonzero difference $`P_j(p)-P_j(z)`$ with probability $q$. Conditional on disagreement, the chance of a positive sign is

```math
\frac12+\frac{f(p)-f(z)}{2\Delta(p,z)}
\ge\frac12-\frac{D}{\Delta(p,z)}.
```

Compare to independent fair signs on the same disagreements, using a common uniform number per sign. On any draw the chance that the true sign is lower than the fair sign is at most $`qD/\Delta(p,z)=D/W`$. Thus a strict positive sum of fair signs implies a strict positive true sum except on an event of probability at most $`nD/W\le1/K`$. The chance of at least one disagreement is at least $`1-e^{-nq}`$. Given a nonempty set of disagreements, the fair sum is positive with probability at least one quarter by symmetry, since conditioning on all but one sign bounds the tie probability by one half. Therefore

```math
\Pr[C(z)\lt C(p)]\ge(1-e^{-2})/4-1/K\gt1/6 .
\qquad (3)
```

This estimate works when the unfavorable mean drift is as large as allowed in (2).

## Simultaneous wires and gate count

Use $`H=9216d`$ independent trials at each scale. For a losing center and a nonempty group take the positive threshold

```math
F_{p,D}(x)=
\left[\sum_{\nu=1}^{H}[C_\nu(x)\ge C_\nu(p)]\ge11H/12\right].
\qquad (4)
```

By [Hoeffding's bound for independent bounded variables](https://doi.org/10.1080/01621459.1963.10500830), at a specified center, scale and point the probability of missing a group member or accepting a loser farther than $`4Ku`$ is at most $`e^{-H/288}=e^{-32d}`$. Indeed the cutoff on the fraction of strict drops is $`1/12`$, at distance at least $`1/24`$ from either relevant mean.

For winning centers use the same draws with all answers and labels reversed **in the analysis**. The score becomes $`W-f`$, the midpoint becomes $`W-\theta`$, and (1) and all distances and offsets are unchanged up to exchanging labels. The counts become $`J-N`$ and $`n-C_\nu`$. Thus this gives the same probability estimates on the other side.

There are at most $`2d\,2^{2m}`$ coarse requirements, and at most $`2^{2m}`$ fine ones. The sum of the failure bounds is below one quarter. The total number of sampled wires is

```math
J+H\sum_D\lfloor W/(K(1+2b)D)\rfloor=O((1+b)dW)
```

since $`\sum_D 1/D\le4`$. Each costs $`T/W`$ in expectation including the base charge. By Markov we can fix all samples successfully at at most four times the expected total price. Sort each list once into descending order. [Binary odd-even merging](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/proof.md#gate-count) supplies all count thresholds at total additional cost $`O((1+b)d^3W)`$, since the logarithms of the list lengths plus two are $`O(d)`$. Every comparator uses one AND and one OR. Use a constant one at threshold zero and a constant zero above the length. This completes the shared preparation. It depends on no choice of particular centers to be used.

## Paying for one center

For a losing center $p$, on each nonempty group take $k$ equal to the minimum fine count $N$ there. Use

```math
F_{p,D}(x)\land[N(x)\ge k].
\qquad (5)
```

Every group member passes. Each loser outside distance $`4Ku`$ from $p$ fails the first test. For a loser inside that distance and any group member $y$ we have

```math
\Delta(y,z)\le 4(K+1)u=LD\le Lg(y,z),
```

so (1) makes that loser fail the second test. OR over all groups, taking zero for an empty collection.

For a winning center take the Boolean dual of the gates in this construction on the reversed data. Explicitly complement the output in the reversed analysis, swapping AND with OR and replacing a threshold on $`n-C`$ of the form $`[n-C\ge k]`$ by $`[C\ge n-k+1]`$. The rule holds also for the fine count. This gives a positive circuit on the actual sorted wires with the second assertion of the lemma. No input or test complement is built.

Each comparison to a chosen center costs one wire from a sorted list. Sorting the $H$ comparisons by insertion for (4) costs $`O(d^2)`$ gates. Across at most $d$ groups this is $`O(d^3)`$ new gates per chosen center, including the final joins. The constants, thresholds and chosen sublists are nonuniform choices. This proves the lemma.
