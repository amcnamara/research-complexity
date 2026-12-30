# Two-sided selection at bounded error for correlation

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

**Result.** There is one list of unit-bounded prices and one list of correlation vertices, each of size $`2^{n-O(\log n)}`$, with the following property. For **any** identity $`C_n+Q=R`$ and any polynomial size positive lift, every sufficiently dense product of two sublists needs a large mixed space. The sublists, negative optimizers, preimages and space may all be chosen after seeing the lift. With fixed total absolute error the density threshold is exponentially small and the dimension bound is $`\Omega(n/\log n)`$. In particular even an overlapping cover by low-dimensional rectangular rules needs exponentially many rules. Neither a partition nor normalized coverage is needed.

Here is a quantitative version. Take $`N=4\lfloor n/4\rfloor`$, $t=N/4$ and $`\mathcal H=\binom{[N]}{N/2}`$. For $`A\in\mathcal H`$ define $`u_i=1_{i\in A}-1/2`$ on $[N]$. Take the price $`w_A`$ whose value on the binary correlation generator $p(x)$ is

```math
-\left(\sum_{i=1}^N u_i x_i\right)^2.
```

The coefficients are $-1/4$ on these singles, $`-2u_i u_j`$ on their distinct products and zero elsewhere. The support is zero and every zero of the form is kept. Column $`B\in\mathcal H`$ uses $p(B)$, with the other bits zero. The slack is $`(|A\cap B|-t)^2`$. Complementary row labels give the same price. We count labels, allow distinct choices at repeated prices and preserve all ties.

Use a lift with $m$ inequalities, free equations, affine projection $`\pi`$ and possibly unbounded fibers. On $`E=\mathcal A\times\mathcal B\subseteq\mathcal H^2`$ choose one $`q_A\in Q`$ per retained row and one $`z_{AB}`$ in the lift per retained cell, usable against **all** retained prices. Allow

```math
h_Q(w_A)-w_A\cdot q_A\le\eta,\qquad
\left|w_H\cdot(\pi z_{AB}-p(B)-q_A)\right|\le\epsilon
\quad(H,A\in\mathcal A,\ B\in\mathcal B).
```

This includes projected error at most $`\epsilon`$ in sum norm. Let $g$ be the dimension of the span of all alternating four-corner sums of $z$. Take integers

```math
d=\max\{1,\lceil\sqrt{32(\eta+13\epsilon)}\rceil\},\qquad
l=\left\lfloor\frac{N}{32d}\right\rfloor,\qquad
\rho=\frac{|E|}{|\mathcal H|^2}.
```

There are absolute constants $`c,c'\gt0`$ such that, for sufficiently large $l$,

```math
\rho\ge e^{-cl}\quad\Longrightarrow\quad
1+\sum_{s=1}^{g+1}\binom ms+\sum_{s=1}^{g}10^s\binom ms
\ \ge\ e^{c'l}. \qquad (1)
```

Out-of-range binomials vanish. Thus $`(1+g)\log(m+2)=\Omega(l)`$. For $m$ polynomial and $`l/\log n\to\infty`$ this gives $`g=\Omega(l/\log n)`$. If every rule violates the size conclusion, their rectangles have total area below full coverage unless there are more than $`e^{cl}`$ of them. A fixed graph with separate preprocessing and a fixed affine readout pays at least $g$ joint scalar wires, since its mixed output lies in their output span even with arbitrary reuse. This does not require a graph for just the scalar support difference to supply those wires.

## Comparing nearby intersection sizes

Use $`\mu_s`$ for the uniform law on ordered pairs of half-sets with intersection size $s$. For any two integers $s,s'$ between $N/8$ and $3N/8$ at distance at most $d$, any rectangle $E$ and any finite nonnegative matrix $F$ of nonnegative rank $r$ on the full lists, there is an absolute $`0\lt a\le1`$ with $`\delta=e^{-al}`$ such that

```math
\begin{aligned}
\tfrac34\mu_s(E)&\le\mu_{s'}(E)+\delta,\\[0pt]
\tfrac34\mathbb E_{\mu_s}\min(F,1)&\le\mathbb E_{\mu_{s'}}F+r\delta.
\end{aligned} \qquad (2)
```

The input is the rectangle case of [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (6)](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $1/4$ on $l$-sets of $4l-1$ positions at intersections zero and one. For the second inequality use the [capped version, equation (10)](../paired-slack/balanced.md#a-rectangle-inequality-after-capping-only-one-side) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. Its loss $`2(4l+1)\sqrt{\delta_0}`$ for rectangle error $`\delta_0`$ is still exponentially small in $l$. The [other capped proof](../expanded-probes/columns.md#removing-the-height-factor) at `578aa0872bdc7be8192688ebf1387a80a2811c2f` suffices too. We use those earlier arguments as inputs. In particular the second expectation can have arbitrarily large entries.

For $s'=s+b$, $`1\le b\le d`$, reserve $4l-1$ disjoint blocks of $b$ coordinates. A live input set takes the union of its $l$ blocks. Outside these blocks use fixed sets of size $N/2-lb$ on either side with intersection $s$. This fits because $`s\le N/2-lb`$ and $`(2l-1)b\le s`$. Disjoint inputs now have intersection $s$ and single-intersection inputs have intersection $s'$. Permute all $N$ labels by the same uniform permutation. Each output pair becomes uniform at its intersection size by transitivity. Pulling back a rectangle gives a rectangle. Pulling back a factorization retains its width. Apply both inequalities for each fixed permutation and then average. For $`s'\lt s`$ complement the column set to reverse the order of layers, and for equality (2) is immediate. All randomness is in this proof of deterministic bounds.

### The retained mass on the two needed layers

For sufficiently small absolute $`c\gt0`$, $`\rho\ge e^{-cl}`$ implies

```math
u=\mu_t(E)\ge e^{-al/3},\qquad v=\mu_{t+d}(E)\ge u/2. \qquad (3)
```

For clarity take $`\gamma=a/2048`$ and $`c=\min(\gamma^2,a/16)`$. Under independent uniform half-sets the intersection mass at $s$ is $`\binom{N/2}{s}^2/\binom{N}{N/2}`$. The total outside $`|s-t|\le\gamma N`$ is at most $`(N+1)^2 e^{-8\gamma^2 N}`$ by the binomial entropy bound. Indeed $`\binom mr\le\exp(m H(r/m))`$ for binary entropy in nats by evaluating a binomial probability at its mean. The entropy is at most $`\log 2-2(p-1/2)^2`$ by its second derivative at most $-4$, and $`\binom N{N/2}\ge2^N/(N+1)`$. Thus some layer in the window has mass on $E$ at least $`\rho/2`$. Move to $t$ in $`h\le32\gamma(l+1)+1`$ steps of size at most $d$, using (2) in the direction of travel. This gives

```math
u\ge(3/4)^h\rho/2-4\delta\ge e^{-al/3}
```

for large $l$, since $`32\gamma\log(4/3)+c\lt a/3`$. One more step gives $`v\ge3u/4-\delta\ge u/2`$.

### A numerical obstruction

Suppose $F$ on $E$ is nonnegative with mean at most $`d^2/32`$ on the retained layer $t$. Suppose at least half of the retained layer $t+d$ has $`F\ge d^2/2`$. No bounds on other entries are needed. Extend by zero outside $E$, preserving nonnegative rank $r$. Applying (2) to $`F/d^2`$ from $t+d$ to $t$ yields

```math
r\delta\ge\tfrac34\,v/4-u/32\ge u/16. \qquad (4)
```

Thus $`r\ge e^{c'l}`$ for some absolute $`c'\gt0`$. The transport of the retained mass in (3) matters. A lower bound on the full table by itself does not apply on arbitrary sublists.

## From simultaneous lifted columns to the numerical obstruction

Here is a more general observation model. For each lifted point use the slack function $`r_H(z)=h_R(w_H)-w_H\cdot\pi z`$. Write $`S_{AB}=r_A(z_{AB})`$. For any array $v$ anchor one row and column, define $`v^a_{AB}=v_{A0}+v_{0B}-v_{00}`$ and $`\Delta v=v-v^a`$. It suffices that

```math
\begin{aligned}
\max_{H,A,B}|\,\Delta(r_H(z))_{AB}\,|&\le\theta,\\[0pt]
\mathbb E[S\mid E,\ |A\cap B|=t]+3\theta&\le d^2/32,\\[0pt]
\Pr[S\ge d^2/2\mid E,\ |A\cap B|=t+d]&\ge1/2 .
\end{aligned} \qquad (5)
```

The conditional laws are uniform. The initial hypotheses give $`\theta=4\epsilon`$ by cancellation of the separate terms **for every test price**. The mean at wins is at most $`\eta+\epsilon`$ and every specified loss costs at least $`d^2-\epsilon`$. Condition (5) allows even cell-dependent negative choices when their observable mixed differences and the two layer tests meet the bounds. No control on unobserved scores is required.

To verify (1) from (5), let $s(z)$ denote all lifted inequality slacks. Fix nonnegative duals $`\lambda_H`$ giving $`r_H(z)=\lambda_H^\top s(z)`$ on the equation space. Let $T$ send a multiplier to its array of inner products with $`\Delta s(z)_{AB}`$. This linear map has rank at most $g$. Its unit constraint here is $`\|T\lambda\|_\infty\le\theta`$. The [finite multiplier list argument](../joint-feature/span.md#a-finite-list-of-nonnegative-multipliers) at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3` applies with this very norm.

In detail, the cone of nonnegative vectors in the kernel has at most $`\sum_{s=1}^{g+1}\binom ms`$ extreme rays, by slicing at mass one and counting independent supports. Holding $`T\lambda`$ fixed, resolve any linear dependence on the positive support by moving to the two endpoints if the signs mix, or subtracting a nonnegative kernel vector to reach a smaller support. Thus modulo a nonnegative combination of the old rays we have a convex combination on independent supports of size at most $g$. When $`\theta=0`$ the rays alone suffice.

Otherwise on each independent support of size $s$ use the norm $`\|Tv\|_\infty/\theta`$. In its nonnegative unit ball and in every coordinate restriction take internal half-nets, at most $`5^s`$ points each by packing quarter-balls. Their union has at most $`10^s`$ points including zero. The ball in the orthant lies in twice their convex hull. Indeed a functional of positive maximum there attains it at a point whose positive support admits the same maximum on its entire symmetric unit ball, by a small feasible step toward any better point. The net on that support captures half this value. Separation proves the inclusion. Thus new generators cost total coefficient at most two per multiplier.

For old generators $v$, $`v^\top s(z)^a`$ is nonnegative. For new ones $`v^\top s(z)^a+\theta`$ is nonnegative. Both arrays have zero mixed part and hence split into nonnegative row and column terms by shifting a minimum. For each row $A$ combine these splits with the coefficients representing $`\lambda_A`$, paying any unused part of $`2\theta`$ as an extra row term. All row terms merge. The resulting matrix

```math
F_{AB}=\lambda_A^\top s(z)^a_{AB}+2\theta,\qquad
S_{AB}+\theta\le F_{AB}\le S_{AB}+3\theta
```

has nonnegative rank at most the left side of (1). It meets (4) by (5), proving the result. Tracking the two layers directly avoids an extra factorization to restore an exact uniform shift.

## One negative point per column

A separate consequence uses the very same translated point $`p(B)+q_B`$ and preimage against every row, with $`q_B\in Q`$ chosen after the row and column lists. Then $`g=\theta=0`$ and every specified losing entry costs at least $`d^2`$. When $`m+1\lt e^{c'l}`$, every qualifying rectangle therefore has mean negative defect **greater than** $`d^2/32`$ on its winning entries, for every assignment $`B\mapsto q_B`$.

More precisely, for any retained row fraction $`\alpha\gt0`$, fewer than a fraction $`e^{-cl}/\alpha`$ of all columns can have minimum conditional winning mean at most $`d^2/32`$, counting columns with no retained wins as good. Otherwise choose each minimizing point independently (compactness), take all good columns and apply (3) and (4) to their rectangle. The weighted mean over its wins would be too small. For polynomial $m$ and inverse polynomial row fraction one can take $d$ of order $`n/\log n`$ with sufficiently small constant to make the exceptional fraction smaller than any prescribed inverse polynomial. This gives an $`\Omega(n^2/\log^2 n)`$ scale at bounded price coefficients. The optimizer depends on the column and must serve all retained wins of that column.

This extends the [prefix mean test](../expanded-probes/columns.md) in a different family of prices. The [earlier contact argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/contacts.md#counting) at `54e76a50a0f864a32fe3547641cf6170b2dd3b53` already used forbidden middle intersections to control large rectangles with tiny pointwise errors. Here the repeated blocks are only a proof device, the two retained lists can be arbitrary, and the permitted mean error grows quadratically in the step size. None of this rules out large negative defects. Nor does it force more than the budget for the total space of a single unrestricted positive lift.
