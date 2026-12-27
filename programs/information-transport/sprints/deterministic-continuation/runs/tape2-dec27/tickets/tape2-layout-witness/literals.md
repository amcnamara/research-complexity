# Literal certificates with the planted table and all counts given

**LAYOUT · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** Every genuine negative in the allowed chunks needs more than $D/10$ distinct revealed mask entries. This holds even if the positions are chosen with knowledge of the whole word. Minimizing also over the profile, the sharp leading coefficient on typical seeds is about $0.10231$. There is a small rounding dependence on the seed length. The number of entries needed on a particular paired negative can be larger.

## The minimum being measured

Keep the exact [source and gate conventions](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/recovery.md#a-family-of-possible-descriptions) and [allowed changes](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md). For fixed rational $`0\lt\mu\lt1/8`$, binary logs and sufficiently large $n$ put

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad D=SL,\quad \ell=\lceil\log L\rceil,\\[0pt]
Q&=2^{\lfloor(\log D)/2\rfloor-8},\quad T=Q^2,\quad k=\lceil33D/Q\rceil,\quad M=kQ.
\end{aligned}
```

The planted word $P$ starts with $`0^B`$. Its suffix in binary address order reads the seed coordinate $`U_{x,p_u(x)}`$ from $T$ bits at low field argument $x$ and chunk name $u$. Take any at most $k$ designated chunks, padding with zero-change chunks if necessary. A mask $z$ on them gives the actual table by XOR with $P$, with no other changes. The mask rows have weights $`h_u`$. Fix $P$, names and **all** these weights for free. The compatible words include all arrangements at these weights. YES means at most $S$ binary AND, binary OR and unary NOT gates with free inputs, fan-out and output selection. Either free or unit constants work. The gate bound is on the entire truth table.

For a genuine NO define $c(z)$ to be the smallest cardinality of a set of positions on which agreement with $z$ excludes every compatible YES. The positions can be specific to $z$. This is the pointwise certificate definition of [Byramji, v1, p. 3](https://arxiv.org/pdf/2211.16402v1#page=3) on a product of slices. A profile with no NO has empty minimum, taken as infinity. Every profile admits a YES by a prefix in each row.

For a fixed list of $k$ allowed chunks let $`c_*`$ minimize over all genuine NOs there, giving each its own actual profile for free. Requiring at most $33D$ total flips leaves the following bounds unchanged. Write $`E_0=\sum_x\log\binom Q{b_x}`$, with $`b_x`$ the weight of seed row $x$. This quantity is used only to bound the cost of $P$. It need not be supplied to the observer.

## Every small restriction has a cheap positive completion

In a row of weight $h$ let $a$ ones have been revealed. Fill the first $h-a$ **unrevealed** positions with ones and the remaining unrevealed positions with zeros, keeping every revealed value. There are enough free positions because the observations are feasible. Use the cutoff immediately after the last of those $h-a$ free ones, or zero if there are none. The result agrees with that prefix except possibly at revealed entries. In particular no extra corrections are necessary when the free positions are all forced or the row is nearly full.

With $r$ distinct observations in all, the completed mask is the XOR of at most $k$ row prefixes and a correction supported on at most $r$ positions. The prefixes cost $`O(kn)=o(S/L)`$ gates by equality on chunk names and low-index comparison. If the correction weights are $`t_u`$ and $`r\le M/2`$, then

```math
\prod_u\binom Q{t_u}\le\binom M{\sum_u t_u}\le\binom Mr.
```

The first inequality counts the union of independent subsets of disjoint rows. Apply the [variable-piece bound (1)](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md#a-simultaneous-circuit-for-a-mask-with-different-row-weights) separately to the corrections and to the seed. The projection is binary affine at each $x$, costing $`O(Qn\log Q)=o(S/L)`$ gates even by direct row selection. Include the suffix test, XORs and up to two paid constants. The resulting size is at most

```math
\frac{E_0+\log\binom Mr}{L-18\ell}+O_\mu(S/L).
```

Consequently **every** compatible restriction with $`E_0+\log\binom Mr\le D-20S\ell`$ has a YES completion. One can replace $E_0$ by $`T\le D/2^{16}`$. This covers $`r\le D/10`$ since $`M=33D+O(Q)`$ and $`0.1\log_2(330\mathrm e)+2^{-16}\lt0.99`$. The strict requirement on a negative follows. The argument never averages over the observed entries.

## How sharp is this?

The selected minority entries in each row determine the whole row once their number reaches $`\min(h_u,Q-h_u)`$. This gives

```math
c(z)\le\sum_u\min(h_u,Q-h_u)\le M/2.
```

Thus $`c(z)=\Theta(D)`$ **uniformly for every such NO on every seed**. A much tighter bound on the minimum comes from a weight shell. Take a fixed list of $k$ chunks. At weight $r$ there are $`\binom Mr`$ different masks. Since there are at most $`2^{D+cS}`$ YES tables for an absolute constant $c$ by the [output-cone count](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#building-the-words), the first weight reaching $`D+(c+1)S`$ in log count contains a NO for **each** fixed $P$. It suffices to reveal its $r$ ones. The threshold occurs below $D$ for large $n$ and a step increases the log by at most $`\log M`$. In particular the minimum is finite and

```math
D-E_0-20S\ell\lt \log\binom M{c_*}\le D+O(S).\qquad (1)
```

For a uniform seed the [earlier weight count](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md#counting-at-the-opposite-side-of-the-threshold) improves the upper bound to $`D-T+O(S)`$ outside mass $`2^{-\Omega(S)}`$, simultaneously over all lists. In brief, distinct planted words have distance at least $`B/Q^3\gt 2M`$, and at all $`x\ne0`$ some high coefficient ranges over the whole field. At most $`2^Q`$ seeds yield a given planted word. The number of positive pairs of a seed and a mask on a fixed support is at most $`2^{D+cS+Q}`$. Divide by the shell size to bound the number of seeds whose entire shell is positive. There are only $`2^{O(kn)}=2^{o(S)}`$ lists, permitting a union bound. The same proof with a seed uniform **within any prescribed seed row weights** gives $`D-E_0+O(S)`$ instead of $`D-T+O(S)`$, with the exceptional probability relative to that class. The proof uses only the number of seeds in the class and the same multiplicity bound.

For $`0\le\tau\le2^{-16}`$ let $`a(\tau)`$ be the small positive root

```math
33H_2(a/33)=1-\tau,\qquad
H_2(p)=-p\log p-(1-p)\log(1-p).
```

The log binomial differs from $`M H_2(r/M)`$ by at most $`\log(M+1)`$, by taking the mode of a binomial law of mean $r$. The derivative in $r$ is bounded away from zero near the indicated threshold. Therefore (1) puts $`c_*/D`$ between $`a(E_0/D)-O_\mu(\ell/L)`$ and $`a(0)+O_\mu(1/L)`$ for every seed. For a uniform seed,

```math
c_*/D=a(T/D)+O_\mu(\ell/L)
```

outside the stated exceptional set. Under conditioning on any fixed seed profile replace $T$ here by $E_0$. Numerically $`a(2^{-16})\simeq0.10231289`$ and $`a(0)\simeq0.10231472`$. Atypical individual seeds are subject to (1), with no equality claimed across that small constant gap. On a fixed shorter list the intersection and completion arguments use its actual total length. If it is too short to contain any NO, the shell upper bound need not apply.

## Meaning and checks

On any sound rejection obtained solely by adaptive mask probes with the indicated free data, the entire observed transcript is a certificate. Indeed any compatible completion agreeing there follows the same queries and gets the same verdict. The counts, choices of probe locations and retests do not evade the lower bound. No uniformity of the [actual paired negatives](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md) within their profiles is needed. The shell upper estimate on $`c_*`$ says nothing about the number for a specific paired NO beyond the per-word bounds above. Actual movement requires a further model argument.

[Fill.lean](Fill.lean) proves the existence of the free-position cutoff, the exact weight and both agreement conditions. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for both lemmas. [fill.py](fill.py) checked 87,381 row and query-set choices through length eight, including 9,330 with equality for the positive correction count and 4,097 with at most one zero. It also approximates the displayed roots. The gate bound and asymptotic counting remain by hand.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness
python3 -B "$d/fill.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/literals.md"
```
