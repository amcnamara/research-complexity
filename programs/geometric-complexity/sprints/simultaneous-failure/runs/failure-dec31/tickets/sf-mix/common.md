# Freezing measurements and forcing motion on the same columns

MIX · [Decision](../../../../SPRINT.md) · [Recourse](../../../../../../OBLIGATIONS.md) · Author candidate, **unrestricted cubic cost open**.

A single mixture per logical word can freeze many coupled measurements. On the very same mixtures, even one physical inequality must still have many independent pair readings as the added point changes, unless the lift or the removed part already costs cubic size. The two assertions use different measurements. The first concerns a prescribed list. The second finds a residual inequality after that list is frozen.

## Joint statement

Let $N=n+1$, $D=\binom N2$, $L=\log_2(2N)$. Take $N$ large and $p$ even with $`p\ge L^4`$. Put $k=p-1$. Fix any affine readings of the target whose direction kernel $V$ has dimension at least $`CNp^7`$ with $C$ as in [the section theorem](sections.md#statement) at `36987b035852e630a809f816eae37828f314491d`. There is a single value of the readings shared by **one mixture for each** $`B\subseteq[k]`$. Use the corresponding points $`c_B`$ throughout.

1. The section in this fiber has extension complexity at least $`2^{k/16}-1`$. On the positive lift, every nonnegative split into a column term, a translation term and a remaining matrix $G$ satisfies $`b+\mathrm{rank}_+(G)+1\ge2^{k/16}`$ by [the translation proof](recourse.md#1-a-lower-bound-across-translations-with-arbitrary-recourse) at the same revision.
2. For **every** $`R=C_n+Q`$, fix any finite generating list $`q_j`$ of $Q$. Take any positive lift with $b$ physical inequalities and any preimages of the $`c_B+q_j`$. Remove any nonnegative part of their slacks of nonnegative rank at most $T$ on rows $(i,j)$ against columns $B$, leaving nonnegative residuals. Suppose $`b+T\le N^3`$. Some **single** physical inequality has residual pair readings across winning translations that cannot be approximated within Euclidean error $1/32$ by a union of
```math
             \exp(cp/(2L^2))\quad\text{linear spaces of dimension at most}\quad
             c\binom p2/L^2                                                \qquad (19)
```
for an absolute $c\gt0$. The readings are normalized degree-two coefficients on the **logical** signs defined below, with no hypothesis on higher degrees. See [the payment theorem](payments.md#statement) at `8d0cef01def21f4162e9a1414af74d74513c77d9` for the definition. One may choose any maximizing generator on each of the signed-square prices below. In particular one cannot make all residual differences between translations independent of the column.

The first bound uses the shifted rank theorem cited in [the section proof](sections.md#statement). The second uses the moment argument alone. One may take $p$ of order $`N^{1/7}`$ when $V$ occupies a fixed fraction of the target dimension. The first bound then dominates every polynomial and the second remains a requirement on a single physical inequality.

## Checking the common columns

Keep the [original block distributions](sections.md#3-realizing-all-the-requested-moments) and write $r$ for the block length. In the flipped physical signs $s$, use scores $`-(a^\top U^\top s)^2`$. They have maximum zero at the common balanced point. Equations (3) and (5) there give, for **every** real vector $a$ and $`v_B=(1,\mathbf1_B)^\top`$,
```math
     \text{loss at }c_B
       =\frac1r\left((a^\top v_B)^2+\frac{\|a\|_2^2}{2p^2}\right).
```
The choice $`a=(1,-\mathbf1_A)^\top`$ gives the first test. For the second let $`z=(1,2\mathbf1_B-\mathbf1)^\top`$. These are precisely the $p$-sign words up to global reversal. For each $`\sigma\in\{-1,1\}^p`$ set
```math
        a_0=\sigma_0-\sum_{i=1}^{p-1}\sigma_i,\qquad a_i=2\sigma_i
                \quad (1\le i\lt p).
```
Now $`a^\top v_B=\sigma^\top z`$, $`\|a\|_1\le3p`$ and $`\|a\|_2^2\le p^2+4(p-1)\le2p^2`$. Thus the normalized losses are exactly (14) on the logical signs, with shifts at most one since $p$ is even. These are affine scores on the original body, including the constants. They attain zero on that body. Only the evaluations on the chosen columns need to have the displayed logical form.

To verify the ambient budget in (19), use [the proof of (15)](payments.md#proof-of-15) with $p$ signs and keep $L$ as defined here. The total mean is at most $2p$. At most $`N^3`$ payments enter (17), so $`q=2\lceil3L\rceil`$ gives the same norm estimate $`C_2pL`$ since $`p(b+T)\le N^4`$. Use (16) in dimension $`\binom p2`$ with $q$ now rounded up to an even integer from $`4cp/L^2`$. The combined lists for $b$ inequalities and $T$ paid lines have size at most $`\exp(2cp/L^2)`$ for large $N$, since $`p/L^2\ge L^2`$. The same exceptional fraction bound $`\exp(-cp/L^2)`$ and mean payment lower bound $p/64$ follow. This proves (19), with the same preimages on both tests. The removed part costs $T$ terms in this proof.

## Prescribed nonlinear readings on the original words

There is also a version for readings that need not extend affinely to the target. Let $`t=\lfloor N^{1/16}\rfloor`$ and suppose $`Ct p^7\le\frac12\binom t2`$. Fix any list of readings on original words with joint dimension of their parts above degree two at most $`N^3`$. The list may include every physical slack for arbitrary preassigned lifts of the words at **one fixed translation** when $`b\le N^3`$. Mark any sublist whose pair coefficient matrix has rank at most $`\frac12\binom t2`$. Then there are mixtures with both conclusions above that freeze the **whole** of every marked reading and the higher-degree part of **every** reading. The first conclusion now concerns the section by the marked affine parts. The nonlinear readings themselves are evaluated on the actual distributions.

Indeed, use [the common correction (10)–(12)](nonlinear.md#1-one-distribution-per-column-for-every-prescribed-reading) at `32031b539b642659cafae8f62733140832c07f40`. Select $t$ labels with $`\kappa\le1/(18t^2)`$. This is possible since $`\mathbb E[t^2\kappa]\le32t^6N^{3/2}/N^2=o(1)`$. The kernel of the marked pair rows on those labels has dimension at least $`Ct p^7`$. Use the preceding block distributions there. Extend and correct **the same laws** by (11). All marked affine parts are constant, as the outside pair means before correction vanish and the change in internal pairs is in the kernel. All higher-degree parts become constant under the correction.

The new scale is $`1/(r(1+\kappa))`$. Each signed-square loss is at most $`9p^2r`$ on every word, so its normalized extra shift is at most $`9p^2r^2\kappa\le1/2`$. This gives total shift at most $`3/2\le p`$. The first prices have $`\|a\|_1\le p`$ and total shift at most $`1/(2p)+1/18\lt1`$. Single-hit columns therefore give the same rank bound on the section, and (8) gives the same split bound at the corrected scale. The second payment test applies without change. All these bounds hold when the preimages are obtained by mixing the prescribed ones. They also hold with fresh preimages for the same outputs, though those new choices need not preserve the prescribed lift readings.

## Decision and verification

For a putative subcubic sequence the budget in (19) holds even after [padding](recourse.md#2-one-preimage-per-mixture-at-a-common-translation) at total at most $`a+2b+T`$ when $`T=o(D^{3/2})`$. The argument uses no common generators for the two lifts. It applies on induced affine hulls after free face equations and projection to a retained correlation target, with all size conditions checked at the retained dimension. The [shared record observation and the limit on face charges](recourse.md#3-why-this-does-not-yet-force-cubic-size) are separate.

A proof of cubic cost from this test would need one paid choice on a hypothetical cheap sequence confining **every** physical residual to (19), or a lower bound on how many distinct physical inequalities must carry the escaping mass. The [one-payment test](payments.md#what-the-obstruction-charges) pinpoints the failure of counting the many measured directions as physical inequalities. A single payment can depend on the winning translation. The proof does not control the extra requirements at the other translations. This is the remaining gap.

[Exact checks](common.py) compare both score families on all the same columns for $p$ equal to four, six and eight, totaling 52,248 entries. Run `python3 -B` on this file. The composition and the asymptotic substitutions are hand arguments. See [the original checks](checks.md), [the correction checks](nonlinear.md#verification-and-attribution) and [the payment checks](payments.md#checks-and-comparison) for the six limited Lean declarations, exact tests, sources and comparison scope. No independent verdict or priority claim on this composition.
