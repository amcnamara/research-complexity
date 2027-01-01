# High rank on the rows used at individual facets is compulsory and inexpensive

**ESCAPE · slack · author result.** On the odd-component control, every polynomial-cost redesign and every fixed table in the question have exponentially many distinct facets where **every** supporting certificate uses rows of rank $`\Omega(n/\log n)`$ on the mixed span. In fact the slack matrix restricted to these facets still has exponential nonnegative rank. This answers the structural test affirmatively and refutes the proposed inference from that rank requirement to superpolynomial cost.

The only family used here is the polytope $`P=P_n`$ from [Black, Hertrich, Kober and Loho, v1, 11 October 2026, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2). For even $`n\ge4`$ take the binary hull of spanning subgraphs of the complete graph with an odd-order component. It is full-dimensional in $`D=\binom n2`$, since it contains the empty word and the coordinate unit vectors. We take as **external premises** their two bounds on ordinary and virtual extension complexity for all sufficiently large even $n$,
```math
 X=\mathrm{xc}(P)\ge 2^{cn},\qquad V=\mathrm{vxc}(P)\le K n^8
```
for some $`c,K\gt0`$. Only the first is needed for necessity. The second makes the inexpensive case nonvacuous. Neither bound is proved here.

## What is fixed

Use one real identity $`R=P+Q`$ of nonempty polytopes for all signed objectives. Support values add and the full maximizing faces add because support deficits are nonnegative and add. This includes zero, ties and all positive rescalings. Price $a$ inequalities for a lift of $Q$ and $b$ for a positive lift $Y$ with affine output $`\pi`$ onto $R$. Count $`a+b`$ once, including redundant inequalities. Equations are free and fibers may be unbounded. The result applies afresh to every replacement of the bodies, maps and lifts.

Index the facets of $P$ by $f$ and the vertices by $x$. Fix one outward normal $`w_f`$ per facet and write
```math
 S_f(x)=h_P(w_f)-w_f\cdot x,\qquad
 G_f=\{q\in Q:w_f\cdot q=h_Q(w_f)\}.
```
Choose any $`q_f\in G_f`$. For every pair $x,g$ fix any $`z_{xg}\in Y`$ with $`\pi(z_{xg})=x+q_g`$. Even repeated sums may have separate preimages in different cells. The table is then the same for every test and certificate.

Let $W$ be the span of all
```math
 z_{xg}-z_{yg}-z_{xh}+z_{yh}.
```
The linear part of $`\pi`$ kills $W$, as do the lift equations. The four-corner differences relative to one fixed vertex and one fixed facet span the same space by subtraction. For each positive inequality let $`s_i`$ be its nonnegative affine slack, $`d_i`$ its linear part restricted to $W$, and $`Y_i(x,g)=s_i(z_{xg})`$.

At facet $f$ a certificate is any nonnegative multiplier vector $`\lambda`$ representing the support slack on the lift,
```math
 \sum_i\lambda_i s_i(z)=h_R(w_f)-w_f\cdot\pi(z) \qquad(z\in Y).
```
The usual certificates with unrestricted equation multipliers exist by linear programming duality. The support is finite and attained, and tightness leaves no extra positive constant. Equality on $Y$ alone suffices. Write
```math
 I(\lambda)=\{i:\lambda_i\gt0\},\qquad
 r(\lambda)=\dim\mathrm{span}\{d_i:i\in I(\lambda)\}.
```
Only the original **positive** rows with positive weight enter this rank. Equivalently take the rank of their vectors of evaluations on all four-corner differences. Multiplying those vectors by their positive weights preserves rank.

## The localized inequality

Let $`L_t`$ consist of the facets with **some** certificate of rank strictly below the positive integer $t$. Let $`H_t`$ be the complementary facets. Write $`S[E]`$ for the rows indexed by $E$ and $`\mathrm{rank}_+`$ for nonnegative rank, with zero for empty row sets. Then
```math
 \begin{aligned}
 B(b,t)&=\sum_{j=1}^{\min(b,t)}\binom bj,\\[0pt]
 \mathrm{rank}_+ S[L_t]&\le B(b,t),\\[0pt]
 |H_t|\ \ge\ \mathrm{rank}_+ S[H_t]&\ge X-B(b,t). \qquad (1)
 \end{aligned}
```
The threshold refers to each individual support even if the other physical rows vary on a much larger space.

### One common set of nonnegative dependencies

On the chosen table every certificate at $f$ satisfies
```math
 \sum_i\lambda_iY_i(x,g)=S_f(x)+h_Q(w_f)-w_f\cdot q_g . \qquad (2)
```
The right side has zero mixed differences. Thus every certificate belongs to
```math
 \mathcal K=\{\mu\ge0:\sum_i\mu_i d_i=0\}.
```
Use the extreme rays normalized by sum of entries one. The slice is a bounded polytope, and its vertices give nonnegative decompositions of every nonzero member of the cone after rescaling. These rays are dependencies on the chosen mixed span. Individual rays need not be supporting certificates on the entire lift.

For a normalized ray $v$ let $`J=I(v)`$. The space of signed dependencies on $J$ is one-dimensional. Otherwise it contains a nonzero dependence with coefficient sum zero, allowing a small perturbation in both signs of the strictly positive entries and contradicting extremality. Consequently
```math
 |J|=1+\dim\mathrm{span}\{d_i:i\in J\}. \qquad (3)
```
Every proper subset of $J$ is independent. There is at most one normalized ray with that support. In **every** nonnegative ray decomposition of a certificate, each positively used ray is supported inside $`I(\lambda)`$, since a zero entry of the certificate is a sum of nonnegative terms. Thus its support size is at most $`r(\lambda)+1`$. This is where the active rows enter. Applying the count with $`\dim W`$ in place of $`r(\lambda)`$ would lose the localization.

### A shared ray has just one vertex profile

For a ray $v$ put $`A_v(x,g)=\sum_i v_iY_i(x,g)`$. This array is nonnegative and has zero four-corner differences. Suppose $v$ occurs with positive coefficient in a certificate for $f$. At any vertex $y$ of that facet, (2) gives zero at $`(y,f)`$. Nonnegativity forces $`A_v(y,f)=0`$. The four-corner identity gives
```math
 A_v(x,g)=A_v(x,f)+A_v(y,g). \qquad (4)
```
Thus $`U_v(x)=A_v(x,f)`$ is intrinsic to the ray on this table. If it has another zero at $`(y',f')`$, then (4) forces $`A_v(y,f')=0`$ and $`A_v(x,f')=A_v(x,f)`$ for every $x$. Different facets, different chosen maximizing points and different tight vertices give exactly the **same** profile whenever the same ray occurs. A profile that is zero everywhere contributes nothing. The proof uses actual zeros, without finding any unknown extremum.

Write $`\lambda_f=\sum_v\theta_{fv}v`$ with $`\theta_{fv}\ge0`$. Evaluating (2) at $`g=f`$ now yields
```math
 S_f(x)=\sum_v\theta_{fv} U_v(x). \qquad (5)
```
Choose one qualifying certificate for each row of $`L_t`$. By (3) all their rays have support size at most $t$, so there are at most $`B(b,t)`$ profiles in (5) across those rows. This proves the first rank bound. Nonnegative rank is subadditive when stacking row blocks, by extending coefficients by zero. The full facet-by-vertex slack matrix has nonnegative rank $X$ by [Fiorini, Kaibel, Pashkovich and Theis, v2, Theorem 2.6 and p. 2](https://arxiv.org/pdf/1111.0444v2#page=7), the factorization theorem of Yannakakis with the unrestricted polyhedral convention. Each remaining row costs at most one in a row count. This proves (1).

## Sharing, exceptional facets and changing choices

There is a stronger version of (1). Allow **all** short profiles, those coming from rays with support at most $t$ and a zero in their array. Allow any further list of $u$ nonnegative vertex profiles for free, even unrelated to rays. Call a facet paid if its slack row lies in the nonnegative cone of this whole list. The paid rows have nonnegative rank at most $`B(b,t)+u`$. The unpaid rows therefore have nonnegative rank at least $`X-B(b,t)-u`$. Each unpaid facet has rank at least $t$ on **every** certificate. Moreover every ray decomposition of any such certificate uses a nonzero profile outside the paid cone, from a support of size at least $`t+1`$. The same argument permits a separately charged set of rows of nonnegative rank $p$, losing at most $p$ more. An exceptional set of $p$ individual facets qualifies. No bound on the number of hidden directions or rays used on those exceptional rows is needed.

For a menu of complete tables indexed by $j$, even on different redesigns of $P$, keep the same facet and vertex labels. Positive rescaling of a facet row is harmless. Permit each facet to use **any one** of these tables, its own certificate, and any decomposition. The union of the paid row sets has nonnegative rank at most
```math
                 \sum_j \big(B(b_j,t)+u_j\big).                       \qquad (6)
```
This follows by assigning each covered row to one covering set and stacking. Hence a large remaining set works against **all** the choices in the menu at once. For one fixed lift, the certificate rank depends on the table only through $W$. With the original rank criterion a single listed span also covers all larger spans for the lower bound, by monotonicity of restriction rank.

Take any fixed exponent $`A\ge1`$ with each total at most $`n^A`$, and
```math
 t=\left\lfloor\frac{cn}{8A\log_2 n}\right\rfloor .
```
For all sufficiently large even $n$, $`t\ge1`$ and $`B(b_j,t)\le t n^{At}\le2^{cn/4}`$. Even $`2^{cn/4}`$ tables with $`u_j\le 2^{cn/4}`$ each and $`2^{cn/2}`$ further exceptional facets leave nonnegative rank at least $`2^{cn}-3\cdot2^{cn/2}\ge2^{cn-1}`$. In particular (1) gives the claimed exponential number for **each** arbitrary fixed table on **each** polynomial redesign. Constants depend on the budget exponent. No common exceptional set over an unlimited family of independently changed tables is assumed. Cell choices that change with the evaluating objective need not have the common mixed span used in (2)–(5).

## What this decides

The positive-side necessity never uses $a$. The **counterexample to a cost inference** uses the external bound on $`a+b`$. At polynomial total cost one cannot avoid exponentially many high-rank active supports in the stated sense. Their individual ranks cannot simply be added as a lower bound on distinct inequalities. The missing premise is a bound on simultaneous reuse of original rows that survives all changes of lift. This is a negative test confined to the cited odd-component family. It gives no larger unrestricted rate or independently reviewed quantitative transfer.

**Attribution and coverage.** The [joint-feature argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md#exact-comparison) already splits nonnegative arrays on the mixed span and charges its full dimension. The [local support bound](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/charge.md#a-stronger-local-test-using-both-slack-tables) uses the full output kernel at a face. Here the count is on individual certificate supports restricted to the **actual four-corner span**, possibly much smaller than the kernel, and only nonnegative vertex profiles are needed. Repository comparisons are pinned at `eda5a7107b63872a615fa6f55f0c08c461680388`. This is a hand proof. Priority and independent review remain open.
