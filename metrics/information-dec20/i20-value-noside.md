# Unbounded shared choices with no observation and a constant baseline

**VALUE · i20-value-noside · 20 December 2026 · seat 3.** Starting at `8696a7d39`. For every $`m\ge2`$ there is a finite announced-pair problem at TV $`2/5`$ with **both observation and baseline constant** where the optimal price needs at least $m$ shared branches. This lower bound allows arbitrary joint decoding, private randomization, redesign of every channel and arbitrarily small rate and TV slacks. The alternative reports a randomly chosen prefix of the input.

## Criterion and scope

Use [the announced-pair formula (1)](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. One fixed-length message precedes an arbitrary pair of distinct positions. Bob returns the two alternatives and a constant elsewhere. Test TV against independent specified rows after averaging the unlimited shared and private randomness, worst over words and pairs. Logs are binary.

At each full-support prior the formula permits a shared lottery over channels $`P(U\mid X)`$. Every branch pays $`I(X;U)`$ at that prior. Given the branch, use independent records on the two sites, then any joint stochastic decoder. TV is tested on the mixed law in every state pair. The least cap with arbitrarily small slacks equals the wire rate. The support discussed here counts those shared branches.

The [two-class example](i20-value-lottery.md) at `c191719ce` rules out one branch. The [unbounded example](i20-value-branches.md) at `710e73824` used an observation revealing a random fallback. Here nested prefix lengths impose the constraint directly. The proof gives a cap $L$ attainable with $m$ branches at every prior, and rules out fewer branches even slightly above that cap at one prior. It leaves the exact optimum and the support sufficient there open. The slacks in this example shrink with $m$, in keeping with [the fixed-extra-TV question](i20-value-slack-lists.md).

## Prefix lengths and target masses

There are $m$ low labels $`A_i`$, in order of increasing length, followed by $m$ high labels $`B_j`$, in order of **decreasing** length as $j$ increases. The target picks a label independently of the input and reports that label and its true prefix. Use the same letters for the probabilities of the respective labels. The string length is the largest specified length, and every binary string of that length is a state.

Set $`t=1/(10^6m^4)`$. Choose weights and probabilities

```math
\begin{aligned}
\lambda_m&=4/5,\quad \lambda_i=1/(5(m-1))\quad(i\lt m),\\[0pt]
a_i&=\frac{t^{m-i}}{\sum_{j=1}^m t^{m-j}},\quad
D=\sum_i\lambda_i/a_i,\quad b_i=\frac{\lambda_i}{a_iD},\\[0pt]
A_i&=u a_i,\qquad B_i=(1-u)b_i,\qquad p=u(1-u)/D.
\end{aligned}
```

Choose rational parameters satisfying

```math
.7\lt u\lt .8,\quad 0\lt z=u^2+2p-3/5\lt tp/4,\quad
0\lt h\lt .1,\quad p-z/2\lt h(1-h)\lt p. \qquad (1)
```

Indeed $`D\ge1/(5mt)`$ from its first summand. The expression defining $z$ crosses zero strictly increasingly between the stated endpoints. Choose $u$ just above that root, then use continuity of $`h(1-h)`$. In particular $`h\le5mt`$, $`p\le2h`$ and $`z\lt ht`$. We have

```math
A_iB_i=p\lambda_i,\qquad
J=\sum_{i\lt j}A_i B_j
=\sum_j p\lambda_j\sum_{i\lt j}t^{j-i}\le 2pt\le4ht. \qquad (2)
```

The geometric probabilities make this last sum small while every matched pair retains appreciable mass relative to $h$.

Set normalized lengths

```math
d_i=\frac{i-1}{4m},\qquad c_i=d_i+\frac{1-d_i}{h}.
```

Use prefix lengths $`\lfloor Ld_i\rfloor`$ and $`\lfloor Lc_i\rfloor`$ for low and high labels. The first prefix is empty. Choose an integer $`L\gt8m`$ large enough that

```math
Lt\ge \log(2m)+2,\qquad 2^{-tL}\le ht. \qquad (3)
```

The order is strict, and $`(1-h)d_i+hc_i=1`$ for every $i$.

## Upper bound at every prior

Draw branch $i$ with probability $`\lambda_i`$. At each site independently make available the low prefix $`A_i`$ with probability $`1-h`$, otherwise the high prefix $`B_i`$. The record contains the choice and prefix. The choice is independent of the state and expected length is at most $L$ in every branch, so mutual information is at most $L$ at all priors.

On mixed low and high choices report the two available prefixes. In each order the mass $`\lambda_i h(1-h)`$ is below the matched target mass $`p\lambda_i`$. On two low choices in branch $m$ sample the product law of the two target low labels conditional on both being low. Both available prefixes suffice for this. The supply $`\lambda_m(1-h)^2\gt u^2`$ covers the whole low-low target. Use arbitrary outputs in the other cases. The overlap on every state pair is at least

```math
u^2+2h(1-h)\gt3/5
```

by (1).

## Charging arbitrary records to prefix lengths

Use the uniform input prior and any proposed lottery with branch cap $`L+1`$ and mixed TV at most $`2/5+ht`$. Fix a branch. For each actual state and record, take the longest listed prefix of that state whose conditional probability given the record is at least $`2^{-tL}`$. Call its label $F$. The empty prefix ensures existence. This is an analytical variable and need not be known by the decoder.

At each fixed record and level of length $l$ there are at most $`2^{tL}`$ such prefixes. If the state has length $N$, conditioning additionally on that level therefore leaves at most $`2^{tL+N-l}`$ possible states. The entropy chain rule with the level first gives

```math
\mathbb E\,\mathrm{length}(F)\le I(X;U)+tL+\log(2m).
```

This uses direct support counting, related to [Scarlett and Cevher v3, Theorem 2](https://arxiv.org/pdf/1901.00555v3#page=10) for a single approximation relation. Here the level varies with both the true state and the record. Restoring the floor loss, the mean normalized length of $F$ is at most $`1+2t`$ by (3).

Draw independent states at the two sites. Given the branch, their levels are independent with the same law. Even a joint decoder correctly naming a longer prefix than the corresponding $F$ has probability at most $`2^{-tL}`$ per site. Indeed, given both records and the decoder draw, the marginal input posterior is unchanged from its own record. If the proposed prefix has larger posterior probability it cannot be correct and longer than $F$. Otherwise its correctness probability is bounded by the threshold. In what follows discard at most $`2ht`$ mass for these exceptions.

## A score forcing matched levels

Score one on two high labels and on either order of a low $`A_i`$ with a high $`B_j`$ satisfying $`i\ge j`$. All other label pairs score zero. Increasing either prefix length cannot decrease the score. In a fixed branch let $H$ be the probability that $F$ is high, and $`\alpha,\beta`$ its index distributions conditional on low and high respectively. Conditional distributions for null categories may be arbitrary. For independent $`i\sim\alpha,j\sim\beta`$ set

```math
P=\Pr(i\lt j),\qquad Q=\Pr(i\gt j),\qquad M=P+Q.
```

Write $`d_\alpha,d_\beta`$ for the respective means of $`d_i`$. The normalized length bound first gives $`H\le2h\lt .1`$ since every high length before rounding is at least $`3/(4h)`$. More precisely

```math
\frac{H-h}{h}(1-d_\beta)
\le 2t+(1-H)(d_\beta-d_\alpha)
\le 2t+(1-H)\left(\frac{P}{4}-\frac{Q}{4m}\right).
```

The first inequality expands the mean length. The second uses the spread and minimum spacing of the low lengths. Dividing the positive and negative terms using $`3/4\le1-d_\beta\le1`$ gives

```math
H-h\le h(4t+P/3-Q/(5m)).
```

Thus the expected score of the two independent levels satisfies

```math
s=2H-H^2-2H(1-H)P
\le 2h-h^2+8ht-\frac{hM}{5m}. \qquad (4)
```

For $`H\ge h/2`$ use the tangent line of $`2H-H^2`$ at $h$ and $`2H(1-H)\ge .9h`$. The coefficient of $P$ is then at most $`(2/3-.9)h`$, and that of $Q$ is at most $`-1.8h/(5m)`$. For smaller $H$ use $`s\le h`$.

The product target has score $`1-u^2-2J=2/5+2p-z-2J`$. Test the event of scoring one **and** both named strings being correct. Its actual probability must be at least $`2p-z-2J-ht`$ by row TV, including after averaging the uniform inputs. By monotonicity it is at most $`\mathbb E s+2ht`$, where expectation now mixes branches. Thus by (4),

```math
\mathbb E M\le5m\left(h+8t+2J/h+z/h+3t\right)\le100m^2t. \qquad (5)
```

Here $`2h-h^2-2p\le h^2`$ and (1)–(2) give the remaining bounds.

## Why each index needs a branch

Designate one modal index of $`\beta`$ in each branch, breaking ties arbitrarily. If fewer than $m$ branches are used, some index $r$ is never designated. In any branch, the probability of an equal pair of indices away from the designated mode, conditional on a mixed choice, is at most $M$. Indeed each nonmodal or undesignated tied index has $`\beta_i\le1/2`$, so $`\alpha_i\beta_i\le\alpha_i(1-\beta_i)`$ there.

Bound the overlap of the actual and target laws, averaged over uniform inputs, by splitting off these possibilities.

- Outputs of score zero contribute at most their target mass $`u^2+2J`$.
- Correct outputs longer than an available level contribute at most $`2ht`$. Two high available levels contribute at most $`4h^2`$. Mixed available levels with differing indices or an undesignated match contribute at most $`8h\mathbb E M`$ by $`H\le2h`$.
- In the remaining cases a correct output of score one requires a matched mixed choice at the designated index $i$. From $`A_i,B_i`$, shortening the low prefix decreases its index and shortening the high prefix increases its index or makes it low. Therefore the only possible score-one output has exactly the same labels. The total target mass available there across the lottery is at most $`2p(1-\lambda_r)`$.

This is a bound on the overlap with the **mixture**. Equivalently, split a common submeasure by the actual law's conditional probabilities of those cases. The two target-mass bounds use unions of output cells independent of the drawn branch.

Overlap at least $`3/5-ht`$ would require

```math
2p\lambda_r\le z+2J+4h^2+8h\mathbb E M+3ht .
```

After division by $h$, the left side is at least $`1.8/(5m)`$. The right side is at most $`(12+20m+800m^2)t`$ by (1), (2) and (5). This is impossible by the choice of $t$. Thus even the cap $`L+1`$ and TV $`2/5+ht`$ require at least $m$ branches. In particular arbitrarily accurate approximations at the operational price do also.

## Checks and scope

- [Exact rational replay](i20-value-noside.py) via `python3.13 -B metrics/information-dec20/i20-value-noside.py` constructs parameters for $`m=2,3,4,8,16`$, verifies all floor and coverage margins, and checks (4) and the modal estimate on 1,475 pairs of finite index distributions. The code also checks the specified overlap bound. The long words are never enumerated.
- [Lean](i20-value-noside.lean) with project Mathlib and `--trust=0 -DwarningAsError=true` verifies the score implication with the second crossing probability scaled by $`1/m`$, and the modal comparison. Both declarations print only `propext`, `Classical.choice` and `Quot.sound`. The posterior, probability, coverage and final margin arguments are mathematical. Author checks only.

This construction uses large fixed alphabets for each $m$. It does not give a lower bound at fixed extra TV independent of $m$, or on total seed bits in arbitrary block protocols. No priority claim.
