# One hard product of reversed pairs

**RANDOM · [saving](../../../../../../OBLIGATIONS.md) · candidate.** Yes. A small charged price and cheap positive separators on every product of highly reversed pairs suffice for a cheap exact positive circuit. The products can be chosen before any separator circuits. The proof allows arbitrary new gates and reuse.

## The decision

For a nonconstant increasing bit $h$ on $m$ raw inputs take $`s=S_1(h)`$ and $`M=S_0(h)`$ with exact nonuniform binary AND, OR and unary NOT. Count all gates including input negations, with at most one NOT and none respectively. Wires, constants, depth and fan-out are free. Write $`d=m+1`$. On all minimal winners versus maximal losers take any positive tests $`P_i`$ and nonnegative weights $`w_i`$ with

```math
T=\sum_i w_i(s+1+S_0(P_i)),\quad
g(y,z)=\sum_i w_i(P_i(y)-P_i(z))\ge1,\quad
B(y,z)=\sum_i w_i(1-P_i(y))P_i(z).
```

For $`b\ge1`$ let $`R_b`$ be the largest minimum number of positive gates needed to separate the two sides of a nonempty product with $`B\gt bg`$ throughout, or zero if absent. The separator can be any positive circuit on the raw inputs, with no constraint outside those two sets. [Equation (1)](proof.md#claim) gives the following bound with $`A=C_0d^3`$ for an absolute constant $`C_0\ge1`$.

```math
M\le A((1+b)T+R_b).
```

A common sample orders pairs inside cells of small weighted Hamming diameter. A random partition leaves each point safely inside its cell in most of a fixed list of trials. For each binary digit of a local threshold offset, the good winners requiring one and good losers requiring zero are in **different** cells. Their entire product has high reverse weight. One paid separator supplies that digit. On unspecified inputs wrong bits can only help the appropriate inequality at good points. A positive tree, majority and two comparisons per score scale complete the circuit. Its cost includes every off-product extension needed on the full cube.

The [stronger bound (8)](large.md) adds the side-size guarantee from the [supervisor's count argument](https://github.com/amcnamara/research-complexity/blob/f890db8cd9714f7c79017df1e5431133f9b512ce/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/reversals.md) to the price guarantee on a **single** product. If $`M/T`$ grows faster than every polynomial in $m$, for every polynomially bounded $b$ eventually one product with $`B\gt bg`$ throughout has at least $`\lfloor M/(140m)\rfloor`$ points on each side and requires $`\Omega(M/d^3)`$ positive gates. The witnesses can depend on the weights and $b$.

## When the law and the circuit can both change

The [unit price](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#two-prices) $`D_1`$ minimizes $T$. The gap condition on extrema is equivalent to the full one by positivity. The stronger $`D_2`$ asks for $`g-B\ge1`$ and satisfies $`D_2\le M+s+1`$ and $`M\le O(d^3D_2)`$ by the [fixed extra penalty bound](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#why-a-little-extra-penalty-suffices). Hence a polynomial comparison between $`D_2`$ and $`D_1`$ follows for a family if some polynomially competitive unit solution has $`R_b\le\mathrm{poly}(m)D_1`$ at polynomially bounded $b$. Conversely if the comparison holds, every solution has this last property by $`R_b\le M`$. This characterizes the missing step without a universal upper bound on $`R_b`$.

For the OR of three disjoint copies of $h$, consider an input-independent law with at most one NOT per draw, mean size $u$ and success at least $`2/3+\epsilon`$ on every input, $`\epsilon\gt0`$. Use [the reviewed positive cofactor before mixing constants](https://github.com/amcnamara/research-complexity/blob/36d2ad575bac3a57af4e7188251b2aec0bfad6ca/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-three/independent.md#one-restriction-before-seeing-the-input). Its winner-minus-loser gap on one block is at least $`2\epsilon`$ and the cost per draw does not increase. Dividing the probabilities by $`2\epsilon`$ gives the preceding unit solution. Thus for its products

```math
\epsilon M\le A\left((1+b)(s+1+u)/2+\epsilon R_b\right).
```

A cap on draw size can replace $u$ in this direction. This implication alone does not convert a mean-size law into one with a comparable maximum.

## A common product for several prescribed solutions

Fix any finite list of exact one-NOT circuits computing $h$. Put $E$ equal to the sum of their binary gate counts. Call an endpoint common if every opened NOT port is pivotal there, meaning that the two frozen outputs differ. By [the simultaneous substitution argument](https://github.com/amcnamara/research-complexity/blob/20f0e560335bf052d880a734fb076fc9311af39a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pivots.md), the minimum positive price separating the **common extrema** is at least $`M-E`$. Indeed compose the opened continuations around a separator, spending at most $E$ once. At each extremum these continuations are all the identity or at least one is constantly the required label. The new positive output is therefore correct on the full cube. This works also if a side is empty, using a constant.

Fix $`t\ge1`$ unit solutions on these common extrema of prices $`T_1,\ldots,T_t`$, keeping the same charge $`s+1`$. Restrictions of full solutions suffice. Let $`R_*`$ denote the largest separator price of a product within the common extrema on which **each** of the $t$ solutions has $`B\gt bg`$ throughout, with the usual zero convention. Then

```math
M\le E+(1+b)\sum_{i=1}^t A^i T_i + A^t R_* .
\qquad (15)
```

Apply the promise version of (1) first on the common extrema and then to each eligible product in the maximum, in order of solutions. At step $i$ the next solution is still feasible on every surviving product at price $`T_i`$. The maximum residual price after $t$ steps is $`R_*`$. Empty maxima just stop that branch. This proves (15). With $`E\le M/2`$, constant $t$, polynomial $b$ and superpolynomial $`M/\max_i T_i`$, a single hard product is simultaneously pivotal for all the listed sources and highly reversed for all these solutions. For $`t=1`$ the same substitution works with (8) and its additive $`35mk`$ term.

The quantifier over solutions matters. For any single named winner add its minterm with weight $`(\sum_i w_i)/b`$ to a full solution. It rejects all losers and preserves all gaps. At this winner the new $`bg`$ is at least the original total weight, while $B$ does not increase. This destroys eligibility there for a price increase of at most $`(s+1+m)T/(b(s+1))`$. If one can choose a new law after seeing the product, no fixed nonempty product survives all polynomially competitive choices.

## Limits and next decision

[The tag test](tags.md) exhibits a split of the extremal inputs of a tagged extension where a cheap unit solution coexists with one product of separator price equal to the base size $M$, although each fixed pair of opposite tags costs zero gates. Keeping an unbiased character component gives the quantitative obstruction (13) even after adding other tests. Under full redesign, restriction and lift in (14) recover the original base problem. A hard promise alone supplies no total separation.

**Decision for further review.** Check the one-sided decoding and the simultaneous enlargement in (10) first. A distinct next question is whether (15) admits polynomial loss in both $d$ and $t$ when the solutions are prescribed together, even for $`t=m`$. Iteration costs $`A^t`$. Targeting a single winner after seeing the product has a different quantifier. Neither this result nor the tag control settles the unrestricted charged comparison, a polynomial deletion theorem, or an adjacent-budget separation.

[Verification and attribution](checks.md) separate the hand argument, formal lemmas, finite tests and earlier results.
