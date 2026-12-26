# Why changing the surviving witness does not close the gap

**Scope.** Consider explicit families of cumulative sets of deleted positions. The test may change its witness, choose a set adaptively, erase present positions, reuse a set in many computations and even see all the requested deletions in advance. The price tested here is at least one unit per distinct cumulative set in a common menu. We give the necessary combinatorial property precisely. An arbitrary positive circuit for an interval need not have it.

Use the actual fixed seed $`h=h_m`$ of [Kardeş v1, Section 3, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6). Its witnesses are images of $1,\ldots,k$ under polynomials of degree below $c$ over $`\mathbb F_m`$ with at least $k/2$ distinct values. Thus each has size in $`[k/2,k]`$, there are at most $`m^c`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$. The proof works for any of the fixed admissible parameters. Use a bijection from the field to the $m$ coordinates throughout.

## What the menu must cover

For $p,d$ fix a family $`\mathcal W`$ of $M$ subsets of the coordinates. Require that for every $X$ of size $p$ with $h(X)=1$ and every $d$-set $T$ outside $X$,

```math
\exists W\in\mathcal W,\qquad T\subseteq W,\quad h(X\setminus W)=1.
\qquad (1)
```

We also allow a relaxation with fixed $`0\lt\eta\le1`$. For each such $X$ and **every** $`Z\subseteq[m]\setminus X`$ with $`|Z|\ge m/64`$, it suffices that the fraction of $d$-sets of $Z$ satisfying (1) be at least $`\eta^d`$. Full coverage gives $`\eta=1`$.

**Theorem.** There is a constant $`0\lt\delta\le1/64`$ such that for all sufficiently large seed lengths, each $`k\le p\le\delta m`$ and each $`1\le d\le m/64`$, even the relaxed condition implies

```math
H\,2^{H/d}\gt \eta c/6,\qquad H=\log_2 M .
\qquad (2)
```

In particular, fix the [ambient lengths](bands.md#one-degree-on-the-fixed-seed) $`L=\log_2 n`$, $`\lambda=\log_2 m`$, $`\tau=\log_2\lambda`$. Since $`c=\Theta(L\sqrt\lambda)`$, a budget $`M\le n^C`$ for any fixed $`C\gt0`$ gives

```math
2^{H/d}\gt\frac{\eta c}{6CL}=\Omega_{C,\eta}(\sqrt\lambda),
\qquad d\le(2C+o(1))L/\tau.
\qquad (3)
```

Already at $`d=\Theta(L)`$, (2) forces $`H=\Omega(L\tau)`$. Indeed if $`d\ge aL`$ and $`H\le aL\tau/4`$ for fixed $`a\gt0`$, then $`H\,2^{H/d}=O(L\tau\lambda^{1/4})=o(c)`$.

## Proof

**A fixed pool of fillers.** Choose $`\delta`$ small enough that $`m^c 2^k\delta^{k/4}\lt1`$ eventually. This is possible since $`c\log_2 m=O(k)`$. A uniform set $R$ of $`\lfloor\delta m\rfloor`$ coordinates contains any prescribed $`\lceil k/4\rceil`$-set with probability at most $`\delta^{\lceil k/4\rceil}`$. By a union bound, some $R$ meets every witness in fewer than $k/4$ points. Fix it. In particular

```math
h(R\cup V)=1\quad\Longrightarrow\quad |V|\ge k/4 .
\qquad (4)
```

**One starting image against all short sequences.** There are true $p$-sets by padding the identity image, so $`M\ge1`$. Put

```math
\gamma=\eta M^{-1/d},\qquad
s=\lceil\ln(64)/\gamma\rceil\le 6/\gamma .
```

Suppose (2) fails, so $`sH\le c`$. Sample a polynomial uniformly from the $`m^c`$ coefficient choices. Its evaluations on any $c$ distinct arguments are uniform and independent by invertibility of the Vandermonde matrix. In particular the expected number of equal pairs among the $k$ evaluations is $`\binom k2/m=O(1)`$. Losing more than $k/2$ distinct points requires more than $k/2$ equal pairs. Thus the image $S$ is a valid witness with probability $`1-o(1)`$.

For a fixed set $A$ with $`|A|\le m/32`$, count the $c$-subsets of arguments with evaluations in $A$. If $`|S\cap A|\ge k/4`$, this count is at least $`\binom{\lceil k/4\rceil}{c}`$. Taking expectations gives

```math
\Pr[|S\cap A|\ge k/4]
\le \frac{\binom{k}{c}}{\binom{\lceil k/4\rceil}{c}}
       \left(\frac{|A|}{m}\right)^c
\le (8/32)^c=4^{-c}.
\qquad (5)
```

The ratio is at most $`8^c`$ by comparing factors, since $`c\le k/8`$ eventually. Apply (5) to every small complement of a union of an ordered $s$-tuple from the menu, allowing repetitions. There are at most $`M^s\le2^c`$ such tuples. Hence there exists a valid $S$ for which **every** such small complement contains fewer than $k/4$ points of $S$. This is a simultaneous choice made before the adaptive argument. We did not condition independent evaluations on the validity of $S$ or on the later choices of masks.

**Iterating the menu with fresh padding.** Start with $`U=\varnothing`$. After each choice let $U$ be the union of the chosen sets and $`F=m-|U|`$. Preserve

```math
h\big(R\cup(S\setminus U)\big)=1.
\qquad (6)
```

If $`F\gt m/32`$, take **any** current witness inside the set in (6). Pad it with elements of $R$ to a set $X$ of size $p$. This is possible because its size is at most $`k\le p\le |R|`$. Thus $`X\subseteq R\cup(S\setminus U)`$ and $h(X)=1$. Previously deleted fillers may be reused. This step invokes the same menu on a new input of the same weight.

Let $`Z=[m]\setminus(U\cup X)`$. Then $`|Z|\ge F-p\gt m/64\ge d`$. The successful masks, those with $`h(X\setminus W)=1`$, together cover at least an $`\eta^d`$ fraction of all $d$-sets in $Z$. Each covers at most the fraction

```math
\binom{|W\cap Z|}{d}\Big/\binom{|Z|}{d}
\ \le\ \left(\frac{|W\cap Z|}{|Z|}\right)^d .
```

Some successful $W$ therefore hits at least $`\gamma|Z|`$ new positions. Replace $U$ by $`U\cup W`$. Condition (6) persists because $`X\setminus W\subseteq R\cup(S\setminus(U\cup W))`$. Moreover the next uncovered count satisfies

```math
F'\le F-\gamma(F-p).
\qquad (7)
```

After at most $s$ choices we obtain $`F\le m/32`$. Otherwise iterating (7) gives $`F\le p+m\exp(-\gamma s)\le m/32`$. If we stop early repeat the last mask to fill the tuple, keeping its union fixed. By (4) and (6), the resulting small complement contains at least $k/4$ points of $S$, contradicting the simultaneous choice of $S$. This proves (2).

The union of the sequence of masks used in this contradiction need never appear as a state of any circuit. Each appeal to (1) uses one menu member and one admissible input. Counting tuples **in the proof** does not charge the circuit for their unions.

## Which constructions are ruled out?

The [short-witness construction](bands.md) satisfies (1). Choose a dictionary separating one witness in $X$. For each element of $T$ take a mask covering it and avoiding that witness. The union of these at most $d$ masks is a paid cumulative set. This alone establishes (1) for that construction.

There is also a necessity argument for a class of signed substitutions. Suppose every accepting word in an interval $[a,e]$ passes some copy of the recursive test in [equation (2)](bands.md#charging-only-the-erased-positions-that-were-present) starting with empty deletion set, target $b$, depth $r$ and $`b+r\ge e`$. This includes both endpoints. Allow arbitrary menus and choices among children, with exact counts on the remaining word. Require the signed gate at every internal copy to demand the positive guard

```math
\bigwedge_i(z_i\lor N_i) .
\qquad (8)
```

One may include this guard in the ordinary source at linear cost without changing its Boolean function. Our lower bound concerns methods **retaining** it. A redesign can drop it.

Take an accepted input of actual weight $`p\in[a,e]`$ and any list of $`d\le e-p`$ absent positions. Since the test imposes $`b\le p`$, we have $`r\ge d`$. The invariant along a path with $l$ requests left is

```math
l\le r,\qquad |z|+l\le b+r,\qquad\text{the current test passes}.
```

Skip a request already deleted. For the next live absent $i$, (8) requires $N_i=1$. Choose any passing term of (2) in the construction. Its mask deletes $i$. The debit $t$ is bounded by the number of ones actually lost, since $i$ was absent. Thus $`|z'|+l-1\le (b-t)+(r-1)`$, and the child passes. All remaining requests are still absent. At termination the [soundness induction](bands.md#charging-only-the-erased-positions-that-were-present) gives $h(z)=1$. Therefore the accumulated deletion set answers the original list. This proves (1) for the union of **all** paid cumulative sets across the copies, even if only intermediate states are used. The path need never follow a preselected witness.

**Consequence for partitions.** Consider any partition of the positive weights into consecutive intervals, with (1) required for each weight $p$ in its interval and each $`1\le d\le\min(e-p,\lfloor m/64\rfloor)`$. Allow the relaxed version with a common fixed $`\eta\gt0`$. Allow different menus at different weights, each of size at most $`n^C`$. An interval meeting $`[\delta m/2,\delta m]`$ has at most $`O_{C,\eta}(L/\tau)`$ weights there. Apply (3) at its first integer in this range, noting that $`m/64`$ itself eventually exceeds the bound. There are $`\Theta(m)`$ weights in this range. Hence at least $`\Omega_{C,\eta}(m\tau/L)`$ intervals are necessary. Equation (3) of [the construction](bands.md#one-degree-on-the-fixed-seed) attains this order under the ordinary source assumption.

This obstruction is unconditional for the stated menus. It gives no lower bound for an implicit representation that handles many deletion sets with one paid operation, for a substitution that bypasses the guard and lacks (1), for arbitrary positive interval circuits or for general ranks. The loss in this class cannot by itself settle the seed price.

## Evidence

[Cavalar, Kumar and Rossman, Sections 2–3](https://arxiv.org/pdf/2012.03883v2#page=6) give the polynomial-image construction and limited independence used here. We use the image convention of Kardeş and prove the particular tail calculation directly. The [fixed-pin calculation](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md) and [earlier restart converse](https://github.com/amcnamara/research-complexity/blob/e99e9cfb103ae7bdc226f46c5208bbb336fe4fe0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md#necessity-at-every-width) motivate distinct controls. Here (6) lets the true remainder change at every invocation on the fixed seed. The lower bound does not require identifying a hidden input or following an ordinary circuit protocol.

[Trace.lean](Trace.lean) checks the path implication using the test and soundness theorem in [Masks.lean](Masks.lean). The pointwise hypotheses specify how an allowed step changes the data and require (8). The witness preservation premise of the upper construction can be made vacuous in this direction by setting `good` constantly false. From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin
python3 -B "$p/verify.py"
python3 -B "$p/menu.py"
```

[The verifier](verify.py) uses Lean 4.19.0 with trust zero and warnings as errors. All three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The menu counting and probabilistic argument have hand proofs.

[The finite control](menu.py) uses the 78 distinct valid affine images of five arguments modulo 13. It checks all 11,466 absent-pair requests at the 546 accepted words of weight six against a menu of triples. Reusing one filler pool, it visits 106,208 starting-image and union states and checks 6,110,070 maximal steps, including 35,294 that destroy the first available witness. Separately it checks the factorial moment on 85,805 polynomial and test-set pairs modulo 131, including constant polynomials. These small instances test operations in the proof. They do not instantiate the asymptotic parameters.
