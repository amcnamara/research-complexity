# Conditional signs at the full positive price

**PRODUCT · circuit · candidate.** A growing raw interval permits arbitrary signed computations on most of the input at once. The unsigned part can be chosen after looking at the counts. The cost below includes the conditions themselves. This gives a test on the true positive advantage, including when the laws have unrelated correlations between groups.

## Experiment

Use [the brief](../../../../SPRINT.md) and [Lift2 experiment](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At each sufficiently large order fix the labelled ordered split host, requests, matching and first-core singleton charge before circuit choices. Require exact acceptance on the upward closure $U$ of coherent edge rows and exact rejection on the downward closure $V$ of parity columns from common two-entry tables. The gap is free. Count physical binary AND, binary OR and unary NOT gates, each once, including complements of raw inputs and all shared producers. Inputs, constants, wires, fan-out and depth are free. The baseline lower comparison retains induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. Set

```math
 P=16v,\quad \ell=\log_2 P,\quad L=\log_2\ell,\quad
 X=U\cap Z,\quad Y=V\cap Z,\quad Z=\{F_-=0,\ F_+=1\}
```

for the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. For any laws $`\mu,\nu`$ on $`X,Y`$ write $`t=\delta_s`$ for the maximum of $`\mathbb E_\mu H-\mathbb E_\nu H`$ over positive circuits on raw ports with at most $`s=P^5`$ binary gates, including constants. Let $`\Delta=\mathbb E_\nu|y|-\mathbb E_\mu|x|`$ and $`D=\Delta+Pt`$. The [nonempty-star inequality](../l3-local-orders/orders.md#budget-and-target) at `5c87e834860b77ca2c0d562d780947540e4290c3` gives $`D\ge vt`$. The full target is

```math
 D\ge W(1-t) \quad\text{for every pair of laws}. \qquad (1)
```

The test is allowed to depend on the laws. No restricted substitute for $t$ is used.

## A positive computation for one cut

Partition the raw positions into $m$ groups, and write $`p(z)`$ for the vector of their counts. A group can contain many vertices. For an integer $`h\ge1`$, consider erasing any set $E$ of at most $h$ groups. In each erasure problem supply **both** signs of every raw bit outside $E$ and only its actual positive value inside $E$. Give the circuit all the counts of one vector $u$ in unary with their opposite flags. The promise about these data will be stated below. One can run an arbitrary Boolean circuit on the signed inputs by producing both rails of each gate by De Morgan. The resulting positive circuit may use the bits in $E$ only positively. It may even use different observations on every possible exterior, implemented by one joint producer of the stated cost. A separate circuit for every exterior would have to be paid for.

The goal at cut $j$ is a positive bit which is one on all words of weight at least $j$, zero on all words of weight below $`j-h`$, and in between computes an answer. We give a sufficient condition for two types of coverage in this band.

* A lower answer should accept a specified set $`X_0\subseteq X`$ and reject **all** $Y$.
* An upper answer should accept **all** $X$ and reject a specified set $`Y_0\subseteq Y`$.

For either type let $`A,B`$ denote the required row and column sets. Suppose for each $`a\in[j-h,j-1]\cap[0,P]`$ and each $E$ there is a test $`T_{a,E}`$ as above of size at most $S$, satisfying

```math
 \begin{aligned}
 T_{a,E}(x,p(x))&=1
 &&(x\in A,\ |x|=a),\\[0pt]
 T_{a,E}(y,u)&=0
 &&(y\in B,\ |y|\lt j,\ u\le p(y),\space
 \textstyle\sum_i u_i=a,\ u_i=p_i(y)\text{ off }E).
 \end{aligned} \qquad (2)
```

Use $S$ after converting signed computations. A test independent of $u$ need only be correct on the indicated two classes with correctly supplied exterior signs. In particular it is allowed to deal with a **different** remaining component, basis, choice of local predictions or projection on each exterior, without a message describing which choice was made.

Put $`C=\binom{m+h}{h}`$. There is a positive cut bit using

```math
 O\left(h\left(P^2 Q^2+Q C(S+P^2)\right)\right)
 \quad\text{gates},\qquad Q=O(h C^2). \qquad (3)
```

**Labels for a short interval.** There are at most $C$ vectors in $`\mathbb N^m`$ of total at most $h$. Choose an additive label $`\sigma(u)=\sum_i w_i u_i\bmod Q`$ distinguishing all these vectors, with $`Q=1+h C^2`$. Indeed choose independent uniform weights modulo $Q$. In any nonzero difference one nonzero coefficient has absolute value at most $h$, so after fixing other weights the probability of a tie is at most $`h/Q`$ by the linear congruence. The union bound works. If $p$ has total at most $`a+h`$, there is at most one $`u\le p`$ of total $a$ per label. Otherwise the two deficits $`p-u`$ would collide. The same weights serve all words, all totals and both types of answer.

This label count is sharp in the logarithmic order for unique decoding when $`m\ge2h`$ and the groups have positive capacities. Take a common upper profile with one in every group. Deleting one on each of any $h$ groups gives $`\binom mh`$ candidates at the same total. Thus the necessary number of label bits is at least $`\log_2\binom mh\ge h\log_2(m/h)`$, compared to $`O(h\log_2(1+m/h))`$ above. For the band with strict cutoff use $`h-1`$ deletions or increase its width by one. This limits this particular form of decoding.

**No signed count is supplied.** Compute the unary threshold table of every group and the full count. For each prefix store a positive bit for every total up to $P$ and label modulo $Q$, asserting existence of a subprofile of the available counts of exactly that total and label. Start with the empty profile. Extend by OR over a choice of count $k$ in the next group, ANDing its threshold with the corresponding prefix entry. Use suffix tables too. For each group $i$ and value $k$ compute availability of a profile of total $a$ and label $c$ with $`u_i=k`$ by the prefix and suffix tables, requiring the threshold for $k$. For each $`i,k`$ this costs $`O(PQ^2)`$ for all output labels by looping over prefix totals and both labels. The sum of the numbers of choices of $k$ is $`P+m\le2P`$ for nonempty groups. This proves the first price in (3).

Under the label-availability guard and the band bound $`|z|\lt j`$, these flags are one-hot by uniqueness. Both signs of every comparison on $`u_i`$ can therefore be read by ORs. For a raw bit $b$ of group $i$, use as its second rail the OR over $k$ of the flag for $`u_i=k`$ AND the test that the group without $b$ contains at least $k$ ones. This is exact on every group with $`u_i=p_i(z)`$. For the omitted-position counts use all prefix and suffix thresholds of that group and combine them at each requested cutoff. A naive separate count table per omitted position would cost $`O(P^3)`$ in total. To meet (3) one can instead compute **only the selected threshold** per omitted position as follows.

For a given group and label use a common threshold table on the original group bits and a second unary list representing the guessed slack $`n_i-u_i`$, where $`n_i`$ is the group size. For each omitted position $b$, test whether the sum of the other group bits and this slack reaches $`n_i`$. All individual omissions of this **same fixed threshold** are available by computing prefix and suffix counts once on the concatenated list, followed by one OR over the prefix split per omission. This costs $`O(n_i^2)`$ gates using triangular tables, with $`O(n_i^2)`$ gates also sufficient to encode the slack. Sum over groups and labels. With an absent guard nothing is required of these wires.

**Combination.** For total $a$ and label $c$, AND its availability with every $`T_{a,E}`$, using these rails outside $E$ and raw bits inside. OR these terms over labels and totals, and OR with the guard $`[|z|\ge j]`$. A row of weight $a$ uses its own profile and all its signs are exact. On a column below $j$, every available profile has fewer than $h$ extra units of actual count. Take $E$ to contain exactly the groups with a strict increase. Its test receives exact exterior signs and rejects, whatever the other tests do. Below $`j-h`$ there is no available profile. This proves (3). In particular no ordered coupling is conditioned on an event at zero cost. There is one actual monotone test, including every branch, for each cut.

## Mean implication and physical cap

Fix $`1\le h\le c_0\ell`$ and write $`m=\lceil h\,2^{\gamma\ell/h}\rceil`$. Choose fixed positive $`\gamma,c_0`$ sufficiently small, for example both $`1/4096`$. Then $`\log_2 C\le h\log_2(e(1+m/h))\le(\gamma+4c_0)\ell`$. With up to $P$ partitions, $`S\le P^{7/2}`$ per test, even their sum in (3) is $`o(P^5)`$ per cut. This leaves room for further filters inside the price. For $`h=\Theta(\ell)`$ this uses a large fixed ratio of groups to erasures if the leading constant of $h$ is small. For $`h=\Theta(\sqrt\ell)`$ the ratio is $`2^{\Theta(\sqrt\ell)}`$. The same calculation applies at every intermediate growing scale. The partition with equal group sizes leaves at most $`h\lceil P/m\rceil`$ positions unsigned in any branch.

Take the OR of lower cut answers for the union of covered positives, or AND of upper answers for the union of covered negatives. Each type may use different partitions. On summing over $`1\le j\le P+h`$, even outside the coverage the output counts lie between $`|z|`$ and $`|z|+h`$. A covered positive gets the full bonus and a required negative none. For the two different tests it follows separately that

```math
 D\ge h(\mu(X_0)-t),\qquad D\ge h(\nu(Y_0)-t).
```

As $`D\ge vt`$, either mass at least $`\rho`$ gives

```math
 D\ge\frac{h\rho}{1+h/v}. \qquad (4)
```

This uses the maximum over **all** size-$`P^5`$ positive tests, one cut at a time. A pair violating (1) has *both* masses below $`(1+h/v)W/h`$ for any such coverage. Coverage need only be found separately for each pair of laws. This includes different decoders and partitions for the two laws.

Thus $`h=\Theta(\ell)`$ and mass $`\Omega(1/\sqrt\ell)`$ would give the upper midpoint and constant mass the endpoint by [the all-laws return](../l3-local-orders/orders.md#full-physical-return) at `5c87e834860b77ca2c0d562d780947540e4290c3`. In a universal application of (2) one can also leave all $`P+h`$ cuts in place and select the appropriate one using the original rank flags, without minimax. Compare [WINDOW's smaller-union recurrence](../l3-window/proof.md#combining-smaller-tests) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`. Both methods can end on a union of $h$ groups. The profile label here gives the **whole vector of matched counts at once**, including the individual guesses on the unsigned groups. [The exterior lower test](../l3-coupled-windows/coupled.md) at `7b22b9e74526c4726e687e8ae93ee72601762fbb` limits attempts to use much smaller unsigned sets with that terminal interface. The new condition concerns what the signed exterior can determine about extendible assignments to these large sets.
