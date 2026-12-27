# Why almost one shared part per orbit is necessary

Fix $`u\ge2`$, $`N=2^{u^2}`$ and a Boolean table $f$ on labelled digraphs with loops. Put $`\Delta_f=\Pr[f(G)\ne f(G^\pi)]`$ for a uniform graph and independent uniform vertex permutation. Within the chosen orbit $O$ the two points are independent uniform members, by equal stabilizer sizes. Thus with $`\mu_O`$ the orbit average of $`(-1)^f`$ we have

```math
1-2\Delta_f=\sum_O (|O|/N)\mu_O^2 .
```

Let the public partition have $L$ nonempty parts with weights $`w_b`$ equal to their fractions of **all** ranks. Draw the first rank uniformly and the second uniformly within the first rank's part. Equivalently sample the part with these weights and then two independent ranks in it. The deterministic program sees only its rank, may ask at most two adaptive bit queries and has no other table access. If the conditional probability of an output different from a fixed bit $c$ is $`p_b(f)`$ then

```math
D_f=\sum_b w_b g(p_b(f)),\qquad g(p)=2p(1-p).
```

Suppose ordinary disagreement is impossible on every invariant table, and $`|D_f-\Delta_f|\le\epsilon\Delta_f`$ on every table. We do not need any converse zero requirement for the lower bound. Define

```math
\tau=u!/N,\qquad \eta=2^{-\lfloor u^2/2\rfloor}+2\tau,\qquad
z=1-2\eta-6\epsilon .
```

We will show

```math
L\ \ge\ \frac{z}{(1+\epsilon)\tau} .\qquad (1)
```

This applies to any finite rank supply, even with unrestricted computation between queries.

## Each rank can respond on at most one free orbit

Run one reference rank on the zero table. Pin the at most two orbits it reads to zero. Among invariant tables satisfying these pins the reference transcript stays the same, so the reference bit $c$ stays the same. By **ordinary** invariance, every rank must output $c$ on all these tables. This pinning step allows the common bit to depend on the invariant table before the restriction, as in [the invariant leaf bound](../logic-path-adaptive/invariant.md#removing-a-table-dependent-common-answer) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef`.

Keep the pins on every test that follows. A rank producing the other bit must have seen inconsistent answers within a single unpinned orbit. Otherwise assign the observed values to their orbits and fill in the rest constantly. This invariant table reproduces the transcript, including all adaptive decisions, which contradicts the fixed bit. With only two queries any such inconsistency belongs to the orbit of the **first** address. That address is fixed by the rank. Moreover whether the rank differs from $c$ depends only on the table in this orbit. Indeed, given the first answer, a second query outside the orbit can never change the output away from $c$. A rank starting on a pin, or making no query, always gives $c$ on these tests.

## Separate tests and their union

Use [the nearly balanced comparison](../logic-path-adaptive/coupling.md#a-fixed-efficiently-evaluable-input) at the same revision. On each unpinned orbit use $`f_*(G)=\mathbf 1\{G\lt G^\sigma\}`$ in binary order, where $\sigma$ swaps consecutive disjoint vertex pairs. Pinned bits are zero. The nonfixed pairs cancel on each unpinned orbit. The squared mean is bounded by the fixed fraction, whose graph average over all orbits is $`2^{-\lfloor u^2/2\rfloor}`$ since the involution exchanges $`\lfloor u^2/2\rfloor`$ disjoint pairs of positions. Thus $`\delta=\Delta_{f_*}\ge(1-\eta)/2`$.

For each free orbit $i$ let $`f_i`$ retain $`f_*`$ just there, with zero elsewhere. Write $`\delta_i=\Delta_{f_i}`$. Then $`\sum_i\delta_i=\delta`$ and $`\delta_i\le\tau/2`$. In part $b$ write $`a_i=p_b(f_i)`$ and $`p=p_b(f_*)`$. Suppress $b$ temporarily. The rank argument gives the **exact** addition rule $`p=\sum_i a_i`$, since a rank can react to only its own first orbit. This is where the call bound enters.

Let $`m=\max_i a_i`$ (zero if empty). The difference between the sum of the separate disagreements and their joint experiment in this part is

```math
C=\sum_i g(a_i)-g(p)=2\left(p^2-\sum_i a_i^2\right)\ge2p(p-m)\ge0.
```

Use $`1-2m=(1-2p)+2(p-m)`$ and $`(p-m)^2\le p(p-m)`$ to obtain

```math
1-2g(m)=(1-2m)^2\le2(1-2p)^2+4C .\qquad (2)
```

In particular a part whose full test is balanced but whose responses are spread over many orbits would make the separate tests too expensive in total. All expectations below use the actual weights $`w_b`$. Relative accuracy on **each** separate test gives

```math
\mathbb E C=\sum_i D_{f_i}-D_{f_*}\le 2\epsilon\delta\le\epsilon,\qquad
\mathbb E(1-2p)^2=1-2D_{f_*}\le\eta+\epsilon .
```

By (2), $`Q=\sum_b 2w_b g(m_b)\ge z`$. In any part attaining its maximum at $i$, the contribution $`2w_b g(m_b)`$ is at most $`2D_{f_i}\le(1+\epsilon)\tau`$. In fact this bound holds for the **sum** over parts assigned to the same maximizing orbit, breaking ties once. This proves (1), even for the number of distinct maximizing orbits when $`z\gt0`$. The test never presumes that two ranks in the same part ask similar questions.

## Shared entropy

Let $B$ be the part of rank $R$ and its mate $`R'`$. Because the part is determined by either rank and renders them conditionally independent, $`I(R;R')=H(B)`$ in bits. Set $`s_b=2g(m_b)\in[0,1]`$. For $`Q\gt0`$, the bound on $`w_b s_b`$ and convexity of $`s\log_2 s`$ imply

```math
H(B)\ge\sum_b w_bs_b\log_2(1/w_b)
 \ge\sum_b w_b s_b\log_2\frac{s_b}{(1+\epsilon)\tau}
 \ge Q\log_2\frac{Q}{(1+\epsilon)\tau} .
```

Terms with $`s_b=0`$ vanish. As $`\epsilon\to0`$, this is at least $`(1-o(1))\log_2(N/u!)`$. The count lower bound thus survives in entropy to leading order even for uneven parts.

## Checks

Run `python3 -B charge.py`. [The test](charge.py) checks (2) on 15,503 four-orbit arrays. A separate adaptive control uses five switchable orbits on three vertices and two reference orbits. There are 60 rank types, repeated equally often in the $`9!`$ orders, with part counts 1, 2, 5, 17 and 35 before repetition. It checks all 32 unions against separate responses and counts ordered pairs directly. The joint disagreement is $`3613/8925`$ and the excess of separate disagreements is $`1298/8925`$. This toy tree tests the identities and has no accuracy promise.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-shared/Parts.lean
```

[Parts.lean](Parts.lean) checks `split`, `light` and `dominant` in Lean 4.19.0. In integer units these are the cross-term identity, the sum-of-squares bound and (2). The Lean parameter `N` denotes the part size. All three declarations use `propext` and `Quot.sound`. The transcript reduction, weighted aggregation and entropy estimates are hand arguments.
