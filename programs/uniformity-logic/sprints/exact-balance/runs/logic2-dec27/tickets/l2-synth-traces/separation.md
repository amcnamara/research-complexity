# Spread-out rare flips separate trace control from upper covers

SYNTH · Decision · [Sampling implication](entropy.md) · [Omission bound](Omissions.lean) · [Triple law](Gate.lean) · [Exact counts](separation.py)

## Separation

One fixed deterministic CLOCK table satisfies both hypotheses of [the trace criterion](entropy.md#answer-and-quantifiers) on all large dyadic blocks. Every ordinary fraction is exactly half. Yet it fails the [earlier comparison](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#statement) for **every** fixed ceiling $`h\lt 2/3`$, every fixed VC dimension bound and every fixed finite power allowance.

The comparison sets below may be arbitrary subsets of the common word space, even using every ignored suffix bit and a different rule for each length. We give quantitative bounds even for ceilings up to any fixed $`h\lt 1`$. The analysis concerns the specified prefix events. These tables are easy to decide directly. Nothing here restricts recoding the experiment or using the earlier [paired method](https://github.com/amcnamara/research-complexity/blob/afba209f14d34a4470d1edfdfe2fda84f840193c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-groups/pairs.md#exact-target).

## One fixed table

Write $`N=2^J`$ and $`I_N=[N,2N)\cap\mathbb Z`$. Index groups by $`g=r\bmod J`$ at lengths $`r\in I_N`$. Put

```math
s=\min\{i\ge0:4^i\ge J\},\qquad u=2^s,\qquad p=1/u,\qquad t=Jp .
```

Here $p$ denotes the flip probability. Thus $`\sqrt J\le u\lt 2\sqrt J`$, $t$ tends to infinity and $`Jp^2\le1`$.

On a uniform word in $`U_N=\{0,1\}^{2N}`$ use a common fair bit $C$, then $J$ disjoint windows of $s$ bits each. Put $`E_g=1`$ when window $g$ consists entirely of zeros and put $`E_g=0`$ otherwise. The variables $`E_g`$ are independent with probability $p$ of one, and independent of $C$. At each ordinary length compute

```math
X_g=C\oplus E_g .
```

Accept when $`X_g=1`$. The rule gives $`X_g=C`$ when $`E_g=0`$ and $`X_g=1-C`$ when $`E_g=1`$. All windows are inside the first $N$ positions. Each ordinary event $`A_g=\{X_g=1\}`$ has measure half. We write $`A_r`$ for the event at a length when indexing by lengths.

Use four exceptions per block. At $N$ reject always and at $`N+1`$ accept always. At $`r=N+2`$ accept when the input is lexicographically smaller than the first $r$ bits of $`0101\ldots`$. At $`r=N+3`$ accept when it is at most the first $r$ bits of $`1010\ldots`$. Their fractions are respectively $`\lfloor 2^r/3\rfloor/2^r`$ and $`\lceil 2^{r+1}/3\rceil/2^r`$ at the corresponding lengths. Thus both extremes and both near-endpoint promises occur on every large block. Deleting these lengths leaves at least $`\lfloor N/J\rfloor-4`$ copies of each group.

**Implementation.** Reject at zero, at $`J\lt 4`$ or if the input format would not fit. Compute $r$ in binary by halving unary tallies at geometric total cost, then compute $J$, the digit offsets, exception comparisons and group index in polynomial work in $J$. The alternation tests take one scan. Reading and storing the required prefix and checking a window take linear work. There is a fixed effective bound $`K(r+1)`$ for all inputs. [Paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) gives a single deterministic table through the original inclusive $`H_0(r)`$ deadline. The finite description is fixed across all blocks. The second table below uses the same schedule.

## Checking both trace hypotheses

Every ordinary pattern is a vector on $J$ groups, repeated over the lengths. All $`2^J=N`$ vectors occur with positive probability. Thus there are exactly $N$ ordinary patterns. The ordinary VC dimension is $`\lfloor\log_2 J\rfloor`$ since there are $J$ sets and we can prescribe the $J$ columns on any chosen number of sample rows by choosing the words. To shatter $d$ points use all $`2^d`$ columns when $`2^d\le J`$.

On $m$ independent words the common bits give a single base vector. Traces with zero or one flip relative to that vector give at most $`1+m`$ possibilities. Count every column with more flips in full. A union bound on pairs of positions in a column gives, **uniformly in** $J$,

```math
\mathbb E T_m\le 1+m+J\binom m2p^2\le 1+m+\binom m2.
\qquad (1)
```

Taking logs using concavity proves the required vanishing rate. This calculation does not require independence between groups. The [common procedure](entropy.md#charging-the-common-computation) therefore works, with even one walk increment between successive observations sufficient for pattern transfer at these tables.

## Quantitative obstruction for arbitrary upper sets

Take a number $`h\in[0,1)`$, integer $`a\ge1`$ and any family $`(B_r)`$ of sets with $`\mu(B_r)\le h`$, where $`\mu`$ is uniform on the common word. Let $d$ bound their VC dimension. Write

```math
Q_a=\sum_{r\in I_N}\mu(A_r\setminus B_r)^a .
```

All lower bounds already hold using only ordinary terms. For $`h\lt 1/2`$ each ordinary term is at least $`(1/2-h)^a`$. For $`1/2\le h\lt 1`$ we show that if $`2^d=o(t)`$ then

```math
Q_a\ \ge\ Np^a(1-h-o(1))^a .
\qquad (2)
```

The leading constant is sharp. In particular $`Np^a\ge 2^J/(2\sqrt J)^a`$ grows without bound at every fixed exponent. The bound withstands discarding any other fixed number of lengths. It also suffices against a fixed real exponent by rounding it up, since the errors are at most one.

### Select representatives, then consider all omissions

For each group choose an ordinary representative with smallest outside error. Write $`B_g^*`$ for that comparison set, $`e_g=\mu(A_g\setminus B_g^*)`$ and

```math
H(x)=\{g:X_g(x)=1\},\quad
M(x)=\{g:x\notin B_g^*\},\quad
\mathcal M=\{M(x):x\in U_N\}.
```

Averaging over the same word gives

```math
\mathbb E|M(x)|\ge(1-h)J,\qquad
\mathbb E|H(x)\cap M(x)|=\sum_g e_g .
\qquad (3)
```

No independence between $`H(x)`$ and $`M(x)`$ is assumed. The family $`\mathcal M`$ is the complement of the dual class of the $J$ representatives. Its VC dimension $v$ is less than $`2^{d+1}`$ by [Assouad, Proposition 2.12](https://www.numdam.org/item/10.5802/aif.938.pdf#page=15), also [checked for indexed families](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/Signatures.lean). Complementing every pattern preserves shattering.

For fixed $d$, a quick test already shows the obstruction. There are only polynomially many possible omitted lists in $J$ by Sauer–Shelah. Conditional on the common bit, the hits are independent with parameter at least $p$. For fixed $`\delta\gt 0`$ a specified list of size at least $`\delta J`$ avoids all hits with probability at most $`\exp(-\delta t)`$. With probability tending to one no large omitted list can avoid them all. This addresses arbitrary choices of the upper sets. The next bound controls the **number** missed and permits growing dimension.

### Sample from the hits only for the proof

Choose $`L=\lfloor t-t^{3/4}\rfloor`$ on sufficiently large blocks so that $`L\ge1`$. If $`|H|\ge L`$, draw $S$ uniformly among the $L$-subsets of $H$. Otherwise use an independent uniform $L$-subset of all $J$ groups. This auxiliary draw belongs only to the analysis of covers. The deciding procedure never samples from an unknown set.

The conditional hit law given $C$ is invariant under all group permutations, with independent hit probabilities either $p$ or $`1-p`$. Thus $S$ is unconditionally uniform among $L$-subsets. The probability of fallback is at most $`t^{-1/2}`$. Indeed both conditional counts stochastically dominate a binomial with parameters $`J,p`$, whose mean is $t$ and variance is at most $t$. Apply Chebyshev at distance $`t^{3/4}`$. Also $`L/t\to1`$ and $`L^2\le t^2\le J`$.

Let the simultaneous discrepancy be

```math
D(S)=\max_{M\in\mathcal M}\left|\frac{|M|}{J}-\frac{|S\cap M|}{L}\right|.
```

An ordered sample of $L$ independent uniform groups is distinct with probability at least $`1-\binom L2/J\ge1/2`$. Conditional on distinctness it has the law of $S$ in uniform order. Since the discrepancy is nonnegative, its expectation on $S$ is at most twice that under independent sampling. Apply [the finite bound (2)](entropy.md#independent-samples) on the **group domain**, using the trace bound there for dimension $v$. With $`\phi(z)=z(1-\log z)`$ for $`0\lt z\le1`$ and $`\phi(0)=0`$ this gives

```math
\mathbb E D(S)\le4\sqrt{2\left(\frac{\log 2}{L}
+\phi\left(\min(1,v/L)\right)\right)}.
\qquad (4)
```

When $`2^d=o(t)`$ the right side tends to zero. The use of all sets in $`\mathcal M`$ is essential. The actual omitted list may depend on the entire word. Pointwise,

```math
|H(x)\cap M(x)|\ge
L\left(\frac{|M(x)|}{J}-D(S)-{\bf1}_{\{S\not\subseteq H(x)\}}\right).
\qquad (5)
```

When $`S\subseteq H(x)`$ this is the definition of discrepancy followed by inclusion. Otherwise the right side is nonpositive. [Omissions.lean](Omissions.lean) proves (5) and its weighted sum for arbitrary dependent choices of the row, hit set and omitted list, given the simultaneous bound. From (3)–(5),

```math
\sum_g e_g\ge L(1-h-\mathbb E D(S)-t^{-1/2}).
\qquad (6)
```

It follows that the average $`e_g`$ is at least $`p(1-h-o(1))`$. Repetitions and convexity give

```math
Q_a\ge(\lfloor N/J\rfloor-4)\sum_g e_g^a
\ge(\lfloor N/J\rfloor-4)J\left(J^{-1}\sum_g e_g\right)^a,
```

proving (2) since the prefactor is $`N-O(J)`$. In particular the ability to change the comparison set at each repeated length is already allowed.

### Sharp leading cost and dimension

For $`h\ge1/2`$ use the same comparison set everywhere. Include the entire event $`C=1`$, then on $`C=0`$ include a fraction $`\lfloor 2^s(2h-1)\rfloor/2^s`$ selected by $s$ fresh unused prefix bits, independent of the windows. This includes total measure $`h-O(p)`$ and never exceeds $h$. Each ordinary outside error is $`p(1-h+O(p))`$. The contribution of all four exceptions is at most four. Thus among families of dimension bounded by any $d$ with $`2^d=o(t)`$ the minimum is

```math
\min Q_a=\big((1-h)^a+o(1)\big)Np^a .
\qquad (7)
```

For $`1/2\lt h\lt 1`$ one can also determine how much dimension is necessary to make $`Q_a`$ bounded. If $`2^d\le c_h t`$ for sufficiently small fixed $`c_h\gt 0`$, (4) is eventually below $`(1-h)/2`$ since $`v\lt 2^{d+1}`$ and $`L/t\to1`$. Then (6) still forces divergence. Conversely put the $J$ groups into batches of size at most $`\lfloor(2h-1)/p\rfloor`$. Make each ordinary comparison set the union of the events in its batch, using the same union on all copies. A batch of size $b$ has union measure

```math
1-\tfrac12\big((1-p)^b+p^b\big)\le\tfrac12+bp/2\le h .
```

Every ordinary set is contained. Assign any one batch union to the exceptions. There are $`O_h(Jp)`$ distinct sets, so dimension is at most $`\log_2(Jp)+O_h(1)`$. Together these bounds locate the minimum dimension for bounded total cost up to an additive constant at

```math
\log_2(Jp)+O_h(1)=\tfrac12\log_2 J+O_h(1).
\qquad (8)
```

Here the upper construction has $`Q_a\le4`$. The lower obstruction is for any fixed finite allowance. The batch upper bound uses strict slack above half.

## A common gate with identical triple laws

For the companion table, open a gate of probability $`w=4p(1-p)`$ independently of $C$. This is implemented by interpreting $2s$ gate bits as an integer and comparing it with $`4(u-1)`$. When closed all groups return $C$. When open each group returns its own fresh fair bit. Use $`1+2s+J`$ leading bits, the same length rule and the same four exceptions.

All $`2^J`$ patterns are again possible. Each ordinary fraction is half and the VC dimension is identical. On $m$ independent words with no gate opening there is just one trace. Since each opening probability is $w$, the expected log trace count divided by $m$ is at most $`mw\log 2`$, tending to zero for every fixed $m$ as $J$ grows. The set consisting of the open gate together with $`C=1`$ covers every group and has measure $`1/2+w/2`$. Every fixed ceiling strictly above half eventually permits this **single** comparison set with zero ordinary cost.

Moreover the two tables agree in law on every choice of up to three groups on a uniform word. For three distinct groups the probability of a specified constant triple in the first table is $`((1-p)^3+p^3)/2=(1-w)/2+w/8`$. For a specified mixed triple it is $`(p(1-p)^2+(1-p)p^2)/2=w/8`$. These are exactly the probabilities in the gated table. Marginalization and repetition give the rest. At four distinct groups the product of the four signs $`(-1)^{X_g}`$ has expectation $`(1-2p)^4`$ versus $`1-w=(1-2p)^2`$, different for $`0\lt p\lt 1/2`$. See [Gate.lean](Gate.lean). The agreement concerns ordinary group coordinates on a uniform word. It makes no claim of identical joint laws with the exceptional events or across a dependent walk.

Thus neither the ordinary dimension, number of joint patterns nor triple probabilities distinguish the two covering behaviors. Both tables meet the new sufficient condition. The first table also has an easy complementary transformation obtained by flipping $C$. The strict gain proved here is over the stated **upper comparison on the original events**.
