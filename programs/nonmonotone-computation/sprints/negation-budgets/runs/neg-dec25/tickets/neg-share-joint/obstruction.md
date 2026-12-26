# Joint correctness of two increasing bits can require an extra NOT

**SHARE · reuse · candidate.** The conversion with the same NOT cap fails already at one NOT. The failure persists with any finite number of independent positive fair inputs and even with some loss of success. This is a gate lower bound at a specified NOT cap. With no size bound both increasing outputs have positive circuits.

Use nonuniform DAGs with free wires, input bits, constants and fan-out, charged binary AND and OR, charged unary NOT and unrestricted depth. Both outputs share the entire budget. An external trial selects a circuit independently of the data. An internal circuit is one DAG taking additional independent fair bits as inputs, with no free complements. Success at a datum means that **both** answers are correct on the same draw. It is required separately at every datum.

For the elementary extraction fix $`q\ge1`$, $`b=2^q-1`$ and $`t=3b`$. Let $h$ be any increasing bit on $m$ variables with an exact circuit with at most one NOT of size $s$. Write $`M(h)`$ for its minimum positive size. We construct two increasing bits on $`n=tm`$ variables with the following properties.

* Three equally weighted external circuits with at most $q$ NOTs each attain joint success at least $`2/3`$ and cost $`O(t(s+1)+t^2)`$ each.
* An internal circuit of size $u$ with at most $q$ NOTs attaining joint success at least $`2/3-1/(84t)`$ implies

```math
M(h)\le O\big(m t^2(b+1)^2(u+1)+m^2 t^4(b+1)^4+s+1\big). \qquad (1)
```

Take $`m\ge1`$. Constants in (1) are absolute. The proof even allows independent biased coin wires. The number of coin words does not occur in (1).

The [classical exponential monotone gap of Tardos](https://www.cs.cornell.edu/~eva/Gap.Between.Monotone.NonMonotone.Circuit.Complexity.is.Exponential.pdf) and a weight-interval split give $`M(h)/(s+1)`$ larger than every fixed polynomial in $m$ along a sequence. Thus (1) rules out even $`(n+1)^{O(1)}(s+1)`$ at any fixed $`q\ge1`$. The size argument appears below.

## The pair and its external law

Write $g$ for the input of the NOT. Let $P$ and $C$ be the outputs with the NOT output set to one and zero respectively. These three functions are positive and $`C\le P`$. Then

```math
h=C\lor(P\land\neg g).
```

A positive source can be padded by a redundant NOT. Define $`I=\{P=1,\ C=0\}`$. On $I$ we have $`h=1-g`$. Hence $g$ is constant along comparable pairs of points of $I$, since $h$ and $g$ are both increasing. We may assume both values occur on $I$, since otherwise $h$ equals $P$ or $C$ everywhere and (1) already holds.

Take $t$ private blocks with copies $`P_i,C_i,g_i`$. Put $`J=\sum_i g_i`$, $`A=10`$ and $`B=01`$. Use the following rule, in order.

1. If some $`C_i=1`$, output $11$.
2. Otherwise if some $`P_i=0`$, output $00$.
3. On $`I^t`$ output $A$ for even $J$ and $B$ for odd $J$.

This pair is total and increasing. A point with output $11$ stays there. A point in $`I^t`$ can move up only to $11$ or within $`I^t`$, where every guard stays fixed. The bottom output places no restriction. Notice that $`I^t`$ is used to define the proof, with no input promise for the receiver.

For row $`a\in\{0,1,2\}`$, flip the required color in rule 3 exactly at indices $`j\equiv a\pmod3`$. At each $j$ exactly two rows give the correct pair. Between $j$ and $`j+1`$ a row changes color exactly when neither index is in its error class. Thus each row changes $b$ times. At $`q=1`$ the full interior table is

| Word | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Target | 10 | 01 | 10 | 01 |
| Row 0 | 01 | 01 | 10 | 10 |
| Row 1 | 10 | 10 | 10 | 01 |
| Row 2 | 10 | 01 | 01 | 01 |

Compute all thresholds of $J$ by positive counting. A row has $`b+1=2^q`$ intervals. Bisect them with threshold comparisons at their boundaries. At each depth there is one active node. OR the split tests gated by the respective node flags, complement this **one** signal, and use it and its complement to send each active flag to its chosen child. The root flag is one. At the leaves OR the appropriate flags for each color. For each bit output the OR of all $C_i$ with the conjunction of all $P_i$ and that bit. This implements all three rules with the asserted gate count. Only the $q$ shared bisection NOTs are used.

## Positive tests of a proposed receiver

Let $`p=2/3-\sigma`$ be a guaranteed joint success, with $`0\le\sigma\le1/(84t)`$. We use the same circuit on all data and all coin words. Let $r$ be its integer word of NOT inputs in topological order, earlier bits more significant and padded on the left by zeros. Then $`0\le r\le b`$. Write $a,c$ for its first and second answer bits.

For either answer $z$, each cut of $`2r+z`$ is positive **jointly** in data and coins, at size $`O(u+1)`$. For the cut at $`2k`$ or $`2k+1`$ freeze the NOT outputs at the complements of the respective proposed bits of $k$. Start with one for the even cut or the frozen output for the odd cut. Sweep backwards, ANDing with the frozen gate input at a proposed one, ORing at a proposed zero. The earliest disagreement in forward order is evaluated correctly and decides the comparison. Earlier agreements pass its decision along. Constant padding positions simplify away. This is [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8).

In particular the $`b+1`$ odd cuts sum to $`r+z`$, and the first is $`[r\ge1]\lor z`$. For fixed data each of

```math
X=\{r=0,\ a=0\},\qquad Y=\{r=0,\ c=0\} \qquad (2)
```

is downward closed in the coin cube. This simultaneous order property is where an arbitrary list of frozen rows differs.

## Replacing one block at a time

Let $`\nu_+,\nu_-`$ be arbitrary laws supported on the yes and no parts of $I$. Let $`\delta`$ be the largest excess of acceptance under $`\nu_+`$ over acceptance under $`\nu_-`$ among positive tests on one block of size at most $`K=O(u+1)`$. Fix the absolute constant in $K$ large enough to include any one restricted cut above. Constants give $`\delta\ge0`$.

Under law $`\mu_j`$ use independent blocks, the first $j$ from $`\nu_-`$ and the rest from $`\nu_+`$. The target is the color at $`J=j`$. This sequence of laws need not be coupled by increasing data. Every positive cut above drops in expectation by at most $`\delta`$ from $`\mu_j`$ to $`\mu_{j+1}`$. Indeed fix the coins and the other blocks. The resulting test on the changed block has size at most $K$. Now average.

Let $`U_j`$ be the expected $r$ under $`\mu_j`$ and the independent coins. Set

```math
\kappa=(b+1)\delta,\qquad \lambda=2\sigma+\kappa,\qquad E=t\lambda .
```

At each transition use $z$ equal to the bit supposed to go from one to zero. Its first expectation is at least $p$, its second at most $`1-p`$. Summing the odd cuts gives

```math
U_{j+1}-U_j\ge 2p-1-\kappa=1/3-\lambda.
```

At $`j=1`$ keep the excess in the first expectation as well. For fixed data in $`\mu_1`$ let $`V=\Pr[c=1]-p`$, where the probability now concerns just the coins. Write a bar for the average over $`\mu_1`$. Since the target there is $B$, we have $`V\ge0`$, and the step from one to two gains an additional $`\bar V`$. Summing the $`t-1`$ steps **starting at one** and using $`U_t\le b=t/3`$ yields

```math
U_1+\bar V\le 1/3+(t-1)\lambda . \qquad (3)
```

For the step from zero to one use just the first odd cut for $a$. Its expectation at zero is at least $p$. Thus at one it is at least $`p-\delta`$. For fixed data in $`\mu_1`$ put

```math
x=\Pr[X],\quad y=\Pr[Y],\quad w=\Pr[r=0,\ a=1],
\quad D=1-p-w.
```

We have $`D\ge0`$. The first odd cut is the disjoint union of $`r\ge1`$ with the event counted by $w$. Therefore $`\bar w\ge p-\delta-U_1`$. Also $`\bar x\ge p-U_1`$, since a correct answer has $`a=0`$. By (3),

```math
\begin{aligned}
\bar D+\bar V &\le 1-2p+\delta+U_1+\bar V
 \le 2\sigma+\delta+(t-1)\lambda \le E,\\[0pt]
\bar x &\ge 1/3-\sigma-(t-1)\lambda\ge 1/3-E . \qquad (4)
\end{aligned}
```

## Correlation on the same coin word

All the following inequalities hold **at a fixed datum** of $`\mu_1`$. By joint correctness the probability of $11$ is at most $V$, since it contributes to the second marginal but not to the correct word $01$. Hence $`y\ge w-V\ge1/3-D-V`$. Also $`\Pr[X\cap Y]\le D`$, because this intersection and the event counted by $w$ are disjoint errors.

The [Harris inequality for downsets](https://www.math.ncu.edu.tw/~hgyeh/courses%2820060921%29%28probability_methods%29/lecture_notes/Lecture9/Lecture9.pdf#page=4) gives $`xy\le\Pr[X\cap Y]`$. To see this, condition on the last coin and apply induction to the two slices. The mean of the products of the slice probabilities dominates the product of their means, since both differences between the zero and one slices are nonnegative. This also proves the assertion for independent biased coins and for zero coins.

Thus $`x/3\le xy+x(D+V)\le2(D+V)`$. Average **after** this step. The data law itself need have no positive association. Equation (4) gives

```math
1/3-E\le \bar x\le 6E,\qquad
t\big(2\sigma+(b+1)\delta\big)\ge 1/21 . \qquad (5)
```

Consequently $`\delta\ge 1/(42t(b+1))`$ at the claimed success, and at $`2/3`$ the lower bound doubles. This argument uses no denominator restriction. The obstruction is present at fixed distance from the exact success threshold.

## From distributional separation to gate cost

Equation (5) applies to every pair of laws on the two classes in $I$. Write $`\eta=1/(42t(b+1))`$. For a positive test $Q$ and a yes/no pair $`(v,w)`$ the payoff is $`Q(v)-Q(w)`$. Any mixed choice of pairs affects the expected payoff only through its two marginals. Finite minimax therefore gives a distribution of positive tests of size at most $K$ whose minimum acceptance on yes points of $I$ exceeds its maximum acceptance on no points of $I$ by at least $`\eta`$.

Take $`O(m/\eta^2)`$ independent tests and choose a fixed list whose empirical means are all within $`\eta/3`$ of their expectations on $I$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound over at most $`2^m`$ points suffice. A positive count at the midpoint of the original gap separates the classes. Call the resulting circuit $L$. Now $`C\lor(P\land L)`$ computes $h$ everywhere. Computing the count by a quadratic table proves (1).

## Why this disproves the proposed size bound

Take the established [Tardos exponential separation](https://www.cs.cornell.edu/~eva/Gap.Between.Monotone.NonMonotone.Circuit.Complexity.is.Exponential.pdf) on $m$ bits, in the weak form of an increasing bit of polynomial ordinary size and positive size at least $`2^{m^\alpha}`$ for an absolute $`\alpha\gt0`$ along unbounded lengths. Bisect its $`m+1`$ weight levels until singletons. For each interval take the original function on it, zero below it and one above it. These clips are increasing. At one weight $j$ each negative input literal can be supplied by testing for at least $j$ ones among the other positions. Use dual gates in the ordinary circuit and clip the result to that layer. All singleton clips thus have polynomial positive size.

Start at the root and always follow a child of larger positive size. Add the same sufficiently large polynomial in $m$ to every cost to cover thresholds and constants. The product of parent-to-chosen-child cost ratios on this path is at least $`2^{\Omega(m^\alpha)}`$. There are $`O(\log m)`$ splits. At one, the ratio is at least $`2^{\Omega(m^\alpha/\log m)}`$. The parent clip $h$ has an exact one-NOT implementation of size at most a constant times the charged child cost. Use the upper child OR the conjunction of the lower child with the negation of the threshold for reaching the upper interval. This is the weight split of [Fathi, Theorem 30](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21).

For each fixed $`q\ge1`$ the pair above now has external gate cap $S$ of order the charged child cost. From (1) any internal gate count at the same NOT cap even with the indicated error relaxation satisfies

```math
u+1\ \ge\ S\,2^{\Omega_q(n^\alpha/\log n)} . \qquad (6)
```

This disproves a universal polynomial-in-length factor times linear size. The supplied size can be superpolynomial in the input length. A lower bound against every polynomial in the supplied size is a separate question.
