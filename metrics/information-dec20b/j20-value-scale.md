# One adaptive choice can cost unbounded extra bits per site

**VALUE · j20-value-scale · 20 December 2026 · starting `9745a2d41`.** For every integer $`L\ge1`$ there is a finite experiment at one tolerance $`e=7/25`$ with

```math
\boxed{R_{\rm adaptive}-R_{\rm fixed}\gt \frac{3L}{6025}-2.} \qquad (1)
```

The answer alphabet has $`1+2^L+2^{12L}`$ letters. Thus the additive loss can have order the logarithm of that alphabet, the largest possible order since a sampled word can always be sent directly. The analyst needs only the **erasure indicator** of the first letter to choose the second position. Both rates grow at least linearly in $L$.

This changes the scale of the positive gap at [`e5b8ddc8d`](j20-value-adaptive-word.md). It uses a single word, unlike [the two experiments](j20-value-compose.md) at `f0609592d`, and permits every redesign of the representation. The earlier [class erasure lottery](../information-dec20/i20-value-lottery.md) at `c191719ce` concerned arbitrary joint decoding after pair announcement.

## Interface and family

Alice sees an arbitrary word of $n$ states. Bob alone receives independent observations given those states. One fixed-length message is sent before either request. Private coins and shared randomness are unlimited. Bob prepares one word of answers. Read two distinct positions of it, with all other outputs constant. Either fix both positions or choose the second as a function of the first answer. Score worst-input, worst-analyst transcript TV after averaging protocol randomness and observations, compared with the same readings of an independent ideal word. Require limsup error at most $e$, allowing $`nR+o(n)`$ bits. Keep $L$ fixed before this limit. All logs are binary.

A state is a class $G$ and an arbitrary bit string $Z$ of the length in the table. The answer is an erasure or a class and string. The underlying target returns the correct class and entire string with probability $q$ and otherwise an erasure.

| Class | Length | Target reveal $q$ | Fixed code reveal $p$ |
|---|---|---|---|
| Short | $L$ | $`4/5`$ | $`3/5`$ |
| Long | $`12L`$ | $`1/5`$ | $`1/20`$ |

Any observation law depending only on the class is allowed. A concrete informative choice reports the class correctly with probability $`3/4`$ and otherwise reports the other class. Constant observations work too.

For a strictly positive version, independently replace each target letter by a uniform draw from the entire answer alphabet with probability $`\eta=1/10000`$. The proof holds for every $`0\le\eta\le1/10000`$. On any adaptive path at most $`2\eta`$ in TV is lost by comparing the two ideal processes, by coupling until their first disagreement.

## Fixed pairs

Use the independent channel with probabilities $p$ in the last column. The TV distances of the four fixed pairs from the underlying product targets, in class order, are

```math
\begin{pmatrix}
7/25 & 11/50 \\[0pt]
11/50 & 21/80
\end{pmatrix}.
```

These follow by comparing the four combinations of erase and reveal. On every reveal the answer is correct. Applying the same final uniform replacement to the code only contracts fixed-pair TV against the replaced target.

For any prior a local record consisting of the class and either the revealed payload or the erasure costs at most $`1+3L/5`$ bits of conditional mutual information. The class costs at most one bit. Conditional on it the independent reveal coin costs nothing, and the mean transmitted length is $`3L/5`$ in each class. Final noise can be generated locally. By [the fixed-word criterion](j20-value-word.md) at `b15f44e97`, checked at [`a4079ddcb`](j20-check-word.md),

```math
R_{\rm fixed}\le 3L/5+1 . \qquad (2)
```

The mutual information bound uses the coding theorem for advance messages, so no average-length relaxation was made.

## One shared cap constrains two different successes

Use [the adaptive criterion (2)](j20-value-adaptive-word.md#adaptive-word-price) at `e5b8ddc8d`. It was derived by sampling all potential continuation positions together from the precomputed word. At any full-support prior it gives a lottery over one-site channels drawing response maps $F$ independently of the observation $Y$ conditional on the state. Every branch obeys the same cap on $`I(G,Z;F\mid Y)`$. Within a branch, two visits to distinct sites give independent draws conditional on their specified states. The transcript tests are imposed **after** mixing. This last feature allows arbitrary correlations through the branch.

Take class masses $`240/241,1/241`$, with uniform payloads within each. In each branch write $x,y$ for the probabilities of returning the exact class and payload on short and long inputs respectively, averaged within each class. Any wrong answer counts as failure in these probabilities. In that branch,

```math
I(G,Z;F\mid Y)
\ge I(Z;F\mid G,Y)
\ge \frac{240L}{241}\left(x+\frac{y}{20}\right)-1 . \qquad (3)
```

Indeed $Y$ does not reduce payload entropy given the class. Given the map, observation and class, the exact-answer indicator costs at most one bit. On success the payload is known, and on failure its description needs at most its length. This is the elementary recovery bound of [Scarlett and Cevher v3, Theorem 1](https://arxiv.org/pdf/1901.00555v3#page=9).

We now need two demands on the same lottery. Expectations in them average over the branch.

1. Choose two short sites. Test that both letters give their correct payloads with the correct class. Under the underlying target this has probability $`16/25`$. Average the row inequalities over independent uniform payloads. Thus

```math
\mathbb E x^2\ge 16/25-e-2\eta . \qquad (4)
```

2. Choose a short site first. After any nonerasure choose a different short site, and after an erasure choose a long site. Use a predetermined triple of physical positions, with no knowledge of the true payload in the decision rule. Test the disjoint union of two correct short reveals and a first erasure followed by a correct long reveal. The event is allowed to depend on the true states in evaluating row TV. The underlying target gives it probability $`16/25+(1/5)(1/5)=17/25`$. In a branch the average first erasure probability is at most $`1-x`$, even if wrong nonerased answers occur. Using independent uniform states at the three positions gives

```math
\mathbb E\left[x^2+(1-x)y\right]\ge 17/25-e-2\eta . \qquad (5)
```

Only one second answer is ever read. These demands would also follow if the analyst were restricted to deciding from the first erasure flag. Indeed the sampling proof of `e5b8ddc8d` uses the same empirical lottery for every procedure and needs the operational TV bound only on procedures actually tested.

### A scalar certificate

Seven times (4) plus (5) forces

```math
\mathbb E\left[8x^2+(1-x)y\right]\ge 2.92-16\eta\gt 2.91 . \qquad (6)
```

But if $`x+y/20\le .603`$, let $`c=.603-y/20`$. Raising $x$ to $c$ increases the score weakly since the difference is

```math
(c-x)(8(c+x)-y)\ge0 .
```

The resulting score $`8c^2+(1-c)y`$ is convex in $y$ on the unit interval and its endpoint values are $`2.908872`$ and $`2.893472`$. Thus each such branch scores below $`2.91`$. Mixing cannot remove the contradiction with (6).

At least one branch must exceed that normalized budget. By (3),

```math
R_{\rm adaptive}\gt \frac{240}{241}\frac{603}{1000}L-1.
```

Together with (2) this proves (1). Even fixed tests alone force $`R_{\rm fixed}\ge\sqrt{9/25-2\eta}\,L-1`$ by using a pure short prior, (4) and the same payload bound. Pure priors in the fixed formula are obtained by continuity. Thus the additive separation holds with a growing smaller price as well.

## Checks and boundary

[Python](j20-value-scale.py) checks the four fixed distances, the adaptive distance $`3/10`$ of the underlying displayed code, 20,301 rational budget cases, 4,851 wrong-output controls and the exact coefficient difference. [Lean](j20-value-scale.lean) proves the cap inequality over the full feasible region, the perturbed demands' incompatibility with the cap and the gap arithmetic. Project Mathlib at trust zero with warnings as errors prints only `propext`, `Classical.choice` and `Quot.sound`. The information and operational reductions are hand arguments. Independent verification and priority remain open.

For deterministic rows all the error is failure on the prescribed path, and the fixed and adaptive costs coincide. Here even a two-letter support per state before perturbation suffices for unbounded loss. The alphabet grows through the possible payloads across states. The lower bound concerns access to the erasure indicator for choosing a position, with full answers still subject to the TV test. It does not price an analyst who can see only a noisy version of that indicator.
