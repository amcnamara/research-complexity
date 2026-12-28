# A threshold on a short walk for arbitrary half sets

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Count arithmetic](Count.lean) · candidate

**Population lemma.** Let $`N=2^n`$ and $`I_N=[N,2N)\cap\mathbb Z`$. At each $`r\in I_N`$ take any set $`A_r`$ of binary words of length $r$, with fraction $`p_r=|A_r|/2^r`$. Fix $`1/2\le\theta\lt2/3`$. From the same $`4N`$ seed bits generate $`T=O_\theta(\log N)`$ words of length $`2N`$. Use their prefixes of the requested length, including all repeated indices. There is a single integer threshold test at each length with the following bounds over all seeds for all large $N$.

* If $`p_r\le\theta`$, the probability of passing is at most $`1/(12N)`$.
* If $`p_r\ge2/3`$, the probability of failing is at most $`1/(12N)`$.

Consequently, in **any group of lengths**, the event that some member passes has probability at most $`1/12`$ when every member has fraction at most $\theta$, and at least $`11/12`$ when some member has fraction at least $`2/3`$. In the first case sum over at most $N$ events. In the second keep just one member. This needs no common structure among the $`A_r`$ and no independence between different lengths. Sets may even be unrelated exact halves.

## The seed and the increments

Use [SYNTH's window increments](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) with **two independent increments between successive observations**. The earlier power calculation gives an additive comparison for an intersection at fixed trial count. The need here is a count threshold at growing trial count with error small enough to sum over the entire block.

Choose a rational $u$ with $`\theta\le u\lt2/3`$. Put $`\Delta=(2/3-u)/2`$, $`\tau=u+\Delta`$. Take $`T=cn`$ with fixed integer $`c\ge16/\Delta^2`$. Pass if at least $`\lceil\tau T\rceil`$ indices have their prefixes in $`A_r`$. Only $u,c$ need to be hardwired. Set

```math
 B=2^{\lceil\log_2(8T)\rceil},\qquad
 M=2N/B,\qquad H=M/B . \qquad (1)
```

Eventually $`B^2\le2N`$, so $M,H$ are integer powers of two. Start with an independent uniform word of length $`2N`$. For each increment independently read a uniform $`2M`$-bit string $Y$ and a uniform stride $`h\in[0,H)`$ from disjoint seed fields. Concatenate the $B$ windows of length $M$ starting at offsets $`jh`$ for $`0\le j\lt B`$. They fit since $`(B-1)h\lt M`$. Add this increment bitwise modulo two. Take the initial observation and then one after every **pair** of increments. The total seed length satisfies

```math
 2N+2(T-1)(2M+\log_2 H)\le 2N+6TM\le4N. \qquad (2)
```

Unused bits are ignored. The marginal at every observation is uniform. No independent full word per trial is requested.

## A count bound under dependence

For a nonzero parity mask let $`P_j(z)`$ be the binary polynomials of its consecutive chunks, exponents given by the positions within each chunk. For a fixed stride the parity on the increment is a linear form on $Y$ with coefficient polynomial $`\sum_j P_j(z)z^{jh}`$. A nonzero linear form has zero mean sign by pairing. The polynomial $`\sum_j P_j(z)X^j`$ in $X$ is nonzero over the integral domain $`\mathbb F_2[z]`$ and has degree at most $`B-1`$. Its distinct possible roots $`X=z^h`$ number at most $`B-1`$. Therefore every nonconstant parity sign has absolute mean at most

```math
 \lambda=(B-1)/H=(B-1)B^2/(2N). \qquad (3)
```

Let $P$ act on functions of the full word by taking the mean after one increment, and let $J$ take uniform mean. Under the uniform inner product the parity signs are an orthonormal basis, by pairing and their number. Each is an eigenvector of $P$ with eigenvalue its mean sign on an increment. The two fresh increments thus give $`P^2`$ with all nonconstant eigenvalues at most $`\lambda^2`$ in magnitude. For functions $f,g$ taking values in $`[0,1]`$,

```math
 |\langle f,(P^2-J)g\rangle|\le\lambda^2 . \qquad (4)
```

Indeed the two coefficient vectors each have squared norm at most one by Parseval. Apply $`2|ab|\le a^2+b^2`$ termwise off the constant mode. The two strides and the two strings must be fresh. Repeating the very same increment twice would cancel it.

Fix $r$ and write $`p=p_r`$. Let $`a_t(k)`$ be the mass of exactly $k$ successes through $t$ observations and $`c_t(k)`$ the mass of this event together with success on observation $`t+1`$. Use every integer $k$ with impossible masses zero. For $`t\ge1`$ take $f$ in (4) to be the conditional probability of count $k$ given the word at observation $t$. Let $g$ be the accepted-prefix indicator. The future increments are independent of the full past and the current word is uniform. Thus $`c_t(k)=\langle f,P^2g\rangle`$, $`a_t(k)=\mathbb E f`$ and $`p=\mathbb E g`$. At $`t=0`$ the next success has probability $p$ and the initial count is zero. Hence

```math
 |c_t(k)-p a_t(k)|\le\lambda^2,\qquad
 a_{t+1}(k)=a_t(k)-c_t(k)+c_t(k-1). \qquad (5)
```

The independent binomial masses $`b_t(k)`$ obey the same recurrence with $`c_t(k)`$ replaced by $`p b_t(k)`$ and the same initial law. The maximum point error grows by at most $`2\lambda^2`$ per step, since the previous two errors enter with weights $`1-p,p`$. For every subset of counts, including either threshold tail, the absolute probability difference is bounded by

```math
 2T(T+1)\lambda^2=O(T^8/N^2)=o(1/N). \qquad (6)
```

[Count.lean](Count.lean) checks (2), the coefficient bound in (4), the count and event estimates from (5), and the union over candidates.

## Threshold and generation cost

For independent trials a wrong threshold outcome at either specified end requires deviation at least $`\Delta T`$ in one direction. This includes equality at $u$ and $`2/3`$. For an elementary bound let $Z$ be either sign of a centered Bernoulli variable. For $`0\le v\le1`$, $`\mathbb E e^{v Z}\le1+v^2\le e^{v^2}`$, using $`|Z|\le1`$, zero mean and $`\sum_{j\ge2}1/j!\lt1`$. Independence, Markov's inequality and $`v=\Delta/2`$ bound either specified error by $`\exp(-T\Delta^2/4)\le e^{-4n}\le N^{-4}`$. Adding (6) proves the lemma. No tail assertion for independent samples was applied directly to the dependent walk.

A fixed multitape routine computes (1), the threshold by integer ceiling, and each offset on counters of $`O(\log N)`$ bits. It can scan the whole $Y$ anew for each window. Each increment then costs $`O(BM)`$ letters traversed plus the same order of counter operations. The current full word is updated by a sequential pass. Each requested prefix can be copied and reset in $`O(N)`$ letter operations. In total this takes $`N(\log N)^{O(1)}`$ ticks, excluding the actual tests of $`A_r`$. Variable widths need no separate tape or state per length. If the required powers or the seed do not fit on an early block use a dummy answer. All probability statements refer to the finite population of seeds of the new table. The outer procedure is deterministic.

**Optional common threshold.** One can cover every fixed $`\theta\lt2/3`$ with one rule and an onset depending on $\theta$. For $`n\ge12`$ use $`u=2/3-2/n`$, $`\tau=2/3-1/n`$ and $`T=16n^3`$. Eventually $`u\ge\theta`$. Equations (1)–(6) still apply, since $T$ is polylogarithmic and $`T\Delta^2/4=4n`$. This variant uses more trials. The fixed-threshold theorem above needs only logarithmically many.
