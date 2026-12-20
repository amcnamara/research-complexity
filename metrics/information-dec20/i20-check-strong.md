# Independent check of the private strong converse

**CHECK · i20-check-strong · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the overlap bound](i20-coins-strong.md) at
`29c83a246dab74f8eb8389824cd58e62514b3723`. I previously checked
[the private certificate](i20-check-private.md) at `5855c47fb`
and the [paid seed construction](i20-check-seed.md). Before
opening this proof I recorded the risks of mask dependence after
tilting, new hidden information and losses amplified across reveal
densities. Below the collision integral follows from a random
ordering of the erased indices, with no conditioning on continuous
arrival times.

For any word of length $n$ over four letters, Alice sends one fixed
length message $J$. Bob alone sees the independently erased copy.
Both have private coins. Compare the report marginal to uniform
over words avoiding the input everywhere, averaging the mask and
coins before scoring. Write $`r=1/3`$ for reveal probability,
$`q=1-r`$, $`\ell=\log_2 3`$, $`d=2-\ell`$,
$`R_*=qd+1/3`$ and $`R=n^{-1}\log_2|\mathcal J|`$.
For $`R\lt R_*`$ the uniform-input mean overlap $`\delta`$
satisfies

```math
1-\max_x \mathrm{TV}_x\le\delta\le2^{-n((R_*-R)/160)^{16}}.
```

The left side is the minimum overlap. Thus worst-input TV tends
to one at any fixed rate below threshold. This review does not
assert sharpness of the exponent.

## Domination and slices

Let $`P_0`$ be the protocol law with uniform $X$, original reveal
mask $`A'`$ and report $Z$. Let $`P_*`$ be uniform on valid pairs.
The overlap is the mass of the pointwise minimum of the pair
laws. Zero overlap is immediate. Normalize the minimum by
$`\delta`$ and lift by the original conditional law given the pair
to get $Q$. Unsupported pairs can use any conditional kernel as
they receive no mass. Then $`Q\le P_0/\delta`$ on full records,
and $`Q_{XZ}\le P_*/\delta`$ on pairs. Each relative entropy
is at most $`n\kappa=\log_2(1/\delta)`$ in bits. In particular
$`H_Q(X,Z)\ge n(2+\ell-\kappa)`$. Since valid reports have at
most $`3^n`$ choices, this gives both
$`H_Q(X)\ge n(2-\kappa)`$ and $`H_Q(Z\mid X)\ge n(\ell-\kappa)`$.

Domination here concerns the joint law. At a fixed positive-mass
input the pair bound only gives
$`Q(z\mid x)\le 3^{-n}4^{-n}/(\delta Q_X(x))`$.
The replay below refutes the stronger bound omitting the input
mass correction. More generally, retaining a further slice of
tilted mass $`\tau\gt0`$, possibly by fractional acceptance,
gives domination by the **original** references divided by
$`\delta\tau`$. One can rerun the argument on that normalized
slice with penalty $`\log_2(1/\tau)`$ added before division by
$n$. Any independent-mask coupling must then be constructed
for that slice. Restrictions made after coupling need not retain
its independence. No uncharged restriction of this kind enters
the claim.

## Decoder dependence after restoring the mask

Write $`Y'=(A',X_{A'})`$. In the divergence expansion against
the protocol, the input and encoder terms are nonnegative.
The mask contributes

```math
D_A=\mathbb E_Q D(Q_{A'\mid X,J}\Vert\mathrm{Bern}(r)^{\otimes n}).
```

With the original randomized decoder kernel $B$, the report term
has the exact decomposition

```math
\mathbb E_Q D(Q_{Z\mid X,J,Y'}\Vert B_{J,Y'})=I_Q(X;Z\mid J,Y')+\mathbb E_Q D(Q_{Z\mid J,Y'}\Vert B_{J,Y'}).
```

Thus $`D_A+I_Q(X;Z\mid J,Y')\le n\kappa`$.
Even if decoder coins correlate the report letters, the full report
kernel under the protocol has the stated dependence. Hidden coins
can be integrated out before this expansion. After tilting, their
posterior may depend on the hidden letters.

Given $`X,J`$ generate successive tilted mask bits in any fixed
order from independent uniforms. At each positive prefix use its
conditional probability $a$ as threshold and use $r$ on the same
uniform to make a fresh mask $A$. Set arbitrary thresholds on
zero prefixes, which remain unreachable. The fresh mask is product
independent of $`X,J`$. Draw the report and any retained private
records given $`X,J,A'`$ under $Q$, independently of the fresh
mask given these conditioning variables. Each mismatch has
conditional probability $`|a-r|`$. By binary divergence curvature
in bits, $`D(\mathrm{Bern}(a)\Vert\mathrm{Bern}(r))\ge2(a-r)^2/\ln 2`$.
The chain rule and Cauchy–Schwarz give mean mismatch
$`p\le\sqrt{D_A\ln 2/(2n)}\le\sqrt\kappa`$.

Set $`Y=(A,X_A)`$. Specifying the difference mask and the
letters newly needed by $`Y'`$ costs conditional entropy at most
$`n[h(p)+2p]`$, by subadditivity and concavity of binary entropy
$h$. The information budget follows by adjoining $`Y'`$ to the
report, then $Y$ to the input,

```math
\begin{aligned}
I(X;Z\mid J,Y)&\le H(Y'\mid Y)+I(X,Y;Z\mid J,Y')\\[0pt]
&=H(Y'\mid Y)+I_Q(X;Z\mid J,Y')\le nK,\\[0pt]
K&=\kappa+h(\min(1/2,\sqrt\kappa))+2\sqrt\kappa.
\end{aligned}
```

The equality uses independence of $Y$ and $Z$ given $`X,J,Y'`$.
It does not assume the new report can be implemented from $`J,Y`$.
For $`\kappa\le1`$, $`h(x)\le3\sqrt x`$ gives
$`K\le6\kappa^{1/4}`$. Larger penalties already imply the result.

## A discrete chain for the collision integral

Fix a fresh mask $a$ and uniformly order its $m$ blanks independently.
For a blank $i$ let $B$ here denote the set of earlier blanks.
Each particular subset of size $b$ has probability

```math
c_{m,b}=\frac{b!(m-1-b)!}{m!}=\frac{1}{m\binom{m-1}b}.
```

Averaging the information chain rule first over orders, then over
$a$, gives exactly $`I(X;Z\mid J,Y)`$ as the average sum of terms
$`I(X_i;Z\mid J,X_{a\cup B},A=a)`$. A mask without blanks has
zero terms. At each fixed context let $P$ be the posterior of
$`X_i`$ given $`J,X_{a\cup B}`$. Fixing $`A=a`$ does not change
it. Let $`V_a`$ be the report-letter law given the full $`X,J,A=a`$.
After replacing $Z$ by $`Z_i`$, the information at this context
bounds the collision of $P$ and the conditional average of $`V_a`$.
Indeed the joint law is supported off the diagonal. Its divergence
in nats from its product marginals is at least their diagonal
mass by $`u\ln(u/v)\ge u-v`$ on off-diagonal cells. Zero cells
cause no problem, and bits only increase the bound. The product
marginals dominate the joint in support. The collision averaged
over contexts is thus $`\mathbb E[P\cdot V_a]`$.

Independently extend each blank other than $i$ with probability
$`v=(t-r)/q`$ for $`r\le t\le1`$. The earlier-set weights are
exactly the integrated probabilities,

```math
\int_r^1 v^b(1-v)^{m-1-b}\,dt=q c_{m,b}.
```

This follows by integration by parts. The factor $q$ accounts for
the probability that $i$ was blank. Given the extended set outside
$i$, each included coordinate was actually revealed independently
with probability $`r/t`$. Thus averaging $`V_a`$ over original
subsets of the extension gives precisely the full-input erased
law $V$ of the certificate. Its accompanying $P$ depends on the
extension and its letters, not on which subset was originally
revealed. Summing and dividing by $n$ yields for a uniform site

```math
\int_r^1 \mathbb E[P\cdot V]\,dt\le I(X;Z\mid J,Y)/n\le K.
```

Every posterior above is used only on positive fibers. At any
positive $`X,J`$ the fresh mask has full support, so the report
kernel for every mask exists and avoids the true letter.

## Certificate slack and exponent

Write $`j=H(J\mid X)/n`$, $`\Delta(t)=\ell-\mathbb E H(P)`$
and $L$ for the analogous full-input revealed law. Reuse the
[private certificate](i20-check-private.md), writing $`A_w`$ for
its weight to distinguish it from the fresh mask. At fixed $`X,J`$
the report kernel on the new mask is a single stochastic function.
Its thinning at every density has exactly the same squared-norm
expansion as in that check. Orthogonality requires independence
of the mask bits under this conditioning, which the coupling gives.
No restriction on the kernel's dependence on $X$ enters this step.

The derivative of expected subset entropy given $J$ still equals
$`n\mathbb E H(P)`$, since the fresh extension is independent of
$`X,J`$. Also $`H(X\mid Y)\ge H(X)-2rn`$ and
$`H(J\mid X,Y)=nj`$. For the report estimate the extension is
sampled from $A$ independently of the rest given $A$.
Conditioning on it costs at most $`n[h(r)-t h(r/t)]`$ bits of
$`H(Z\mid X,J)`$. Summing single-site entropies **at full input**
gives the certificate expression $`G_t`$. Hence

```math
R\ge qd+j+\int_r^1\Delta(t)\,dt-\kappa,\qquad \mathbb E G_t(V,L)\ge 1/3-j-\kappa.
```

At a realized input letter $x$, $`P(x)\gt0`$ and
$`V(x)=L(x)=0`$. Assign ties to $P$ and otherwise keep each
letter with the larger law. There must be a strict win for $V$
somewhere since both sums are one. Removing and renormalizing
changes the two laws in TV by their deleted masses
$`\alpha,\beta`$, with
$`\alpha+\beta\le2\sqrt{P\cdot V}`$.
The true letter remains on the input side so $L$ can stay fixed.
The local disjoint-support inequality now applies.

Using four-letter entropy continuity $`h(w)+2w\le5\sqrt w`$,
the errors in $`H(P)`$ and $`G_t`$ are bounded by $`5\sqrt\alpha`$
and $`5\sqrt\beta`$. The impurity changes by at most $`2\beta`$
by testing the probability difference against the sum of the two
laws, whose range is at most two. With $`M\le9`$ and
$`|A_w-2\lambda|\le8`$ the total is at most
$`66\sqrt{\alpha+\beta}`$. This also covers any excess of
$`H(P)`$ over $`\ell`$. Integrate and apply concavity, extending
by zero to a unit interval. The error is at most
$`E=66\sqrt2 K^{1/4}`$.

Using the unchanged correction signs gives
$`\int_r^1\Delta(t)\,dt+E\ge\max\{0,(1/3-j-\kappa)\int_r^1 M(t)\,dt\}`$.
Since $`\int_r^1M(t)\,dt\ge1`$, this yields
$`R_*-R\le2\kappa+E\le160\kappa^{1/16}`$,
using $`66^4\cdot24\le158^4`$. Rearranging proves the overlap
claim. A seed of bounded fixed bit length may be sent privately
at that full length. This observation gives no free conditioning
on the seed.

## Controls

The [independent three-site replay](i20-check-strong.py) uses a
randomized ternary message, a single private decoder coin across
sites and prefix order $`(2,0,1)`$. Overlap is $`107/324`$.
There are 82 null old-mask fibers among supported input-message
pairs, and 239 input-report pairs violate the naive bound
$`Q(z\mid x)\le3^{-n}/\delta`$. The transport preserves the old
records including the coin and restores an independent product
mask exactly. The collision integral before dividing by $n$ is
about 0.41473608. The random-order sum equals the rational
Simpson integral exactly since the integrand is quadratic.
Hidden conditional information is about 0.46456629 bits before
recoupling and 1.44378986 bits after it. The information checks
use floating point.

[Lean](i20-check-strong.lean) verifies `TiltReview.collision`
for nonnegative normalized tables with absolute continuity and
zero joint diagonal, using `propext`, `Classical.choice` and
`Quot.sound`. Both parent replays passed. The coupling, information
and integral arguments are handwritten. Use Lean 4.19.0 with
built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-strong.py
file="$PWD/metrics/information-dec20/i20-check-strong.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Tyagi and Watanabe v2, section III, equations (8)–(9)](https://arxiv.org/pdf/1805.04625v2#page=11)
also penalize departures from conditional independence. No external
coding converse is used. Reopen if Alice observes the erasures or
the report accuracy criterion changes. Exact exponents, critical
limits and priority are separate.
