# Movement with nonlinear query tests

**Candidate for [scale](../../../../../../OBLIGATIONS.md).** Yes for every fixed polynomial degree. One law even suffices for all degrees $`k\le\lfloor n/8\rfloor`$ simultaneously, in the sense of the quantifiers below. This first argument uses a published small-bias theorem.

## Claim and model

Use the [affine ticket](../tape-scale-affine/movement.md) at `be90b8b1520965cb5089e817bb0e3b55fd216cbe`. Choose integer $`j\ge1`$ first. Logs are binary. Put

```math
\begin{aligned}
\sigma&=1/(2j+2), &\mu&=1-\sigma/2, &\nu&=1/(j+2), &\alpha&=(j+2)\sigma,\\[0pt]
N&=2^n, &L&=N/4, &S&=\lfloor N^\mu\rfloor, &a&=\lfloor\alpha n\rfloor,\\[0pt]
M&=2^a, &s&=\lfloor M^\nu\rfloor, &h&=8sn.
\end{aligned}
```

Let $`Y_m(u)`$ consist of raw tables in increasing binary address order on $`m`$ variables with at most $`u`$ gates, counting binary AND and OR and unary NOT, with inputs, constants, fanout and output choice free. The machine decides $`A=Y_n(S)`$ exactly on **every** raw table. Its one work head starts on a blank two-way tape with fixed finite alphabet. The separate one-way input can pause and has a permanent end marker. Each deterministic finite-control step sees the current symbols, writes the old work cell and moves at most one work cell. It can append one bit to an invisible buffer, submit and erase it for one stateless membership bit, or do neither. There is no readback, length signal, time signal or reset. Submitted lengths are $`M`$ and the positive set is $`B=Y_a(s)`$. There is one final decision, with no deadline imposed on alternative executions.

The input law is supported on $`0^{3L}z\in A`$. Fix at most $`2^{sn}`$ tests before drawing this donor. Each specifies its own $`h`$ distinct positions of a length-$`M`$ word and a tuple $`F`$ of $`h`$ polynomials over $`\mathbb F_2`$ of degree at most $`k`$ on **all** $`L`$ raw tail bits. Require

```math
\max_y \Pr_{U\ \mathrm{uniform\ on}\ \mathbb F_2^L}[F(U)=y]\le 2^{-7sn}. \qquad (1)
```

No pivot, locality, per-output balance or circuit bound is assumed. A call matches if its bits in the indicated positions equal $`F(z)`$ for some test. The choice of a test may depend on the whole input and path. Other bits of the query are arbitrary.

For each fixed $`j`$ there is one sequence of YES laws chosen before the machines and menus. For each exact machine there are $`c,c'\gt0`$ such that, uniformly over the permitted menus for all sufficiently large $`n`$,

```math
\Pr[D\lt cNS,\ \text{at most }c'S/s\text{ submitted calls fail to match}]
\le 2^{-\Omega(sn)} . \qquad (2)
```

Here $`D`$ is the actual number of unit work displacements from just before inspecting the first tail bit through halt, including post-marker work. A silent drain of unread input after deciding adds no moves. The count of matching calls is unrestricted. The hypothesis need hold only on the paths measured in (2). This is a **joint** probability. Exceptional seeds may depend on the menu.

## The distributional input to the proof

Let $`Z(X)`$ be the old polynomial row word in [the source lemma](../tape-scale-affine/law.md#independent-translation), with $`U_0=\lfloor S/4\rfloor`$, row width $`b=2^{\lceil\log n\rceil}`$ and $`J=\lfloor\sqrt{\mu U_0/2^{18}}\rfloor^2`$ independent uniform field coefficients in $`X`$. It is exactly uniform on any at most $`J`$ fixed rows, by interpolation. Its circuit costs $`U_0/128+o(U_0)`$ or less by [the matrix estimate](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) at `f8d6801feb03ac658231f08659784d708477d615`, using the external asymptotic bilinear rank bound of [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31).

Take an independent shift $`W`$ on the raw tail with two properties.

1. Every outcome is computable from a tail address by a circuit sufficiently small that $`z=Z(X)\oplus W`$ fits $`U_0`$ gates, including the XOR. Selecting it on the last quarter only then fits $`S`$.
2. For every binary polynomial $`P`$ of degree at most $`k`$,

```math
\left|\mathbb E(-1)^{P(W)}-\mathbb E(-1)^{P(U)}\right|\le\xi,\qquad \xi\le 2^{-7sn}. \qquad (3)
```

Conditional on $`W`$ the fixed row marginals of $`z`$ are unchanged. In the opposite direction fix $`X`$ and $`y`$. Each parity of $`F(Z(X)\oplus W)\oplus y`$ is still a polynomial of degree at most $`k`$ in $`W`$. Replacing $`W`$ by $`U`$ makes the shifted argument uniform. The equality indicator is the average of all $`2^h`$ parity signs, since at a nonzero difference vector one can pair subsets by toggling a differing position. Thus

```math
\left|\Pr[F(z)=y\mid X]-\Pr[F(U)=y]\right|
\le (1-2^{-h})\xi,\qquad
\Pr[F(z)=y\mid X]\le 2^{1-7sn}. \qquad (4)
```

The empty parity has zero error. The averaging coefficient cancels the number of parities. In general the *uniform-cube* signs for nonempty parities need not vanish. Neither the successful path nor any selected description has been conditioned on.

## A shift for fixed and logarithmic degree

Use [Viola, 15 April 2009, Definition 1 and Theorem 2, pp. 2–3](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf#page=2), [journal publication](https://doi.org/10.1007/s00037-009-0273-5). In the binary case the theorem bounds the absolute **sign expectation difference** for degree at most $`d`$ by $`16\varepsilon^{1/2^{d-1}}`$ on the sum of $`d`$ independent distributions, each having that difference at most $`\varepsilon`$ for linear polynomials. The inequality has explicit parameters in $`d`$. Take an integer degree ceiling $`d\ge\max(1,k)`$, and set

```math
t=n+2^{d-1}(7sn+4),\qquad \varepsilon=2^{n-t}.
```

For each copy independently sample a uniform element $`u`$ of the field of order $`2^t`$ in a fixed polynomial basis and an independent uniform binary mask $`w`$ of length $`t`$. At address $`0\le i\lt L`$ output $`\langle w,[u^i]\rangle`$, where brackets indicate coordinates, using $`u^0=1`$ also at zero. This is [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=10). Any nontrivial parity gives a nonzero polynomial of degree below $`L`$ in $`u`$. The mask cancels the sign except on its roots, so its bias is at most $`(L-1)2^{-t}\le\varepsilon`$. Take $`W`$ to be the XOR of all $`d`$ copies. Viola gives exactly the required upper bound in (3).

For **each fixed sample** a circuit selects the factors $`1`$ or $`u^{2^i}`$ according to the corresponding address bit and multiplies them, then takes the dot product. Each field product uses $`O(t^2)`$ gates for convolution and fixed linear reduction. At most four gates per XOR suffice. Including all selections, masks and final summation, the cost is

```math
O(dnt^2)=O(d\,4^d s^2 n^3).
```

This is $`o(S)`$ whenever $`d\,4^d s^2 n^3=o(S)`$. For example choose $`d=\lfloor n/8\rfloor`$ for large $`n`$. Then $`2\sigma+1/4\le3/4\lt\mu`$. More generally $`d\le(\mu/2-\sigma-\tau)n`$ works for any fixed positive slack $`\tau`$ with positive coefficient. The cap is on this **cost estimate**. Failure of the estimate for larger $`d`$ is no converse. Degree zero alone cannot have a nonempty menu satisfying (1).

## From one atom to arbitrarily many calls

This is where a bound for individual positive projections would be insufficient for the stronger movement statement. We use [the grouped replay and count](../tape-scale-affine/movement.md#patterns-made-from-several-positives) at `be90b8b1520965cb5089e817bb0e3b55fd216cbe`. Rename its grouping constant to $`q=2/\sigma+1`$, distinct from polynomial degree. Keep $`\gamma=1/256`$. For each test reorder its forms by physical order of the selected positions. Consider the patterns obtained by taking bits there from $`q+1`$ words of $`B`$, with the choice of word index making at most $`s`$ changes along those positions. Include the Hamming balls of radius $`\lceil\gamma h\rceil`$ about all such patterns. Write $`V(m,r)=\sum_{i=0}^{\min(m,r)}\binom mi`$. By (4) the chance that **any** test value belongs to its enlarged list is at most

```math
2^{sn}|B|^{q+1}(q+1)^{s+1}V(h-1,s)V(h,\lceil\gamma h\rceil)\,2^{1-7sn}. \qquad (5)
```

The [pruned gate count](../tape-scale-stream/cut.md#model) gives $`\log |B|\le(\sigma+o(1))sn`$ and $`\log |A|=O(Sn)`$. Choosing the runs takes $`O_j(s\log n)=o(sn)`$ bits. With $`H_2`$ binary entropy, the log of (5) divided by $`sn`$ is at most

```math
1+(q+1)\sigma+8H_2(1/256)-7+o(1)\lt-3,
```

since $`(q+1)\sigma=2+2\sigma\le5/2`$ and $`8H_2(1/256)\lt1/2`$. We take this union **before** selecting any queries. It is uniform conditional on $`X`$, and hence holds unconditionally. Every matching word outside this event is negative and is separated on its selected positions from every such pattern.

Here are the precise remaining inputs to the earlier proof.

* Determinism at the fixed prefix gives a common old tape, state, head and pending query. Record whole local visits, including current input symbols on pauses, successive slab snapshots, buffer names, counts and submission bits as in [the records](../tape-scale-affine/movement.md#local-records-on-a-fast-reference). Write $`K=\lfloor Jb/4\rfloor`$, $`g`$ for the ceiling log of the work alphabet size (at least two symbols), $`w_0=\lfloor K/(16g)\rfloor`$ and $`d_0=\lfloor K/16\rfloor`$. A shift gives at most $`1+D/w_0+L/K`$ visits and at most $`1+L/K`$ packets. Calls internal to a visit replay without any extra information.
* Each named matching call gets its own selected positions on the reference. The [grouping lemma](../tape-scale-affine/Grouping.lean) colors the writing packets with $`m=\lceil N^\eta\rceil`$ colors, $`1/q\lt\eta\lt\sigma/2`$. There are $`O(N)`$ named queries on $`D\lt NS`$. For every query and color, after setting aside at most $`q`$ owners, fewer than $`\gamma h/2`$ selected slots of that color remain. The lemma needs $`O(N)h^{q+1}\lt m^q\lceil\gamma h/2\rceil^{q+1}`$, which holds eventually.
* Replace packets of one color, keeping the other packets fixed. For every nonempty fragment record whether it extends to a positive word. If the hybrid is positive, every reference fragment has such an extension. With at most $`s`$ contributing visits, the hybrid plus the extensions for the set-aside owners would approximate the reference within the excluded radius, with at most $`s+1`$ runs including the pre-cut portion. With more visits, store ranks for listed fragments supplying at least $`\gamma h/(2q)`$ selected positions. Then even the hybrid alone would approximate the reference within the excluded radius. These are the two cases of [the local negative reply lemma](../tape-scale-affine/Splice.lean). The latter ranks cost $`O_j(sn)`$ per such call and thus $`O_j(n)`$ per contributing visit on average. For each unmatched call pay a full projection label per incident packet. This preserves either answer. The hybrid need not satisfy a polynomial test.
* For each color global soundness bounds the product of distinct tuple choices by $`|A|`$. Multiplying the separate inequalities costs $`m\log |A|=o(L)`$. The [deficient record count](../tape-scale-affine/movement.md#count-on-the-original-law) applies to the original row marginals, **before** restricting to good paths. Every deficient packet reads positions meeting at most $`J`$ rows, and prefix-freeness bounds their total exceptional mass by $`2^{-d_0}`$. Outside that mass and (5), with $`E`$ unmatched calls, inequality (10) there gives

```math
L\le 3L/16+o(L)+O_j(D/S+NsE/S),
```

where constants also depend on the fixed machine. This is impossible on the event in (2) for sufficiently small $`c,c'`$. Since $`d_0=\Theta(Sn)`$, the two exceptional probabilities prove (2).

Only (4) and the unconditioned row marginals involve the new law. This reasoning also applies to any fixed descriptions with (4), even if their coordinates are not polynomial. For $`R`$ rounds and elapsed time $`T`$, the proposed bill $`G_j=T+RM\max(2,a,s)^j`$ is at least $`D`$. Thus (2) excludes even $`G_j=O(N^{2\mu})`$ on appreciable matching mass since $`NS=\Theta(N^{2\mu+\sigma/2})`$. No additive simulation of independent work heads is used.
