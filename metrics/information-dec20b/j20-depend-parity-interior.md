# Exact private communication rate for noisy parity triples

DEPEND · j20-depend-parity-interior · 20 December 2026 · start `46945a662`. Hand proof with a required interval certificate and partial Lean checks. Independent review and priority open.

## Decision

**Allowing every cross edge leaves the rate unchanged.** For odd probability $`1/8`$ the rate at whole-word TV $`1/8`$ is approximately **0.362606871 bits per triple**. The same answer holds at every fixed TV tolerance strictly between zero and one. It equals the minimum mutual information of an exact one-triple representation. Below this rate by any fixed gap the overlap vanishes exponentially.

A single known request specifies $`P^n`$ on $n$ binary triples, with $P$ uniform within each parity and odd probability $`b_*=1/8`$. The encoder has no observations and privately draws one of $M$ labels. Given just that label the decoder privately draws one word from a component $q$ in the closure of

```math
q(x)\propto \exp L(x)
```

on the full visible cube, where $L$ is a real polynomial of degree at most two. No hidden sites, common seed or side information. All fields and pairs can vary by label and length. Charge $`\lceil\log_2 M\rceil`$ fixed bits. Parameters, computation and private randomness are free. This is exactly the mixture problem, by using the weights as label probabilities.

Write $`\sigma`$ for the sign of a triple, positive on even letters, and $T$ for the sum of these signs. Use natural logs, $`C=\ln2`$, $`h(x)=-x\ln x`$ with $`h(0)=0`$, and $`B(x)=h(x)+h(1-x)`$. Let $z$ be the root in $`[.107,.108]`$ of $`28z=3+z^4`$. Existence and uniqueness there follow by endpoint signs and differentiation. Use the law $`q_*`$ with even masses $`(m_*,u_*,u_*,u_*)`$ and four equal odd masses $`y_*`$, where

```math
u_*=\frac1{32z},\qquad m_*=z^4u_*,\qquad y_*=zu_*=\frac1{32}.
```

The even and odd products agree, so the top log coefficient is zero and this positive law is quadratic. Uniform translation by an even letter gives barycenter $P$. Set

```math
a=\frac{-\ln z}{2}\left(1+\frac{4z^3(1+z)}{1-z^4}\right),\qquad v=H(q_*)+\frac34 a,\qquad R_*=\frac{2C+B(b_*)-H(q_*)}{C}. \qquad (1)
```

The main claim for every component on any number of triples is

```math
H(q)+a\,\mathbb E_q T\le nv. \qquad (2)
```

There is no assumption on its marginal parities. For any exact barycenter $`P^n`$, averaging (2) shows the mutual information in bits is at least $`nR_*`$. Independent translated copies attain equality.

The initial checkpoint predicted no gain. A finite joint decoder lowering the information price and admitting repetition was a falsifier. Even translations and permutations preserve the model. Concatenating independent menus adds log counts and costs at most the sum of the TV errors. The converse also allows discarding all the product structure on the decoding side. Prior exposure included the [support rate](j20-depend-parity-rate.md), [weighted extension](j20-depend-weighted-parity.md) and [positive bias bound](../information-dec20/i20-mix-positive.md).

## Proof of the entropy bound

### Necessary marginals at a first violation

Suppose $n$ is the smallest violating length and choose a maximizer of the left side of (2) in the compact closure. Write $`s\gt 0`$ for the excess. Every nonempty set of triples, with its marginal law, has excess at least $s$ over its own length times $v$. Indeed pinning it leaves a component on the complement for every positive-probability pin, by taking limits of positive conditionals. Apply minimality to those conditionals and use the chain rule. For the empty complement the bound is zero.

At one site write $`x_j`$ for the four even masses, $`y_j`$ for the four odd masses and $p$ for the combined vector. Put $`b=\sum_j y_j`$, $`e=1-b`$, $`m=\min_j x_j`$, $`t=(e-m)/3`$. For every even mass $x$ and odd mass $y$ we have

```math
x\ln(U/x)+y\ln(V/y)\ge0,\qquad U=\exp(a-v),\quad V=\exp(-a-v). \qquad (3)
```

Indeed the sum of the two opposite-parity indicators is quadratic since the two cubic terms cancel. Tilt the entire component exponentially by this function, which preserves the closure and support. At a maximum the covariance of this function with $`-\ln q+aT`$ is zero by differentiation on the support. Conditional on a specific letter of positive mass $`p_j`$, the mean of this score is at most $`-\ln p_j+a\sigma_j+(n-1)v`$ by minimality. Thus the left side of (3) is at least $`s(x+y)`$, including zero terms by continuity.

At the reference masses in (1), (3) holds with equality for either even size. To see this, $`D=\ln(U/u_*)`$ must satisfy $`D=z^4(D-4\ln z)`$ and $`D+z(D-2a-\ln z)=0`$. Solving gives the stated $a$ and the normalization $v$ follows by summing the four equalities. The following restrictions are useful.

```math
0\le b\lt .37,\qquad x_j\le .323-b/4,\qquad m\ge m_*,\qquad -5(m-m_*)\le b-b_*\le32(m-m_*). \qquad (4)
```

First the single-site excess is positive and bounded above by $`2C+B(b)+a(1-2b)-v`$, negative at $`.37`$ and decreasing thereafter. By concavity (3) applies to the average $`b/4`$ and either $m$ or $t$. The inequality $`x\ln(U/x)\le U-x`$ and $`U+V\lt .323`$ give the atom cap. For the last two bounds put

```math
\alpha=1+\ln(u_*/U),\qquad\beta=1+\ln(y_*/V),\qquad \gamma=\ln(U/m_*)-1.
```

All are positive. Taking supporting tangents in (3) at the reference masses, with $`d=m-m_*`$ and $`f=b-b_*`$, gives

```math
\frac\alpha3(d+f)-\frac\beta4 f\ge0,\qquad \gamma d-\frac\beta4 f\ge0 .
```

Now $`\alpha/3-\beta/4\gt 0`$, $`(\alpha/3)/(\alpha/3-\beta/4)\lt 5`$ and $`4\gamma/\beta\lt 32`$. These imply (4). The finite certificate below includes these constant comparisons.

### The site comparison and how to sum it

Order the triples provisionally. For a word with law $q$, let $Z$ record the entire past and $X$ the current triple. Put $`U_Z=\Pr(X\text{ odd}\mid Z)`$. Write $`r=(x_j/e)_j`$ and use $`r_Z,o_Z`$ for conditional even and odd letter laws given the past and the respective parity. Use $`\mathbb E_E,\mathbb E_O`$ for expectations over histories given the indicated parity. Null terms with zero weight are omitted. Define

```math
\begin{aligned} D_0&=B(b)-\mathbb E B(U_Z),\\[0pt]
D_E&=e(H(r)-\mathbb E_E H(r_Z)),\\[0pt]
D_O&=b(2C-\mathbb E_O H(o_Z)),\\[0pt]
D&=B(b)+eH(r)+2bC+a(1-2b)-v . \end{aligned}
```

The first three are nonnegative. The odd identity deficit includes any nonuniformity of the odd marginal. The conditional excess $`d_i=H(X\mid Z)+a(1-2b)-v`$ at site $i$ is $`D-D_0-D_E-D_O`$.

Take two independent words and let $S$ be their bitwise difference. Reveal $S$ first and then both letters at each site in the chosen order. Let $`J_i`$ be $`H(S_i)`$ plus the conditional entropy of the current letter pair given all masks and both pasts. We have $`2H(q)\le\sum_i J_i`$. We will obtain a price $`0\le c_i\le.455`$ depending only on the site marginal such that

```math
J_i+2a(1-2b)-2v\le c_i d_i . \qquad (5)
```

Choose those prices before ordering the sites and order by **increasing** price. Every nonempty prefix has cumulative conditional excess at least $s$ by the pinning argument. Hence summation by parts gives

```math
2s\le\sum_i c_i d_i =c_n s-\sum_{i=1}^{n-1}(c_{i+1}-c_i)\sum_{j=1}^i d_j\le .455 s,
```

a contradiction. It remains to prove (5) with prices independent of the order.

### Two binary entropy facts

For independent signs with mismatch probability $u$ the sum of their entropies is at most

```math
g(u)=2 B\left(\frac{1-\sqrt{|1-2u|}}{2}\right).
```

Indeed $`C-B((1-x)/2)=\sum_{k\ge1}x^{2k}/(2k(2k-1))`$ by integrating the log series, with endpoints by continuity. Apply arithmetic-geometric mean termwise to the two sign means, whose product is $`1-2u`$. Moreover $`g-B/3`$ is concave. For $`u\lt 1/2`$ put $`y=\sqrt{1-2u}`$. Then $`g'=2\,\mathrm{atanh}(y)/y`$ and

```math
\frac{g''}{B''} =\frac{1+y^2}{2}\frac{y-(1-y^2)\mathrm{atanh}(y)}{y^3}\ge\frac13
```

by the positive series in the numerator starting at $`2y^3/3`$. Use symmetry on the other side and the downward derivative jump at the midpoint.

Also, as a function of $`w=\sqrt{x(1-x)}`$, $`B(x)`$ is convex, and as a function of $`w^2`$ it is concave. Indeed with $`y=\sqrt{1-4w^2}`$ the second derivative in $w$ is $`4(\mathrm{atanh}(y)-y)/y^3`$ and the derivative in $`w^2`$ is $`2\,\mathrm{atanh}(y)/y`$, decreasing with $`w^2`$. The chord gives $`B(x)\le2Cw`$. In particular for two distributions $`P,Q`$ with affinity $`A(P,Q)=\sum_j\sqrt{P_jQ_j}`$, their average divergence to their midpoint satisfies

```math
\mathrm{JS}(P,Q)\ge C(1-A(P,Q)).
```

This follows by applying the chord to $`P_j/(P_j+Q_j)`$ with weight $`(P_j+Q_j)/2`$.

### How much entropy remains after revealing the mask?

At the current site write

```math
w=2eb,\quad A=e^2-\sum_j x_j^2,\quad O=b^2-\sum_j y_j^2,\quad T_2=A+O, \qquad K(A,O)=h(T_2)+T_2\big(\ln6+g(O/T_2)\big).
```

These are the probabilities of opposite parities, distinct even letters and distinct odd letters, followed by the total probability of two flips and its entropy budget. Put

```math
F=h(w)+w(\ln8+H(r))+K(A,O)+2\sum_j p_j h(p_j) +2a(1-2b)-2v . \qquad (6)
```

We will prove $`J_i+2a(1-2b)-2v\le F-c(D_0+D_E+D_O)`$ for a range of $c$. Here are the three mask cases. All conditional entropy costs are multiplied by their event probabilities.

**No flips.** The common letter has unnormalized masses $`p_j^2`$. Including the mask event cost, this costs at most $`\sum_j h(p_j^2)=2\sum_j p_j h(p_j)`$. Retain as a saving the information from the two pasts about the common parity given no flips. This follows by revealing the parity before the letter identity.

**Two flips.** There are three such masks. The agreement bit and the parity of the two changed bits specify the unordered pair at that site given the mask. Their mismatch means that both letters are odd. Given the entire mask and both pasts these two signs are independent. Indeed the conditional weight of the first word $x$ at mask $s$ is proportional to $`q(x)q(x\oplus s)`$. In sign coordinates every quadratic edge between an agreeing and a disagreeing bit cancels. Thus the two groups are independent, still so after pinning earlier bits. The assertion extends to positive-probability events in the closure by continuity.

Use the bound $g$ on these two signs, then $C$ for the order bit. With mask entropy this costs at most $`K(A,O)`$. By concavity of $`g-B/3`$, averaging the conditional mismatch probabilities saves at least one third of the information about the common parity from both pasts given the two-flip event. Conditioning on the full mask can only improve this saving. We also retain the order saving, conditioning the order bit on the unordered pair and both pasts.

**Opposite parities.** There are four masks. Reveal which word is even, then the even letter, which determines both. The mask and order cost at most $`h(w)+w\ln8`$. Retain the order saving due to both pasts. The letter costs at most $`wH(r)`$, with two useful improvements given below.

### Charging uncertainty of parity

Write $`U,U'`$ here for independent copies of $`U_Z`$, and assume $`b\gt 0`$. Set

```math
L=2ebC,\qquad x=\frac{(\mathbb E\sqrt{U(1-U)})^2}{eb}\in[0,1], \qquad G=\min\{L/2,\ h(e^2/4)+h(b^2)-h(e^2/4+b^2)\}.
```

The opposite-parity order saving is at least $`L(1-x)`$. In fact with pasts fixed the probabilities of the two orders are proportional to $`U(1-U')`$ and $`(1-U)U'`$. Apply the binary entropy chord to the conditional order, multiply by the sum and average.

On the two same-parity events combined, the entropy of the common parity given the event type is at least $G$, including event weights. Both even masses $`\sum_j x_j^2,A`$ are at least $`e^2/4`$, by Cauchy–Schwarz and the atom cap in (4), respectively. The two odd masses total $`b^2`$. The function $`h(u)+h(v)-h(u+v)`$ increases in $u$ and is concave in $v$ with value zero there at zero. This proves the lower bound by putting all odd mass on one event. After the two pasts are revealed the combined entropy is at most $`Lx`$. Indeed forget which same-parity event occurred and apply the chord now to $`UU'`$ and $`(1-U)(1-U')`$. Consequently the parity savings are at least

```math
L(1-x)+\tfrac13(G-Lx)_+.
```

By convexity in the square root variable above, $`D_0\le B(b)-B(r_x)`$, where $`0\le r_x\le1/2`$ and $`r_x(1-r_x)=ebx`$. This upper bound is convex in $x$. Compare at $`0,G/L,1`$ and interpolate on both segments. Thus the savings cover $`cD_0`$ whenever

```math
c\le c_P=\min\left\{\frac{L+G/3}{B(b)},\ \frac{L-G}{B(b)-B(r_{G/L})}\right\}. \qquad (7)
```

The denominator is positive since $`G/L\le1/2`$. At $`b=0`$ simply take $`c=0`$.

### Charging uncertainty of identities

For the order saving at two flips, use only even-even pairs. Work from the two pasts before conditioning on a local mask. Given even-even and the two histories, the letter laws are independent, with conditional vectors $`P,Q`$ which themselves are independent draws from the law of $`r_Z`$ under $`\mathbb E_E`$. For each distinct unordered pair subtract the actual order entropy from the fair-bit budget and weight by its probability. The result summed over pairs is $`\mathrm{JS}(P\otimes Q,Q\otimes P)`$ since swapping interchanges the two weights and diagonal terms contribute zero. Hence the saving is at least

```math
e^2 C\,\mathbb E(1-A(P,Q)^2) \ge e^2 C\,\mathbb E(1-A(P,r)^2)\ge X D_E,\qquad X=e C\,\frac{1-2m/e}{\ln((e-m)/m)} . \qquad (8)
```

Squared affinity is concave in its second argument by expanding into geometric means. For the last inequality apply [Diaconis and Saloff-Coste, Theorem A.1, pp. 747–748](https://pi.math.cornell.edu/~lsc/papers/log-aoap.pdf#page=53) to $`\sqrt{P_j/r_j}`$ under $r$. Their complete refresh chain has Dirichlet form equal to variance and least mass $`m/e`$. The variance here is $`1-A(P,r)^2`$, and the entropy of the square is $`D(P\Vert r)`$.

For opposite parities, the letter budget $`wH(r)`$ can be reduced by at least

```math
\max\{2bD_E,\ YD_O\},\qquad Y=4\max\{2m,.354-b/2\}. \qquad (9)
```

For the first bound retain the even history and forget the mask beyond the parity difference. For the second retain the odd history and forget the even history, keeping the local mask. After a fixed odd translation identify each alphabet with the group of even words. Conditional on the order, and with only the odd history kept, the letters are independent with laws $`r,o_Z`$. Their difference has law $`r*o_Z`$. The remaining letter entropy averaged over the local mask is $`H(r)+H(o_Z)-H(r*o_Z)`$. Compared with $`H(r)`$ this saves at least $`(1-\eta)(2C-H(o_Z))`$, where $`\eta`$ is the maximum TV distance between translates of $r$.

Indeed this channel fixes the uniform law and contracts relative entropy by at most $`\eta`$. For a direct proof, for any two input laws $`P,Q`$ and $`t\gt 0`$ the common mass of the positive and negative parts of $`P-tQ`$, meaning the smaller of their two masses, contracts by that factor. Cancel equal amounts from the two sides after applying the channel, since any two output mixtures of rows have TV at most $`\eta`$. The smaller mass before applying it is $`\sum_j(P_j-tQ_j)_+-(1-t)_+`$. Its integral against $`dt/t`$ is $`D(P\Vert Q)`$ by scalar integration for positive $Q$ (subtract the linear term at ratio one before summing). This proves the claim. For four letters, $`\eta`$ is at most one minus twice the sum of the two smallest masses of $r$, by testing subsets of sizes one, two and three. In the unnormalized even vector those two smallest masses sum to at least $`\max(2m,e-2(.323-b/4))`$ by (4). Multiplying the saving by $w$ and averaging gives (9).

Combining (8) and (9) covers $`c(D_E+D_O)`$ when $`c\le Y`$ and $`c(Y+2b)\le(X+2b)Y`$. Use weights $`1-c/Y,c/Y`$ on the two alternatives in (9). Together with (7), this proves the asserted bound after (6) for any price satisfying

```math
0\le c\le\min\left\{.455,c_P,Y,\frac{(X+2b)Y}{Y+2b}\right\}. \qquad (10)
```

All of these limits depend only on the one-site marginal. It suffices to find such a price with $`F-cD\le0`$.

### Reduction of the scalar bound to two variables

Hold $`b,m,c`$ fixed. We claim $`F-cD`$ is bounded above by its value at even masses $`(m,t,t,t)`$ and odd masses $`(b/4,b/4,b/4,b/4)`$. At that vector write

```math
A_0=6t(m+t),\quad O_0=3b^2/4,\quad T_0=A_0+O_0,\quad s_0=O_0/T_0.
```

By (4), $`A_0\ge2e^2/3\gt O_0`$. The function $K$ is concave by the perspective of $g$. At the indicated vector use its tangent with slopes

```math
k=\ln(6/T_0)-1+g(s_0)-s_0g'(s_0),\qquad l=k+g'(s_0).
```

When $`b=0`$ use the restriction to $`O=0`$ and omit the odd comparisons. Concavity and $`g(0)=0`$ give $`k\ge k_0=\ln(8/(e^2+b^2))-1`$ since $`T_0\le3(e^2+b^2)/4`$. Also $`l\ge\ln(8/b^2)-1`$ when $`b\gt 0`$. Indeed $`g-B`$ is nonnegative and increasing for $`0\lt s_0\lt 1/2`$, since $`2\,\mathrm{atanh}(y)/y\ge2\,\mathrm{atanh}(y^2)`$ with $`y=\sqrt{1-2s_0}`$. Thus $`g+(1-s_0)g'\ge-\ln s_0`$.

After this tangent substitution the dependence on each odd atom is $`\psi(x)=-2x^2\ln x-lx^2`$. Its tangent at $`b/4`$ dominates it on the nonnegative axis. In fact $`\psi''=-4\ln x-6-2l`$ changes sign once from positive to negative, is negative at $`b/4`$, and the tangent intercept there is $`(b/4)^2(2\ln(b/4)+2+l)\ge0`$. This proves the claim first on the concave part and then on the convex part by the two endpoints.

The dependence on each even atom becomes

```math
\phi(x)=-(2x+2b-c)x\ln x-kx^2 .
```

Keep one atom $m$ fixed. The other three have mean $`t\ge e/4`$, and are each at least $`x_0=.177-b/4`$ since the two smallest sum to at least $`.354-b/2`$. On the positive axis

```math
\phi''(x)\le Z(x)=-4\ln x-6-2k_0+\frac{(.455-2b)_+}{x}.
```

This bound is convex and decreasing. For $`x\ge x_0`$, Taylor's formula with integral remainder and the chord of $Z$ between $t$ and $x$ give

```math
\phi(x)-\phi(t)-(x-t)\phi'(t) \le \frac{(x-t)^2}{6}\big(2Z(e/4)+Z(x_0)\big)\le0 .
```

The last scalar sign is checked below. Summing the two sets of supporting lines proves the claim, as all replacements are exact at the comparison vector.

### Outward certificate

At the comparison vector let $`R=h(m)+3h(t)-h(e)`$, $`w=2eb`$ and define

```math
\begin{aligned} F_0&=h(w)+3Cw+2bR+K(A_0,O_0)\\[0pt]
&\quad +2\big(mh(m)+3th(t)+bh(b/4)\big)+2a(1-2b)-2v,\\[0pt]
D_*&=h(b)+2bC+h(m)+3h(t)+a(1-2b)-v . \end{aligned}
```

The [required interval check](j20-depend-parity-interior.py) proves that for each point of (4) with $`4m\le e`$ there is a $c$ in (10) satisfying

```math
F_0-cD_*\le0 . \qquad (11)
```

Here is the verification procedure. All displayed decimal endpoints in this proof are exact rationals except stated approximations. Intervals are closed with integer endpoints scaled by $`10^{24}`$, products and reciprocals rounded out and square roots bounded by integer square root. Logs at endpoints use correctly rounded Decimal log at precision 56. The arguments lie between $`10^{-24}`$ and $`10^{24}`$, so even after rescaling and truncation the two-unit padding suffices. The certificate also verifies $`0.36260687094\lt R_*\lt 0.36260687095`$. The program uses floating point only for printing. Iterating the monotone fixed-point equation encloses $z$. The sign of $`2Z(e/4)+Z(x_0)`$ uses 370 intervals of width $`.001`$.

For a box in $`b,m`$ choose a **constant** price by the lower endpoint of (10), with zero as a fallback. In $X$ the function $`(1-2r)/\ln((1-r)/r)`$ increases up to $`1/2`$ by the series for $`\mathrm{atanh}`$. Use the lower endpoint for $`r=m/e`$. No derivative of the price is taken. Write $`J=F_0-cD_*`$ and $`f(x)=x(2\ln x+1)`$. For the centered enclosure the two partial derivatives are

```math
\begin{aligned} J_b&=2(e-b)(\ln(8/w)-1)+2R+2b\ln(t/e)\\[0pt]
&\quad+2(t-e)k+3bl/2+2f(t)-2f(b/4)-4a-c(\ln(4t/b)-2a),\\[0pt]
J_m&=(2b-c)\ln(t/m)+2k(t-m)+2(f(t)-f(m)). \end{aligned}
```

At $`b_*,m_*`$ both $`D_*`$ and $`F_0`$ vanish exactly. For the latter, the original one-site independent pair saturates (6). On opposite parity masks the odd letter is uniform, making the mask uniform independently of the even letter and order. Each two-flip mask has the same probability. The four unordered pair weights at a fixed such mask are proportional to $`1,z^4,z^2,z^2`$, with the first two on the matching diagonal of the two signs. After simultaneous sign reversal if necessary these weights factor into two equal-bias binary laws, giving equality in $g$, and the order is fair. With one constant price on the corner rectangle $`0\le m-m_*\le10^{-9}`$, $`-5\cdot10^{-9}\le b-b_*\le32\cdot10^{-9}`$ the derivative $`J_m+\lambda J_b`$ is strictly negative for every $`-5\le\lambda\le32`$. This proves (11) on the admissible part by the ray from equality.

On the remainder, start with $`0\le b\le .37`$ and $`m_*+10^{-9}\le m\le1/4`$. Intersect the first coordinate interval with the bounds from (4) and $`4m\le e`$ using the full second interval. The script either proves negativity directly, uses the midpoint value plus enclosed gradient times displacements, or bisects the longest side. Boxes with an uncertain branch of $g$ are split before evaluating it. The replay discards 241 empty boxes and verifies 196 direct and 6,340 centered boxes at maximum depth 48. This proves (11), hence (5) and (2). No numerical optimizer or estimate at a finite set of representative laws is a premise.

## From information to fixed-error communication

For achievability, draw independent translations from the even group at each site. The one-letter information density for this channel is bounded and has mean $`C R_*`$. At any rate above $`R_*`$ the expected TV error of a uniform empirical menu tends to zero exponentially, by [Cuff, Corollary VII.2, equations (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16) with a linear information-density slack and the bounded-sum tail bound. Fix a successful list. This uses no common random seed during simulation.

Here are details of the robust converse, applying the [normalized power argument](../information-dec20/i20-mix-weak.md#turning-small-divergence-per-triple-into-exact-gibbs-comparisons) to the new supporting line. If a sequence of mixtures $Q$ has overlap $`\omega=\sum\min(P^n,Q)=\exp(-o(n))`$, normalize this minimum by $`\omega`$ and extend to the label by the mixture posterior. The word marginal has divergence to $`P^n`$ at most $`\ln(1/\omega)=o(n)`$. Its entropy is $`nH(P)+o(n)`$ and its expected sign sum $`3n/4+o(n)`$ by the marginal divergence bound, Pinsker and the bounded one-site log mass. The expected divergence from the word law $u$ given a label to its component $q$ is at most the same $`\ln(1/\omega)`$ by the joint chain rule. Positive approximations suffice, with total additional expected divergence at most one by finite support and absolute continuity.

Write $`n\eta`$ for this last average divergence after approximation. Use $`\delta=\sqrt{\eta+1/n}`$ and $`t=1-\delta`$. The average divergence to the normalized power $`q_t\propto q^t`$ is at most $`n(\eta+3C\delta)`$ by concavity. In uniform random order pin a prefix of length uniformly chosen from zero through $`\lceil n\sqrt\delta\rceil-1`$ under $u$. The mean next-letter divergence to the corresponding conditional of $`q_t`$ is $`o(1)`$ by the chain rule. The next site is uniform among the remaining sites. Thus the conditional expected sign sums under the two laws differ by $`o(n)`$ in mean absolute value by Pinsker. Powers commute with pinning and the remaining proposal is quadratic.

For each record let $`u',q'`$ be the original conditionals and $`f(s)=D(u'\Vert q'_s)`$ with normalized powers on the remainder. Convexity of the log normalizer gives

```math
H(q'_t)=H(u')+f(t)-tf'(t)\ge H(u')-\frac{t}{1-t} f(1).
```

The mean of $`f(1)`$ is at most $`n\eta`$ by the original chain rule. Thus after averaging, the entropy loss is $`o(n)`$, including the cost of the prefix. Apply (2) on each remainder. It follows that the mean entropy conditional on the label is at most $`n(v-3a/4)+o(n)`$. The label entropy is at most $`\ln M`$, so $`\log_2 M\ge n R_*-o(n)`$. A fixed gap below this rate must give exponentially small overlap, since otherwise there would be a subsequence with subexponential overlap.

## Comparisons and scope

The comparison is between unrestricted cross edges in the conditional visible law and a repeated one-letter synthesis channel. Cuff supplies the upper direction for a chosen channel. The entropy inequality (2) excludes every alternative channel in this family, including components with dependence and arbitrary leakage. [Houdayer, section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2) uses the related two-copy cancellation for cluster moves. The complete-graph log-Sobolev theorem supplies only the even identity estimate. The proof here combines these inputs with parity conditioning, opposing indicator tilts and an interval-certified comparison at the interior optimum. No literature priority claim is made.

The [positive-bias check](../information-dec20/i20-check-positive.md) proves a slope of $`3/8`$ in nats. At sign mean $`3/4`$ its corresponding lower bound after subtracting $`C-B(1/8)`$ is negative. The [weak-bias note](../information-dec20/i20-mix-weak.md) gives the one-letter candidate curve and a small-divergence reduction. Its through-origin slope problem and the reverse-second-moment resource remain separate. The [legal-only affinity](j20-depend-parity-rate.md) and [weighted check](j20-check-weighted-face.md) concern zero odd mass. Applying a legal-only argument after disclosing every parity pattern spends information on a linear number of random signs. Here their conditional entropy and both within-parity identity costs are retained. This settles an exponential label comparison for a positive law. Changing the noise level requires a new supporting line and a valid scalar comparison, and auxiliary sites can break the mask argument. No learning, computational or exact zero-TV list-size conclusion follows.

## Verification

The [Lean file](j20-depend-parity-interior.lean) checks the indicator tilt cancellation, the cone implication, the identity price combination, chord interpolation, the sorted prefix inequality and its contradiction at positive excess. For the last two extend the gains by zero and the prices constantly. Lean 4.19.0 at trust zero reports only propositional extensionality, classical choice and quotient soundness. The chain identities, conditioning, entropy and calculus arguments, interval program and channel conversion are outside Lean. The scalar certificate is essential. A failure in (7)–(11) or in the assignment of the two separate order savings would reopen the converse.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-parity-interior.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-parity-interior.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
