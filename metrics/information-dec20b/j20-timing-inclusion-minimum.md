# The minimum forward budget for every finite report channel

TIMING · `j20-timing-inclusion` · 20 December 2026 · using [noisy precursor observations](j20-timing-inclusion-precursor.md) at `31d30905a` and [uniform coverage](j20-timing-inclusion-uniform.md) at `eca65428b`

**At the minimum feasible forward budget the reverse price is determined by how much input-independent output mass can be removed without raising the residual information above capacity. For every fixed finite channel a single positive overlap threshold gives receiver-to-wire inclusion from this minimum up to any fixed distance below capacity.** The capacity-maximizing input can be singular or nonunique.

## Model and result

Alice knows any input word for the finite report channel $K$. Bob knows any request word of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Bob sends one word, Alice replies once and Bob reports independent draws from $K$ on requests with dummies elsewhere. There is no preliminary header or other observation. Independent shared coins are unlimited and private tapes independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at every word pair uniformly, taking one minus TV of the entire report after averaging coins.

Use closed limiting upper rates in bits per site. At forward price $f$ let $`w_\beta`$ denote the least reverse rate with both lengths capped on every path, including framing. Write $`b_\beta`$ for the least $b$ with receiver information budgets $`(\beta b,\beta f)`$, reverse then forward. The recipient's input is fixed and that input, own tape and seed conditioned on. Each charge maximizes over the fixed value and priors on the sender's word.

Write $`C=\max_a I_a(K)`$ for capacity and assume $`C\gt0`$, since a constant channel costs zero. Use binary entropy $h$ and extend channel information $`I_a`$ and capacity to matrices with common row sum by multiplying their values after normalization by that row sum. At zero mass both values are zero. Use $`K-m`$ to mean subtracting the same nonnegative vector $m$ from every row. Define

```math
 \begin{aligned}
 T_*&=\max\{\textstyle\sum_y m_y:\ 0\le m_y\le \min_x K_x(y),
                    \quad C(K-m)\le C\},\\[0pt]
 P(T)&=h(\rho(1-T))-\rho h(T),\qquad R_*=P(T_*).
 \qquad (1)
 \end{aligned}
```

Then for **all** overlaps and each fixed $`\epsilon\gt0`$ respectively,

```math
 \begin{aligned}
 w_\beta(\rho C)&=b_\beta(\rho C)=R_* &&(0\lt\beta\le1),\\[0pt]
 w_\beta(f)&\le b_\beta(f)
 &&(\rho C\le f\le C-\epsilon,\quad 0\lt\beta\le\beta_0(K,\rho,\epsilon))
 \qquad (2)
 \end{aligned}
```

for some strictly positive threshold. The second bound concerns the same fixed lengths after division by overlap, without extra rate. No uniform block length is asserted across budgets. The small powers in this argument are for keeping the number of protocols bounded. No sharp exponent of convergence is intended.

## Prices used in the proof

With $`S\sim\mathrm{Bernoulli}(\rho)`$, let $`p=(p_0,p_1)`$ specify the input laws given membership. Use the tests from [the uniform comparison](j20-timing-inclusion-uniform.md#one-letter-tests-and-common-coding). A signal has membership posterior $q$ and potential response channel $D$ at each value, with $`\mathbb E q=\rho,\ \mathbb E qD=\rho K`$. Put

```math
 \begin{aligned}
 A&=h(\rho)-\mathbb E h(q),\qquad A_p=I(S;\text{signal}\mid X),\\[0pt]
 F_p&=\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)],\qquad
 t(p)=\tfrac12\sum_x\frac{(p_0(x)-p_1(x))^2}{p_0(x)+p_1(x)},\\[0pt]
 L_p&=\min_{F_p\le f}A,\qquad B(v)=\sup_{t(p)\le v} L_p,\\[0pt]
 r_0&=B(0),\qquad R=B(1),\qquad \Delta=R-r_0 .
 \end{aligned}
```

Null summands vanish. The input $X$ is independent of the signal given $S$. Since $t$ is convex, $B(v)$ equals the minimum raw price of a **single** experiment meeting all forward constraints on the ball. Recall from (3)–(5) of that comparison, with $`c=\rho(1-\rho)`$, $`H=h(\rho)`$ and $`b=b_\beta(f)`$,

```math
 \begin{aligned}
 r_0+\Delta^2/(4H)&\le b\le w_1\le R,\qquad B(v)\le b+2v\Delta,\\[0pt]
 A_p&\le(1-ct(p))A,\qquad b\ge\min_{F_p\le f} A_p+ct(p)r_0 .
 \qquad (3)
 \end{aligned}
```

For a feasible removal $m$ in (1) of mass $T$, mark requests independently with probability $`1-T`$, never nonrequests. Use the normalized residual channel on marks and the constant normalized vector $m$ elsewhere, with any constant if $`T=0`$. This meets the requested moment and all forward caps at $`f=\rho C`$, with price $`P(T)`$. This price decreases in $T$ by independent thinning of marks. Compactness gives the maximum in (1), strictly less than one for positive capacity.

Conversely any common law at that budget has $`\mathbb E qI_a(D)\ge \rho C`$ at a capacity prior $a$. Thus every nonrequested term vanishes even when $`p_0`$ is uniform. Every channel at $`q\lt1`$ is constant almost surely. The total requested share there and its mean output form a removal as in (1), because the remaining requested capacity is bounded by convexity on $`q=1`$. The indicator of $`q=1`$ gives a mark as above by postprocessing. Hence $`R(\rho C)=R_*`$. The [minimum-budget implication](j20-timing-inclusion-posterior.md#claims) at `7175416fc` gives the normalized receiver lower bound $`b_\beta(\rho C)\ge R_*`$.

For the wire lower bound at this budget use **near-independent** tests. Allow every input prior $`p_1`$ with $`p_0=(1-\gamma)p_1+\gamma u`$ for the uniform input $u$ and fixed $`0\lt\gamma\lt1`$. The wire lower bound at each test is $`\min_{F_p\le f} A_p`$. By the erasure bound $`A_p\ge(1-\gamma)A`$ since $`\mathrm{TV}(p_0,p_1)\le\gamma`$. The set of pairs is convex, so minimax gives one law with $`A\le w_\beta/(1-\gamma)`$ and all these forward tests. At a capacity input $`p_1`$ every unmarked channel must be constant since $`p_0`$ has full support. The requested tests range over every prior, so the removal is admissible. Send $`\gamma`$ to zero. This proves exact endpoint equality. The wire conditional bound and erasure comparison are [the separate tests and (2)](j20-timing-inclusion-scales.md#prices-and-quantifiers) at `ad90c5c00`.

## A quantitative removal test

Fix any capacity prior $`\pi`$ and put $`Q=\pi K`$. Remove unused columns. Then $Q$ is positive, $`d_x=D_{\rm KL}(K_x\Vert Q)\le C`$ on every row, with equality on the support of $`\pi`$. This follows by varying toward each row, with infinite inward derivative if an output were absent. Let $`\mathcal T=\{x:d_x=C\}`$ be the tight rows. Compare [Nakiboğlu and Cheng, v5, (27)–(32)](https://arxiv.org/pdf/2304.14219v5#page=5) for the entropy and divergence conventions and inequalities, here converted to bits. What we need is control after removing a common subprobability vector from all rows.

Suppose a single experiment satisfies, for small $`d\gt0`$,

```math
 \max_a\mathbb E q I_a(D)\le \rho C+d,\qquad
 \mathbb E(1-q)I_u(D)\le d.
 \qquad (4)
```

Then

```math
 A\ge R_*-O(d^{1/64}).
 \qquad (5)
```

All constants in this proof can depend on the fixed channel and density. To prove this, group together $`q\le1-d^{1/3}`$, calling it the low group. Its requested mass conditional on membership is $T$. Put $`B_x=\mathbb E[qD_x\,1_{\rm low}]/\rho`$. The low group has mean uniform-input information restricted to that group at most $`d^{2/3}`$. Pinsker on its rows and Cauchy therefore give

```math
 \max_{x,x'}\Vert B_x-B_{x'}\Vert_1=O(d^{1/3}).
```

Take $`m_y=\min_x B_x(y)`$. Its mass is $`T-O(d^{1/3})`$. The complementary matrix with rows $`K_x-B_x`$ has capacity at most $`C+d/\rho`$ by convexity on the high group. Hence

```math
 C(K-m)\le C+\delta,\qquad \delta=O(d^{1/6}).
 \qquad (6)
```

Here homogeneous mutual information is uniformly Hölder with exponent one half on these finite alphabets. Indeed the log terms of the common row mass cancel in the entropy difference and $`x\log x`$ is Hölder of this order. Restoring some subtracted mass can only decrease the capacity by convexity and homogeneity since the restored matrix has constant rows.

### Restore exact capacity

We show that losing only $`O(\delta^{1/3})`$ mass in (6) suffices to obtain exact admissibility. First set $`m_y=0`$ on columns not constant on the support of $`\pi`$. This costs $`O(\delta)`$. Indeed homogeneous information at $`\pi`$ is the sum of column contributions. When decreasing all entries in column $y$ by $l$, the derivative of that contribution in $l$ is

```math
 \log_2(Q_y-l)-\sum_x\pi_x\log_2(K_x(y)-l) .
```

Ignore zero-weight rows. On a removable nonconstant column the derivative starts strictly positive by strict Jensen and is nondecreasing by convexity of the reciprocal after another differentiation. Endpoints follow by continuity. All contributions are nondecreasing, so (6) gives the claimed bound.

For the remaining columns $`I_\pi(K-m)=C`$ exactly. Shrink $m$ by a factor $`1-\xi`$ with $`\xi=\delta^{1/3}`$, so $`Q-m\ge\xi Q`$ after the change. Continue to denote the updated vector by $m$. For any row put

```math
 D_x(m)=\sum_y(K_x(y)-m_y)\log_2\frac{K_x(y)-m_y}{Q_y-m_y}.
```

Test (6) at $`(1-l)\pi+l\delta_x`$ where $`l=\xi^2`$. The information there equals
$`(1-l)C+lD_x(m)`$ minus the divergence of the new output from $`Q-m`$, using equal-mass divergence for subprobabilities. That divergence is at most $`O(l^2/\xi)`$ by the chi-square bound and positivity of $Q$. Hence

```math
 D_x(m)\le C+O(\xi)
```

uniformly. The change in a single column contribution to $`D_x`$ as the removed entry increases is nonnegative and convex as a function of the entry. Its derivative in nats is $`r-1-\ln r`$ with $`r=(K_x(y)-m_y)/(Q_y-m_y)`$. It starts strictly positive for unequal entries. Thus zeroing entries of $m$ on any column where some tight row differs from $Q$ costs only $`O(\xi)`$. Every tight divergence now equals $C$. For the finitely many slack rows the original gaps are positive. By convexity a further common shrinkage by a fraction $`O(\xi)`$ restores every bound $`D_x(m)\le C`$. Subtracting output divergence in the information formula at any prior now gives $`C(K-m)\le C`$. This proves the repair.

Consequently $`T\le T_*+O(d^{1/18})`$. The indicator of the high group has probability $`1-T`$ on requests and $`O(d^{1/3})`$ on nonrequests. Binary entropy continuity, monotonicity of $P$ and data processing give (5), even with exponent $`1/36`$. We use the weaker power for convenience.

## Applying the noisy test

Let $`e=f-\rho C\downarrow0`$. All limits in the remainder are after fixing the channel, density, forward budget and overlap for the block theorem. The common one-letter optimizer of [the precursor test](j20-timing-inclusion-precursor.md#experiment-and-result) satisfies (4) with

```math
 d=48 e\ln(2/\alpha)/\alpha
```

for $`0\lt\alpha\le1/2`$ by (1) and (3) there. In particular (5), $`b\le R\le R_*`$ and the two bounds (2) there give, for small $d$,

```math
 \begin{aligned}
 b&\ge R_*-O(\alpha+d^{1/64}),\\[0pt]
 B(v)&\le b+h(\alpha)+O(v)(\alpha+d^{1/64})
 \quad (0\le v\le1/4).
 \qquad (7)
 \end{aligned}
```

All constants are independent of the overlap. The first line with $`\alpha=\sqrt e`$ gives $`b\ge R_*-O(e^{1/256})`$. The same lower bound on $`w_\beta`$ follows by the preceding near-independent wire test with $`\gamma=\sqrt e`$, since concavity in $`p_0`$ gives (4) with $`d=e/\gamma`$. The essential extra fact in (7) is the **factor** $v$ on the residual error. Comparing leading endpoint rates alone would lose the exact inclusion.

Fix constants $`a=1/2048`$, $`\eta=a/2`$, and put $`v_*=e^{1-\eta}`$. For $`v_*\le v\le1/4`$ take $`\alpha=\sqrt{ev}`$. Now $`\alpha/v\le e^{\eta/2}`$ and $`\ln(2/\alpha)=O(\ln(1/e))`$. Therefore, uniformly in this range for all sufficiently small $e$,

```math
 B(v)\le b+v e^{\eta/256}.
 \qquad (8)
```

Here and below powers with base $e$ refer to the forward excess.

## The smallest dependence scales

By (3) and the ball minimax argument, a shell $`u'\le t(p)\le v`$ can use the raw optimizer at $`B(v)`$ whenever
$`B(v)-b\le c u' r_{\min}`$, where $`r_{\min}\gt0`$ is a fixed lower bound on $`r_0`$ away from capacity. Such a lower bound follows by compactness at any fixed forward budget strictly below $C$. We will show that the entire interval $`0\le t(p)\le v_*`$ is covered by a bounded number of protocols. The issue is that (8) stops being effective when $v$ approaches $e$.

If $`\Delta=0`$ there is nothing to prove. Suppose first $`0\lt\Delta\le e^a`$. The crude bound

```math
 B(v)\le r_0+H f\sqrt v/e
 \qquad (9)
```

follows by testing an independent common optimizer at the normalized entrywise maximum of $`p_0,p_1`$, so that the actual price is at most $`(1+\sqrt v)f`$. Restore by mixing in the membership scheme. By (3) each ball optimizer covers down to $`2v\Delta/(c r_{\min})`$, at most $`v\sqrt\Delta`$ for small $e$. Apply this from radius parameter one for any fixed integer $`j\gt 8+4/a`$ shells with successive radii multiplied by $`\sqrt\Delta`$. At $`v=\Delta^{j/2}`$ the excess term in (9) is $`O(\Delta^{j/4-1/a})`$ since $`e\ge\Delta^{1/a}`$. Thus $`B(v)\le b`$ by (3). This covers the full range in this case.

Suppose now $`\Delta\gt e^a`$. We will prove

```math
 B(v_*)\le b.
 \qquad (10)
```

Write $`N(w)=\mathbb E(1-q)I_w(D)`$ for the off-request part of the independent common optimizer at $`r_0`$. First, with $`u_{\mathcal T}`$ uniform on the tight rows,

```math
 N(u_{\mathcal T})=O(\sqrt e).
 \qquad (11)
```

Indeed at $`w=(1-\sqrt e)\pi+\sqrt e\,u_{\mathcal T}`$ the channel information of $K$ is $`C-O(e)`$ by the output divergence to $Q$ and the chi-square bound. The requested term alone thus costs at least $`\rho C-O(e)`$ by convexity in the channel. Use $`N(w)\ge\sqrt e N(u_{\mathcal T})`$.

### Variation allowing slack input rows

For $`t(p)\le v_*`$ let $`s=p_1(\mathcal T^c)`$. We claim

```math
 |N(p_0)-N(p_1)|\le
 O(\ln(1/e))\left[\sqrt{e v_*}+\sqrt{v_*(s+v_*)}\right].
 \qquad (12)
```

Here is a proof that allows zero entries. Write $`\delta_x=p_0(x)-p_1(x)`$ in this calculation. Cauchy gives $`\sum_x|\delta_x|\le2\sqrt{v_*}`$. If $`l=\sum_{x\notin\mathcal T}|\delta_x|`$, Cauchy restricted to the slack inputs gives $`l^2\le2v_*(2s+l)`$, so $`l=O(\sqrt{v_*(s+v_*)})`$.

Along the segment $`w=p_1+\theta(p_0-p_1)`$, $`0\lt\theta\lt1`$, the derivative of $`I_w(D)`$ in this parameter is

```math
 \sum_{x:\delta_x\ne0}\delta_x D_{\rm KL}(D_x\Vert wD).
```

The divergence is bounded above by $`\log_2(1/w_x)`$. For a tight $x$ we have the sharper estimate

```math
 D_{\rm KL}(D_x\Vert wD)
 \le O(1+\ln(1/w_x))\left[I_{u_{\mathcal T}}(D)+w(\mathcal T^c)\right].
 \qquad (13)
```

To verify it put $`H_2(P,Q')=\sum_y(\sqrt{P_y}-\sqrt{Q'_y})^2`$. If $`P\le Q'/w_x`$, divergence in nats is at most $`O(1+\ln(1/w_x)) H_2(P,Q')`$ by comparing $`r\ln r-r+1`$ to $`(\sqrt r-1)^2`$ on $`[0,1/w_x]`$. Their ratio extends continuously at one and grows at most logarithmically. Also $`H_2`$ is at most divergence in nats by the reverse scalar comparison. For two tight rows, insert their uniform tight output average in the triangle inequality for square roots. Each of the two divergences to this average is bounded by the number of tight rows times $`I_{u_{\mathcal T}}(D)`$. Convexity of $`H_2`$ in its second argument gives the bound for the mixture $`wD`$, using two for any slack-row distance squared. This proves (13).

On the segment $`w(\mathcal T^c)\le s+l`$. Integrating, each logarithmic factor costs at most $`O(1+\ln(1/|\delta_x|))`$ since $`w_x\ge\min(\theta,1-\theta)|\delta_x|`$. The weighted sum of these factors over a fixed number of coordinates of total variation mass $d'$ is $`O(d'(1+\ln(1/d')))`$ by entropy concavity. Use the respective upper bounds on total and slack variation masses inside this increasing modulus. Apply (11) to the tight-row terms in (13), and the simple divergence bound to slack rows. This gives (12), since $`(s+l)\sqrt{v_*}=O(\sqrt{v_*(s+v_*)})`$. All derivatives were taken on the relative interior of the segment and the displayed bounds are integrable up to its endpoints.

### Two mixtures

Put $`h_0=e^{2a}`$. Mix the independent optimizer with the full membership scheme of weight $`h_0`$. The latter has price $`\rho I_{p_1}(K)\le \rho C-g s`$ for some fixed $`g\gt0`$ by strict slack on the finitely many nontight rows. When all rows are tight, $`s=0`$ and any positive $g$ works. On the ball $`t\le v_*`$ the original price is at most $`f+|N(p_0)-N(p_1)|`$. Use (12) and absorb the term proportional to $`\sqrt{s}`$ with $`h_0 g s`$ by completing the square. The mixed price is at most

```math
 \rho C+ e+O\left(\frac{v_*}{h_0}\ln^2(1/e)\right)
```

since $`e\le v_*`$. The raw price is at most $`r_0+h_0 H`$.

Now take just a fraction $`e^{3a}`$ of this mixed law and use the exact endpoint law (1) on the remainder. The resulting forward excess above $`\rho C`$ is at most

```math
 e^{1+3a}+O(e^{1+a-\eta}\ln^2(1/e))=o(e).
```

Its raw price is at most $`R_*-\tfrac12 e^{4a}`$ because $`R_*-r_0\ge\Delta\gt e^a`$. Since $`4a\lt1/256`$, (7) places this below $b$ for all sufficiently small $e$. This proves (10). The two weights have different jobs. The membership weight controls changes on inactive inputs. The endpoint weight keeps enough forward slack while preserving a strict reverse saving.

## Completing the uniform cover

For $`\Delta\gt e^a`$, (8) permits a shell extending from $v$ down to $`v e^{\eta/512}`$ for all sufficiently small $e$, since $`e^{\eta/512}\le c r_{\min}`$ eventually. Start at $`v=1/4`$ and repeat to first reach $`v_*`$. At most $`\lceil512/\eta\rceil`$ shells are needed. Equation (10) covers the remainder. For $`t\ge1/4`$ use (3) and the finite cell argument of [the uniform comparison](j20-timing-inclusion-uniform.md#a-bounded-number-of-protocols). On a sufficiently small closed convex cell with $`t\ge1/8`$ the oscillation of $`A_p`$ is uniformly smaller than $`c r_{\min}/8`$. Every prior has a conditional optimizer satisfying all cell reverse bounds. Minimax gives a common forward solution there.

The same argument deals with any remaining compact interval away from the minimum and capacity. Indeed if $`\Delta`$ is small, the small-gap shells above still work. Otherwise (9) and (3) give a fixed positive radius parameter on which $`B(v)\le b`$. Use finitely many cells on the rest. No nonsingularity assumption was used in these steps.

Each selected law implements one two-message protocol with the required caps on its assigned empirical priors via the [conditional shared-clock rule](j20-timing-inclusion-uniform.md#one-letter-tests-and-common-coding), with vanishing TV there and the same lengths on every path. A uniform public choice of one of the bounded number of protocols gives at least their reciprocal overlap on all pairs, after taking the block limit. All constants are independent of the original overlap. This proves (2).

## Boundary check and limits

The endpoint cannot be inferred just from the minimum of each column. Take two active rows $`(1/2,1/2,0)`$ and $`(1/2,0,1/2)`$ and a third row $`(1/8,7/16,7/16)`$. The fair mixture of the first two gives capacity one half bit. The last row has divergence strictly below one half to that output, since $`1-h(1/8)\lt1/2`$. Removing the entire available first-column mass of one eighth would raise its residual divergence to $`(7/8)\log_2(7/4)\gt1/2`$. A small input perturbation toward that row then exceeds the capacity constraint. The admissible removal is strictly smaller. With third row $`(1/4,3/8,3/8)`$ the full quarter can be removed, as $`(3/4)\log_2(3/2)\lt1/2`$.

[Python](j20-timing-inclusion-minimum.py) tests 8,580 residual priors, 3,683 variations with small or absent prior coordinates and 10,000 rational shell powers. The first two are numerical diagnostics. [Lean](j20-timing-inclusion-minimum.lean) checks scalar steps in divergence restoration, slack-row scaling, square completion, mixing and the shell bound. All five declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The price, continuity and operational arguments are handwritten. Independent verification and priority remain open.

The endpoint result assumes neither invertibility nor a positive input law. The part still needed for one overlap threshold for the entire region of each fixed channel is the approach to $C$ for general maximizing sets. No conclusion here addresses every overlap in the open forward interval.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-minimum"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
