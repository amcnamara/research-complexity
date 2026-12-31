# Exact conditional information and a sharper cover price

This strengthens the [row price](menu.md) and [fixed-size price](caps.md). It also determines the least conditional common information over completions in the selector experiment below. The sharpness concerns this information quantity. The nonnegative rank can be larger. All information is in nats.

## The rate

Let $0\lt\epsilon\lt1$ be the reference gap after making the disjoint value one. Set $x=\sqrt{\epsilon}$ and

```math
 \begin{aligned}
 \phi(y)&=\tfrac12\big((1+y)\ln(1+y)+(1-y)\ln(1-y)\big),\\[0pt]
 R(z,x)&=z\phi(x)-\phi(zx) \qquad(0\lt z\lt1),\\[0pt]
 z_*&=\tanh(\phi(x)/x)/x,\qquad
 F=\ln\cosh(\phi(x)/x),\qquad
 \tau=-\frac{\ln(1-\epsilon)}{2\epsilon}.
 \end{aligned}
 \qquad (23)
```

Use continuous values for $\phi$ at the endpoints. Since $`\phi'(y)=\tanh^{-1}y`$ increases strictly on $(0,1)$, $0\lt\phi(x)/x\lt\phi'(x)$. Consequently $`z_*`$ lies in $(0,1)$ and maximizes $R$. The identity $`\phi(y)=y\phi'(y)+\tfrac12\ln(1-y^2)`$ gives $`R(z_*,x)=F`$.

Take a family $\mathcal F$ of rows on $k$ bits. Assume the disjoint entries are positive and constant on each retained row. Scale these entries to one, obtaining $M$. Let $\pi$ choose each row bit independently with probability $`z_*/2`$. Conditional on $A$, draw $B$ outside $A$ by including each available bit independently with probability $`z_* /(2-z_*)`$. Define the individual gaps

```math
 \epsilon_{Aj}=1-\mathbb E_{B\mid A} M(A,B\cup\{j\})\qquad(j\in A).
```

A nonnegative factorization of width $r$ requires

```math
 \boxed{\displaystyle r\ge e^{k F}\sum_{A\in\mathcal F}\pi(A)
       \exp\left(\tau\sum_{j\in A}(\epsilon_{Aj}-\epsilon)\right).}
 \qquad (24)
```

In particular a row-constant shift $`\delta_A`$ gives $`\epsilon_{Aj}=1/(1+\delta_A)`$. The theorem allows negative individual gaps. A lower bound on their row average suffices. Use all the same columns within a group, even if some rows are discarded.

## Supporting plane for a nonnegative product

Use $J$ from [the original inequality (4)](bound.md) and $j(y)=J(1,y)$. For any $0\lt l\lt h$ write

```math
 \begin{aligned}
 \gamma&=\frac{j'(h)-j'(l)}{h-l},&
 \beta&=j'(h)+\gamma l=j'(l)+\gamma h,\\[0pt]
 \lambda&=j(h)+j(l)-\beta(h+l)+\gamma hl.
 \end{aligned}
```

Whenever $a,b,c,d\ge0$ and $ad=bc$,

```math
 \boxed{J(a,b)+J(a,c)\ \ge\ \lambda a+\beta(b+c)-\gamma d.}
 \qquad (25)
```

Equality holds at $(1,h,l,hl)$ and $(1,l,h,hl)$. The slopes are well defined since $j'(y)=\ln(2y/(1+y))$ and $j''(y)=1/(y(1+y))$ on the positive axis. In particular $\gamma\gt0$ and $\beta\lt\ln2$. For the latter, $\ln2-\beta$ is the secant slope of $y\ln(1+1/y)$ from $l$ to $h$. Its derivative is positive by $\ln(1+t)\gt t/(1+t)$ for $t\gt0$. This proves (25) at $a=0$ since $J(0,b)=b\ln2$.

Otherwise divide by $a$ and put $u=b/a$, $v=c/a$. The key is that the sum of deficits is convex in the **sum and product** of these ratios. Indeed, integrating logarithms explicitly gives

```math
 j(u)+j(v)=(2+u+v)\ln2-2
     -\int_0^1\ln\big(s^2+s(u+v)+uv\big)\,ds .
```

The endpoint at zero is integrable even if either ratio vanishes. Choose the unique real numbers $A,B$ satisfying $A+B=u+v-h-l$ and $lA+hB=uv-hl$. Then

```math
 \ln\frac{(s+u)(s+v)}{(s+h)(s+l)}
 \le \frac{(s+u)(s+v)}{(s+h)(s+l)}-1
 =\frac{A}{s+h}+\frac{B}{s+l}\qquad(s\gt0).
```

Integrating the inequality shows $j(u)+j(v)\ge j(h)+j(l)+A j'(h)+B j'(l)$. Substitute $j'(h)=\beta-\gamma l$, $j'(l)=\beta-\gamma h$ and multiply by $a$ to prove (25).

## Why this plane is sharp under selector conditioning

Start with all rows, constant disjoint entries one, single hits $1-\epsilon$ and any nonnegative completion. Multiply each cell by $`t^{|A|+|B|}`$ for $t=z/(1-z)$. This is a row and column scaling. Draw a cell with probability proportional to the resulting entry. Choose fair selectors $W$ independently, one per coordinate, and condition on the bit on the **unselected** side being zero at every coordinate. Given this event the selectors are still fair. The selected bits $U$ are independent Bernoulli of parameter $z$, independent of $W$.

A seed is a latent variable making the row and column independent before conditioning and independent of the selector experiment given the cell. This is [Braun and Pokutta, revision 5, Definitions 3.1 and 3.3](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=8) with the orientation of the selectors reversed. The seed contributes products on the entire matrix. Indeed, given its value, multiply the two conditional marginal probabilities by the total matrix mass and average against the seed law. Conversely a nonnegative decomposition supplies a seed by sampling proportionally to the terms in the cell. The condition on the seed preserves this posterior after imposing the event and selectors. All sums over seed values below can be integrated against the seed law since the cell sets are finite.

Normalize the scaled matrix by the factor $`(2/(1+t))^k`$, making its mean one under the **fair** experiment of [the row proof](bound.md#disjoint-sampling-and-the-information-charge). At a coordinate the four corner means, averaged over the other fair selectors and bits, are

```math
 (a,b,c,d)=\frac{2}{1+t}\big(1,t,t,t^2(1-\epsilon)\big).
```

Set $h=t(1+x)$, $l=t(1-x)$, $H=j(h)+j(l)$. For each product fix the other selectors **before** averaging their bits so that (25) applies. Sum the linear right side and average over the other fair selectors. The conditional entropy deficit of the free bit given the selectors and seed is at least $H/(2(1+t))$, by the same factor $1/4$ in [the corner calculation (5)–(6)](bound.md). Without the seed the free bit already has deficit $j(t)/(1+t)$ from $\ln2$. Subadditivity given selectors and seed, and independence before revealing the seed, therefore give conditional information at least

```math
 k\,\frac{H-2j(t)}{2(1+t)}=k R(z,x).
 \qquad (26)
```

The equality follows by expanding $j$ and using $(1+h)/(1+t)=1+zx$, $(1+l)/(1+t)=1-zx$.

For equality take the completion with entries $`(1-\epsilon)^{|A\cap B|}`$. On each scaled one-bit matrix use the decomposition

```math
 \begin{pmatrix}1&t\\t&t^2(1-\epsilon)\end{pmatrix}
 =\frac12\begin{pmatrix}1&l\\h&hl\end{pmatrix}
 +\frac12\begin{pmatrix}1&h\\l&hl\end{pmatrix}.
```

Take products across coordinates. Both terms attain (25) and the conditional free bits are independent given all selectors and seed labels. Every inequality in (26) is then exact. This proves the minimum over completions and seeds. At $\epsilon=1$ take the limit in the lower bound, keeping the actual single-hit entry zero throughout. The term with $-\gamma d$ can only improve when the actual entry is smaller than the reference. The same decomposition with $l=0$ gives equality. At $\epsilon=0$ the all-ones completion suffices.

For $z=1/2$ there is no scaling, so (26) is in the exact conditioning of [Theorem 4.1 and Proposition 4.3](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=11). The two-product construction comes from that proposition. It already gives the matching upper asymptotic at small gap and the exact endpoint at gap one. The lower bound (25) makes this construction optimal throughout the interval. In bits the minimum at $z=1/2$ is $`k(\epsilon/(8\ln 2)+O(\epsilon^2))`$ as the gap tends to zero. The optimization in (23) uses a different, scaled matrix while preserving nonnegative rank.

## Retaining arbitrary rows and groups

First take a general $0\lt z\lt1$, $t=z/(1-z)$ and use $`\pi_z`$ with row bias $z/2$. Let $`K_z`$ be the selector channel given the row. It chooses the row side surely on the row, and independently with probability $1/(2+t)$ off it. The column outside the row has independent inclusion probability $t/(2+t)$. The law $`K_z\pi_z`$ is fair.

For any row law $\mu$ on the retained family use the normalized factors of

```math
 N(A,B)=\frac{\mu_A}{\pi_z(A)}
        \left(\frac{2}{1+t}\right)^k t^{|A|+|B|}M(A,B).
```

Use zero extension on the discarded rows. All factors remain products. On the fair-selector, fair-bit base experiment the tilted law has row marginal $\mu$ and exactly the channel and column law just described. Write $`p_j=\Pr_\mu(j\in A)`$, $`p_0=z/2`$. For this paragraph let $`\epsilon_{Aj}`$ use the column law at $z$. The four total corner means for coordinate $j$ are

```math
 a=\frac{4(1-p_j)}{2+t},\quad c=ta,\quad b=4p_j,\quad
 d=4t\sum_{A\ni j}\mu_A(1-\epsilon_{Aj}).
```

Indeed $b/4$ is the mass of a row hit, and the two disjoint states off the row have masses $a/2,c/4$ in ratio $2:t$. For the hypothetical hit the ratio to the row-only state picks up the factor $t$ and the normalized singleton value.

The log likelihood ratio to the fair base equals $`\ln(\mu_A/\pi_z(A)) + k\ln(2/(1+t))+|U|\ln t`$ at positive mass. Given the actual selector marginal, subtract its relative entropy to the fair law as in (5). Combining (25) with the deficit calculation gives

```math
 \begin{aligned}
 \ln r+\mathcal D_z(\mu)
  &\ge\sum_{j=1}^k\left((1-p_j)L_0+p_j L_1
     +t\gamma\sum_{A\ni j}\mu_A(\epsilon_{Aj}-\epsilon)\right),\\[0pt]
 \mathcal D_z(\mu)
  &=D_{\rm KL}(\mu\Vert\pi_z)-D_{\rm KL}(K_z\mu\Vert K_z\pi_z),\\[0pt]
 L_0&=\frac{\lambda+t\beta-t\ln t}{2+t}+\ln\frac{1+t}{2},\\[0pt]
 L_1&=\beta-\gamma t(1-\epsilon)-\ln t+\ln\frac{1+t}{2}.
 \end{aligned}
 \qquad (27)
```

In particular off the row the free bit has mean $t/(2+t)$, which accounts for the $\ln t$ term in $`L_0`$. Insert $`p_j=p_0`$ and the reference gap to obtain $`(1-p_0)L_0+p_0 L_1=R(z,x)`$ from (26). Also

```math
 L_1=\frac{d}{dt}\left(\frac{H-2j(t)}2\right)
    = R(z,x)+(1+t)\frac{d}{dt} R\left(\frac{t}{1+t},x\right).
```

For the first equality use $j'(h)=\beta-\gamma l$, $j'(l)=\beta-\gamma h$. At $`z=z_*`$ the derivative of the rate vanishes, so **both** row costs equal $F$. Moreover

```math
 t\gamma=\frac{\phi'(x)-\phi'(zx)}{x}
         =\frac{\phi'(x)-\phi(x)/x}{x}=\tau
 \qquad (z=z_*).
```

Now drop the nonnegative selector dividend $`D_{\rm KL}(K_z\mu\Vert K_z\pi_z)`$ and optimize $\mu$ by [the row optimization (7)](bound.md). This proves (24).

One may instead keep the dividend and average (27) over a group $G$ chosen from the row. With group-dependent scores, row marginal $\mu$ and $`z=z_*`$ this yields

```math
 \mathbb E\ln b_G\ge kF+
   \tau\,\mathbb E\sum_{j\in A}(\epsilon_{AjG}-\epsilon)
   -\mathcal D_z(\mu)-I(A;G\mid W).
 \qquad (28)
```

The channel $`K_z`$ is common and independent of the group conditional on the row. Use $`K_z`$ throughout (28), including when evaluating the information term. Reusing the fair-bit channel of (17) here would be incorrect.

If a menu of total cover weight $L$ retains rows of $\pi$ mass $\eta$ with average gap at least $\epsilon$ per covered row, then $`Lb\ge e^{kF}\eta`$ by (24), with $b$ the maximum group width. Fractional and overlapping menus pay as in [the count price (19)](menu.md). In [the support test (20)](menu.md) for a common translation one can replace $`P_A^*`$ by $`e^{k F-\tau\epsilon |A|}\pi(A)`$ and $`d_A`$ by $`\tau|A|`$. This follows by substituting the shifted gap in (24). Exact zero singleton rows admit the limit $\epsilon\uparrow1$ in (24) by dropping the nonnegative excess term before taking the limit. In this case $`z_*=3/5`$ and $`e^F=5/4`$. Known rectangle estimates for the complete zero pattern are stronger.

## Fixed sizes with arbitrary disjoint heights

Use [the proof of (9)](caps.md). To avoid conflicts, write $`h_A,d_A`$ for the two clipped means there, $`\pi_0`$ for the joint size probability, $`m_A,n_A`$ for the means of the sum of capped products and $u,v$ for the sizes. The label charge (11) is unchanged. Replace (4) by (25). The sums of the $00$, $10+01$ and $11$ corner means over all coordinates are respectively $2(k-u-v)$, $4(u+v)$ and $`8\Lambda\mathbb E_\mu(n_A/m_A)`$ by the same counting. Thus both (9) and [the optimized column test (22)](menu.md) hold with the substitutions

```math
 \Gamma'=\tfrac12(k-u-v)\lambda+(u+v)\beta,\qquad
 \Lambda'=2\gamma\Lambda.
 \qquad (29)
```

The cap and the trimming cost in (21) are unchanged. One may use any $0\lt l\lt h$ in (29). The original (9) is the limiting choice $h,l\to1$.

For $u=v$ with $z=2u/k\lt1$, take $t=z/(1-z)$, $l=t(1-x)$ and $h=t(1+x)$. Write $\bar h,\bar d$ for global means of the clipped values. If $\bar h\gt0$ and $\bar d\le(1-\epsilon)\bar h$ then

```math
 \boxed{\displaystyle
 r\ \ge\ \frac{\bar h}{2(k+1)^4(2u+1)}\exp(k R(z,x)).}
 \qquad (30)
```

Indeed $`\Lambda=u^2/(k-2u+1)\le kt^2/(4(1+t))`$, so $\Gamma'-\Lambda'(1-\epsilon)\ge kH/(2(1+t))$. The probability of union size $2u$ under the fair base is at least $\exp(-kj(t)/(1+t))/(k+1)$. To see this, tilt the union bits from fair to probability $z$. The target count is a mode, hence has probability at least $1/(k+1)$. Undoing the tilt on that count gives the displayed factor. The central split given the union costs at most a further factor $2u+1$. Apply Jensen as in (10), multiply by $`\pi_0/C_k`$ and use (26). This leaves the same exponential rate as under the complete product law. The endpoint with zero mean on single hits follows by taking a limit. For arbitrary families of retained rows at these sizes one can zero the missing rows and use the full size law, including their lost mass in $\bar h$.

## Numerical consequence at unit residual

For $\epsilon=1/2$, $F/\ln2$ is about $0.1077112$, strictly above $3/28$. Indeed let

```math
 a=\sum_{i=1}^4\frac{2^{-i}}{2i(2i-1)}.
```

Integrating the positive power series of $\phi'$ gives $\phi(1/\sqrt2)\gt a$. The series for the hyperbolic cosine yields $`e^F\gt 1+a^2+a^4/6`$. The last quantity raised to power 28 exceeds eight by rational arithmetic. Thus (24) gives $`b\ge D^{3/2}`$ for sufficiently large $n$ with one group on all nonempty rows and $`k=\lceil14\log_2 D\rceil`$. With $`k=\lceil24\log_2 D\rceil`$ it allows $L\le D$ and $`\eta\ge D^{-1/14}`$. The strict exponent absorbs the polynomial divisor in (30) for the same budgets if the two sizes are the nearest integers to $`kz_*/2`$, $\bar h\ge\eta$ and $\bar d\le\bar h/2$ in the combined table of width at most $Lb$. For a combined table here assign each retained row to one integral group, extend factors by zero and use the total width budget in the cap. Continuity gives the limiting exponent. No size restriction is needed in (24).

## Coverage

[Sharp.lean](Sharp.lean) at `147440817f078eb082be8d2476fffc8c889128c8` proves (25) for real entries including zeros using primitives of logarithms. The product averaging, information comparison, sharpness construction, change of measure, rates and geometric transfers are hand proofs. [sharp.py](sharp.py) verifies the rational threshold and numerically tests 48,020 products, 80 joint laws with equality in (26), 64 perturbed laws with unequal shifts and additional single-hit errors, and 2,976 fixed-size estimates. The numerical tolerance is $10^{-9}$. See the handback for the separate spike control, source comparison and full replay.
