# Comparing names before charging the decoder

[Printed exchange and conventions](exchange.md) · [Probability estimate](width.md) · [Band calculation](Band.lean) · [Checks](check_labels.py)

Under the full assumptions of [the printed model](exchange.md#printed-model-and-witness), with unbounded multiplicities on failures, the stronger bound is

```math
p+e+4q(\log\log N)^2=\Omega(N).\qquad (1)
```

In particular the entire loss can be put on evaluating target proposals. The decoder may look at the name, the setup and the previous answers and use arbitrary adaptive probes. The estimate charges each decoded bit test once. A further argument would still be needed for linear cost when proposal probes dominate.

The improvement uses uniqueness on **one side of a probability comparison**. Two different names can be separated by testing just endpoint status. For equal names the same whole decision tree is available on both sides. We can account for its depth using the range of degrees shifted by multiplication by its output.

## A comparison with two budgets

Use the laws $`\mu,\nu`$ of [the width estimate](width.md#estimate), now requiring uniformity through order $`2(d+l)`$. Let $A,B$ be two events in the respective spaces. Partition them into labelled parts $A_i,B_i$ for a common finite set of names. Allow empty parts. Assume the following properties.

* For each $`x\in A_i`$ a set $T(x)$ of at most $s$ sites distinguishes it from **every** word of $`B\setminus B_i`$. That is, each such word differs on some site of that set. One may use the whole word to select both $i$ and $T(x)$.
* For each $i$ a common Boolean decision tree of depth at most $l$ is one on $A_i$ and zero on $B_i$. There is no requirement on its other values.

Take $`D_0=\lfloor d/2\rfloor`$, $`1\le s\lt D_0`$ and $`L=d-D_0+1`$. Use the harmonic sum $H_s$ and set

```math
\rho=\frac{2H_s\sqrt{sd}}{D_0-s}.
```

For $`\rho\lt 1`$ we claim

```math
\mu(A)+\nu(B)\le 1+2\left(\frac{2\rho}{1-\rho}+\frac{2l}{L}\right).\qquad (2)
```

No bound on the number of labels occurs in (2).

## The bilinear form

Take $Z$ from the [box construction](width.md#a-cutoff-with-bounded-differences) with $D_0$ in place of $d$. Independently choose $U$ uniform on the integers from zero to $L-1$. Set $`p(r)=\Pr[Z+U\ge r]`$. We still have $p(0)=1$, $`0\le p\le1`$, now with support through $d-s$ at nonnegative arguments. Averaging translated cutoffs cannot increase the supremum norm of any difference, so

```math
\|\nabla^j p\|_\infty \le j!\left(\frac{2H_s}{D_0-s}\right)^j
\qquad (1\le j\le s).
```

For events $E,F$ under $`\mu,\nu`$ respectively put

```math
a_R(E)=\mathbb E_\mu[1_E\chi_R],\quad
b_R(F)=\mathbb E_\nu[1_F\chi_R],\quad
K(E,F)=\sum_{|R|\le d}p(|R|)a_R(E)b_R(F).
```

By orthogonality the coefficients through degree $d$ have squared sums at most $`\mu(E)`$ and $`\nu(F)`$. Also $`K(\mathrm{all},B)=\nu(B)`$. We obtain

```math
\nu(B)\le |K(A,B)|+\sqrt{(1-\mu(A))\nu(B)}
\le |K(A,B)|+\frac{1-\mu(A)+\nu(B)}2.
```

Thus it suffices to bound the absolute value of $K(A,B)$ by the parenthesized expression in (2).

## Different names

For any pair of events let $R(E,F)$ denote the residual in [equation (5)](width.md#bounding-the-cost-of-moving-the-cutoff), integrated over $E$ under $`\mu`$, with $F$ in place of the negative event. Explicitly,

```math
R(E,F)=\mathbb E_\mu\left[
1_E(x)\sum_{j=1}^s(-1)^{j+1}
\sum_{\substack{J\subseteq T(x)\\ |J|=j}}
\sum_{\substack{R'\supseteq J\\ |R'|\le d}}
(\nabla^j p)(|R'|) b_{R'}(F)\chi_{R'}(x)
\right].
```

Here $T$ can be empty off $A$. For the same fixed choice of $T$ the residual is additive in both event arguments on disjoint unions. The Cauchy–Schwarz estimate there, retaining the factor from $1_E$ and using $d$ for the largest possible degree, gives

```math
|R(E,F)|\le \sqrt{\mu(E)\nu(F)}\sum_{j=1}^s \rho^j .
```

This bound needs no separation. In detail the order $j$ factor besides the square root of the event masses is at most $`\sqrt{\binom sj\binom dj}\|\nabla^j p\|_\infty\le \rho^j`$.

When $T$ separates $E$ from $F$, cancellation gives equality $K(E,F)=R(E,F)$. Apply this only to $`A_i,B\setminus B_i`$, then add. It yields

```math
K(A,B)-\sum_iK(A_i,B_i)
=R(A,B)-\sum_i R(A_i,B_i).
```

The right side has magnitude at most $`2\rho/(1-\rho)`$, since $`\sum_i\sqrt{\mu(A_i)\nu(B_i)}\le1`$. Estimating all pairs of distinct names one at a time would lose the independence of the label count.

## Equal names

Fix a name $i$ and let $f$ denote its separating tree output. Its expansion on the full uniform cube has degree at most $l$ by writing it as a sum of the true leaf indicators. In the complete Walsh basis for that cube let $M$ be the matrix of multiplication by $f$. It is symmetric, is a contraction in Euclidean norm and has $`M_{RS}=0`$ if $`\big||R|-|S|\big|\gt l`$. Indeed multiplying a character by a degree-$l$ character changes its degree by at most $l$. These facts about $M$ use the **full uniform cube**, including on words outside both supports.

Use full coefficient vectors $a=a(A_i)$ and $b=b(B_i)$. Since $f$ is one on $A_i$ and zero on $B_i$, we have $Ma=a$ and $Mb=0$. This follows by expanding each $`f\chi_R`$ pointwise in the full basis before taking expectation under the respective law. For $t=Z+U$ let $P_t$ keep the coordinates of degree at most $t$. Then

```math
K(A_i,B_i)=\mathbb E_t\, a^\mathsf{T} P_t b
=\mathbb E_t\, a^\mathsf{T}(M P_t-P_t M)b .
```

We have $`t\le d-s`$, so all degrees used below are at most $d+l$. The two crossing blocks of the difference use only degrees $`t-l\lt r\le t+l`$. The norm of each block is at most one and their domains and ranges on the two sides of $t$ are orthogonal. Thus the absolute form at $t$ is at most the product of the norms of $a,b$ restricted to those degrees. Each degree is included with probability at most $2l/L$ by the independent uniform shift. Bessel through $d+l$ and Cauchy–Schwarz in $t$ yield the bound $`(2l/L)\sqrt{\mu(A_i)\nu(B_i)}`$.

Summing over the names costs at most $2l/L$ by Cauchy–Schwarz across the disjoint parts. This proves (2). Reserving uniform moments through $`2(d+l)`$ ensures that the preceding band estimate remains valid when $l$ is much larger than $s$.

## Applying the comparison to the printed fields

Keep the [controls, ordered choices, red deletions and blue completions](exchange.md#two-controls-two-promised-tables). Change the thresholds. On any monitored row require fewer than $a$ setup reads, at most $u_0$ additional reads by the endpoint test alone and at most $v_0$ additional reads after setup by the **entire** test through decoding. Count distinct positions and use

```math
\begin{aligned}
a&=w/2,&d&=\lfloor(w-a)/4\rfloor,\\[0pt]
u_0&=\left\lfloor\frac{d}{6\cdot 2^{20}(1+\ln d)^2}\right\rfloor,&
v_0&=\left\lfloor\frac{d}{6\cdot512}\right\rfloor .
\end{aligned}
```

Take sufficiently large widths so $u_0$ is positive and $d\ge16$. For at most six changed rows, set $s=6u_0$ and $l=6v_0$. As in [the leaf argument](exchange.md#transport-across-at-most-six-rows), condition on the outside words and then a light setup leaf, of identical mass in both laws. The remaining bits on the changed rows have uniform marginals through $`w-a\ge 2(d+l)`$. With $`H_s\le1+\ln d`$, $`D_0\ge d/2-1`$ and $`L\ge d/2`$ we get

```math
\rho\le\frac{2/1024}{1/2-1/16-2^{-20}}\lt\frac1{200},\qquad
\frac{2l}{L}\le\frac1{128},\qquad
2\left(\frac2{199}+\frac1{128}\right)\lt\frac1{24}.
```

For each comparison choose the events as follows.

* On the first law let $A$ be existence of a light accepting name, requiring a red report in the third comparison only. Partition by any one such name.
* On the second law let $B$ be **success and absence** of that event. Partition by its unique accepting name.

Different names are separated by the first name's accepting endpoint transcript, regardless of its report. In fact a successful word of the second law cannot accept this different name. The auxiliary source or setup failure name from the controls also has a short acceptance test and cannot accept on successful words. Only the changed bits queried after setup matter, so $s$ suffices.

For equal names run the complete test for that name, including the light requirements and the report condition if required. Return zero just before any probe that would exceed a light threshold. This is the same deterministic tree on the two sides and has changed-bit depth at most $l$. Fixed outside reads cost no depth in the conditional tree. They are still charged to the original budgets. The tree is one on $A_i$ and zero on $B_i$. In particular its decision can depend on the answers to all the preceding proposals.

Thus (2) applies. At heavy setup leaves $A$ is empty. Sum over light leaf masses, bounding any $B$ mass at the remaining leaves by the remaining total probability on that side. This gives $`\mu(A)+\nu(B)\le1+1/24`$ for the unconditional filling laws at the fixed seed.

## Counting on successful words only

For the first two comparisons take the two control laws in turn as first law, with the red deletion $J$ as second law. Keep the monitored sets $S_f,S_g$ and use the new thresholds for the marks in [the exchange count](exchange.md#counting-the-three-applications). The mass of **successful** red fillings lacking a light name on the first set is at most $`H_f+1/24`$, and on the second at most $`H_g+1/24`$. Subtract both losses from the success probability on $J$. Every remaining filling has the same accepting name for the two sets, light on their union and reporting red.

Use this red light event as $A$ for the comparison from $J$ to the blue completion $L$ of the exchange. Here $L$ denotes the table, independently of the averaging length in (2). Every success on that blue table belongs to $B$. Consequently

```math
\Pr[\text{success on }J]+\Pr[\text{success on }L]
\le 1+H_f+H_g+3/24 .
```

Success on the red deletion has been counted once. On averaging over seeds, the left side is at least $4/3$. On each filled control a single accepting test marks at most $`p/a+4q/(u_0+1)+(4q+e)/(v_0+1)`$ rows. The same four charges per marked row give

```math
\frac p a+\frac{4q}{u_0+1}+\frac{4q+e}{v_0+1}
\ge \frac5{96}(n-2).\qquad (3)
```

This proves (1) since $`N=\Theta(nk)`$ and $`k=\Theta(\log N)`$. The result applies before and after the ordered circuit projection under the premises in [the printed model](exchange.md#printed-model-and-witness).

For example, any proposal budget $`q=o(N/(\log\log N)^2)`$ forces $`p+e=\Omega(N)`$ even with unrestricted multiplicity on failed seeds. The depth bound on a single name alone does not control all the distinct-name terms by the diagonal argument. Their sets on the second law overlap if one uses a separate complement for each name. The subtraction in (2) avoids that overlap at the price of using the width estimate.

## Verification boundary

[Band.lean](Band.lean) checks the two crossing blocks for a symmetric contraction with the given degree restriction, localization to the band, and averaging under a bound on the mass covering each degree. It uses twice the absolute form bounded by the **sum** of the two band energies, which gives the same total $2l/L$ after summing over names. The assumptions on $M$, its action on the two vectors, the numerical band coverage, Bessel here, the disjoint labels and the combination with the residual and graph arguments are hand steps. All seven Lean 4.19.0 reports list `propext`, `Classical.choice` and `Quot.sound` at trust zero. The [unlabelled formalization](width.md#checks-and-proof-boundary) covers the earlier estimate independently of this extension.

[check_labels.py](check_labels.py) checks cancellation after diagonal subtraction and the crossing identity on 48 small pairs of labelled sets drawn from opposite parity classes, using width-two term tests and depth-three adaptive decisions. It encounters 1,656 words with multiple matches on the first side, 48 nonzero residuals and 1,327 nonzero cut forms. These examples test identities even at sizes outside the asymptotic parameter range. They do not represent actual transformations.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_labels.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Band.lean")
```
