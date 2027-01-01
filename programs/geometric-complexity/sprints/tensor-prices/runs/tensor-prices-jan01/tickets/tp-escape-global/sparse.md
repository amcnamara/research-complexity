# Smaller intervals for laws on overlapping masks

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author upper bound in the [interval model](../tp-escape-plane/limits.md#rules-and-statement). Let $`k=3r`$, $`q=k^{1/3}`$ and $`\lambda=\log k`$. Fix $`0\le\eta\lt1`$. Every required input admitting a representing law on

```math
                           m=O(q\lambda^\eta)
```

masks has a cover with both interval count and maximum expanded square list bounded by

```math
 \exp\big(O(q\lambda^{1-e})\big),\qquad e=(1-\eta)/5 .                 \qquad (1)
```

The masks can overlap arbitrarily and their weights can be arbitrarily small. This improves the local cube-root logarithmic rate on these supports even with **individual** soundness. The cover is selected at the intended input and then fixed. Every listed system has a witness there at zero allowance. This result measures the cost of one cover in a family. It does not give a cheaper upper bound on $B$ or on the worst cover over all required inputs.

The main issue is that many large traces could require naming several selected labels each, even if their weights are negligible. The proof splits them by the greatest contribution from a small mandatory set. It thins a union of labels, paying for the choices of that union as well as all mandatory sets. Zero input can use the cover of any one supported law, with zero moments.

## The mandatory set

Take the normalized law $`w_A`$. Work with sufficiently large $k$ and set

```math
 s=\left\lceil q^2/\lambda^{2e}\right\rceil,\qquad
 h=\left\lceil q/\lambda^e\right\rceil,\qquad
 a=1024(1+m/h),\qquad b=\lceil\lambda\rceil .
```

Use $`G(U)=\sum_A w_A g_+(|A\cap U|)`$ from [the deletion calculation](budget.md), where $`g_+(j)=0`$ through two hits and $`g_+(j)=(j-1)(j-2)/2`$ thereafter. Consider one selected word $W$ and put

```math
          C=\max_{U\subseteq W,\ |U|\le h}G(U).
```

Take a maximizing set $`U_0`$. The construction lists all possible such prefixes, so no charge is suppressed by this choice. Write $`t_A=|A\cap W|`$.

## Low weights can be handled together

Take the masks with $`w_A\le C/g_+(h)`$ and let $M$ be their total weight. If $`C=0`$ this subfamily is empty since support weights are positive. Otherwise

```math
                    M\le 8mC/h^2 .
```

For these masks let $`p_i`$ be total weight through label $i$. Set $`S_0=\{i:p_i\gt Cs/(16k)\}`$. Then $`|W\cap S_0|\lt h`$. Indeed if $h$ such labels form a set $U$, we have, using $`j\le2+\sqrt{8g_+(j)}`$ and Cauchy–Schwarz,

```math
 \frac{hCs}{16k}\lt\sum_{i\in U}p_i
    \le 2M+\sqrt{8MG(U)}
    \le C(16m/h^2+8\sqrt m/h).
```

For positive $C$ this is impossible for large $k$. The left coefficient is at least $`1/(16\lambda^{3e})`$, while the right coefficient is bounded by a fixed power of $`\lambda`$ times $`q^{-1/2}`$. At zero the set is empty directly. Outside $`S_0`$ the total weighted number of occurrences in the low-weight masks is at most $`Cs/16`$.

## Remaining masks and their sizes

All remaining masks have $`t_A\lt h`$, since $h$ hits in any one of them would contradict the maximum $C$. Start with $`S=S_0`$. While a remaining mask with $`n_A=|A\setminus S|\gt s/2`$ has

```math
                     |(A\setminus S)\cap W|\le a n_A/s ,
```

add all of that mask to $S$. These added pieces are disjoint at the time of addition, so

```math
                     |W\cap S|\le h+ak/s .                            \qquad (2)
```

At termination use the final $`n_A`$. For the remaining masks with $`n_A\gt s/2`$ we have $`t_A\gt a n_A/s\gt a/2`$. We bound the sum of $`w_A t_A`$ on just these masks.

For integers $`j\ge0`$ put $`d_j=h/2^{j+1}`$. The bin $`d_j\lt t_A\le2d_j`$ with $`m_j`$ masks can be partitioned into at most $`m_j/2^j+1`$ groups of at most $`2^j`$ masks each. In one group the union of their selected labels has size at most $h$. On that very subset of $W$, each mask in the group contributes its entire $`w_A g_+(t_A)`$. Overlap can only help. Hence the group's total of $`w_A t_A`$ is at most $`8C/d_j`$ by $`g_+(t_A)\ge t_A^2/8`$. Every nonempty bin has $`d_j\gt a/4`$, so summing gives

```math
 \sum w_A t_A\le 16Cm/h+64C/a,\qquad
 \sum w_A n_A\le (s/a)(16Cm/h+64C/a)\le Cs/16 .                     \qquad (3)
```

This uses the whole quadratic loss at three and more hits. Just charging the probability of such an event would lose the inverse factor $`1/d_j`$ in each bin.

Combining both weight ranges and putting $`L=[k]\setminus S`$ proves

```math
                 \sum_A w_A(|A\cap L|-s/2)_+\le Cs/8 .                \qquad (4)
```

In (4) every remaining mask with $`n_A\le s/2`$ is free. No assumption about the number of words with the same maximizer or which intervals accept elsewhere has entered.

## One paid list covering all words

The low-weight subfamily is a prefix in increasing weight order. For each prefix there are at most $`k+1`$ possible superlevel sets $`S_0`$. At most $`2^m`$ unions of masks can be added in the growth step. Thus there are at most $`(m+1)(k+1)2^m`$ possibilities for $S$. No order of growth needs to be listed.

For each $S$, let $`d=\lceil h+ak/s\rceil`$. Use a fixed list of subsets $`J\subseteq S`$ of size at most $`\lceil k/b\rceil+d`$ such that every subset of $S$ of size at most $d$ lies in one of them. As in [the sampling argument](counts.md#combining-transferred-identities-with-marginal-groups), $`(k+1)(6b)^d`$ possibilities suffice. List also the at most $`(k+1)^h`$ possible mandatory sets of size at most $h$. For each triple with $`U_0\subseteq J\cup L`$ satisfying (1) of [the deletion calculation](budget.md#one-prefix), include its cover of the interval from $`U_0`$ to $`J\cup L`$. It costs $`k^{O(1+\sqrt s+|J|/s)}`$ per triple.

For the original word $W$, inequality (2) ensures a listed $J$ containing $`W\cap S`$. Thus $`U_0\subseteq W\subseteq J\cup L`$. Inequality (4) verifies the required overflow condition even without the allowance for empty traces. This proves coverage. The construction may equivalently retain just triples for which some word makes these choices. All choices are made at the intended required input. There is no operation depending on a subsequent possibly forbidden input.

Finally

```math
 a=O(\lambda^{\eta+e}),\qquad d=O(q\lambda^{1-2e}),\qquad
 \sqrt s=O(q/\lambda^e),\qquad
 |J|/s=O(q/\lambda^{1-2e}+d/s+1).
```

The sampling cost in the exponent is $`O(d\log(6b))=O(q\lambda^{1-e})`$, since $`e\gt0`$ is fixed. The prefix, union and deletion costs satisfy the same bound. This proves (1). At bounded sizes use the individual word tests with no optional labels.

The [earlier obstructing layer](../tp-escape-plane/limits.md#one-required-input-forces-a-large-optional-set) is consistent with (1). The second moment matrix on its outsiders has positive diagonal and strictly smaller constant positive off-diagonal, hence full rank. Any representing law needs at least the number of outsiders in support. On the other hand [coordinated tests](profile.md) do escape the earlier obstruction on that profile. Neither argument covers arbitrary large supports with many distinct rare coordinates. Even on the sparse domain, listing a separate cover per required string may incur a factor $`2^N`$ for grid length $N$. No economy in choosing the cover is claimed.
