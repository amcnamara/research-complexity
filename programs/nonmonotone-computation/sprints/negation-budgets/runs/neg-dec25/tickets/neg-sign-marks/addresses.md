# How many negative tests must actually witness a conflict?

SIGN · neg-dec25 · 26 December 2026 · [adaptive marks, equation (4)](proof.md#exact-optimum-for-linear-circuits)

On the disjoint product circuits in (4) the single NOT requires $`2k`$ negative tests on different rows in each proof. Count only **distinct addresses used to witness blocked directions**, as in [the parent's equation (2)](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/bound.md#model-and-bound). For each blocked direction pick a tested zero at a demanding endpoint that the other retained piece sets to one. Let $`w_X`$ count the different picked addresses at word $X$. All arguments below allow the picks to depend on the full collection of chosen proofs and marks.

**Any product orders and bracketings.** Even among words assigned different marks, the mass with $`w_X\le w`$ is at most

```math
2(k-1)(3/4)^{d_*}\sum_{i=0}^{\min(w,8k)}\binom{8k}{i}
\qquad\text{under }\mu . \qquad (5)
```

Indeed, retain only those words. Their sets of picked addresses color each graph, since an address witnessing a blocked direction is a zero at its owner and a one at the other word. There are at most $`2(k-1)`$ product labels. Use the mass version of (4). Under uniform words replace $`(3/4)^{d_*}`$ by $`2^{-d_*}`$. Since $`d_*\ge 2k/3`$, even a sufficiently small fixed positive multiple of $k$ for $w$ gives exponentially small mass, by the binomial bound $`\sum_{i=0}^w\binom{8k}{i}\le(8ek/w)^w`$ for $`1\le w\le8k`$. Thus an adaptive choice cannot move all the large payments to rare inputs.

**Two eligible roots.** Take all words and the balanced bracketing of (4). Write $U$ for uniform words. Then every assignment satisfies

```math
\mathbb E_U w_X \ \ge\ (2/3-o(1))k,\qquad
\mathbb E_\mu w_X \ \ge\ (1/2-o(1))k. \qquad (6)
```

There is an exact interpretation. Color each switch string by its chosen label, $A$ or $B$. For two different strings of the same color, both exchanges fail. One direction retains the guarded half $`I_X`$ and the other half $`O_Y`$. Only $X$ demands the NOT in that direction, whether its mark is $A$ or $B$. On a differing switch the sole available witness there is $`l_e`$ when $X$ is idle or $`v_e`$ when $X$ is active. On an agreeing switch there is none.

Consequently the picked coordinates $`T_X`$ with $`|T_X|=w_X`$ distinguish $X$ from every other word of the same color. Conversely any such distinguishing sets let us pay at most their sizes, choosing a differing coordinate for each direction. The subcube fixing $`T_X`$ to the values at $X$ has $X$ as a private vertex within its color. A constant choice of root costs exactly $k$ per word by one-bit flips. Allowing both colors can save tests, for instance by coloring by parity and retaining any $`k-1`$ coordinates.

## Counting subcubes of different dimensions

This is the permutation argument for Meshulam's bound in [Ellis, Theorem 4, pp. 6–8](https://arxiv.org/pdf/1003.2960#page=6), keeping the dimension of each subcube separately. We include the derivation to specify which parameters can vary.

In the $r$-cube suppose each vertex $x$ gets one of two colors and a subcube through it of dimension $`d_x`$ containing no other vertex of its color. Fix a point $y$ and one color. For each subcube of this color through $y$, let $`P_x`$ be the positions where $x$ and $y$ differ, and $`Q_x`$ the fixed coordinates of this subcube. They are disjoint. For distinct indices $`x,x'`$ we have $`P_x\cap Q_{x'}\ne\varnothing`$ because $x$ is outside the subcube of $`x'`$, while $y$ is in it.

In a uniform random order of the coordinates, the events that all of $`P_x`$ precede all of $`Q_x`$ are pairwise disjoint. Two simultaneous events would order a pair of cross-intersection elements both ways. Each probability is $`1/\binom{|P_x|+r-d_x}{|P_x|}`$. Sum first at $y$ and then over points and colors. Each subcube contributes at distance $j$ from its private vertex at $`\binom{d_x}{j}`$ points. Thus

```math
\begin{aligned}
\sum_x F_r(d_x)&\le 2\cdot 2^r,\\[0pt]
F_r(d)&=\sum_{j=0}^d\frac{\binom dj}{\binom{r-d+j}j}
=\sum_{j=0}^r\prod_{i=0}^{j-1}\frac{\max(0,d-i)}{r-d+1+i}.
\end{aligned}
```

The product expression extends $`F_r`$ to a nondecreasing convex function on $`[0,r]`$. Each factor is the positive part of a convex increasing function, and products of nonnegative nondecreasing convex functions remain convex. Jensen gives $`F_r(\mathbb E d_x)\le 2`$ for uniform $x$. For any fixed $`1/3\lt\alpha\lt 1`$, the first finitely many terms at $`d=\alpha r`$ converge termwise to powers of $`\alpha/(1-\alpha)\gt 1/2`$. Some finite partial sum of those powers exceeds two. Hence $`\mathbb E d_x\le(1/3+o(1))r`$, uniformly over the coloring and the subcubes. With $`r=k`$ and $`d_X=k-w_X`$ this proves the first part of (6).

## Returning to the switch law

On disjoint edges every mark is isolated. Condition on the entire marked set $M$. The random word is uniform on the $`|M|`$-cube with the other coordinates idle. Restricting each distinguishing set to $`T_X\cap M`$ still distinguishes the same-colored words in this cube. The uniform bound gives

```math
\mathbb E|T_X\cap M|\ge (2/3)\mathbb E|M|-o(k)=k/3-o(k).
```

The error is uniform by bounding the contribution of bounded dimensions by a constant, then using an arbitrarily small relative error above that threshold. Given the observed $X$, each active coordinate belongs to $M$, and each idle one belongs with probability one third. The records are functions of the observed words. Therefore

```math
\mathbb E|T_X\cap M|
=\tfrac13\mathbb E_\mu w_X+\tfrac23\mathbb E_\mu |T_X\cap X|
\le\tfrac13\mathbb E_\mu w_X+k/6,
```

using $`\mathbb E_\mu|X|=k/4`$. This yields the second bound in (6).

**Scope.** These are hand proofs about payments for individual blocked directions. The bound in (6) uses all switch words, while (5) works for subsets too. The underlying subcube method is classical. The [2011 journal article](https://doi.org/10.1017/S0305004110000678) and arXiv record resolve to each other in the local title index. Neither identifier resolved to an S2AG corpus ID in the snapshot described with [the controls](proof.md#evidence-and-limitations). No optimality or priority claim is made.
