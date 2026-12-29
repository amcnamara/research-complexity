# Comparing histories of replies by degree

[Independent completion](virtual.md) · [Earlier frequency argument](../bit-redundant-seeds/labels.md#the-bilinear-form) · [Formal estimates](Transport.lean) · [Tests](check_transport.py)

The [six-row obstruction](six.md) makes a general recovery argument from a short transcript implausible even for a unique control answer. Instead compare the probabilities of events without recovering the answer on a control. The following estimate accumulates error **quadratically** in the ratio between the probe cutoff and the available degree. Its main restriction is that we carry forward the actual proposal replies, without their internal probe transcripts.

## A comparison on a restricted cube

Take an arbitrary cube of unobserved sites in a fixed exterior and setup. Extra prior observations can be fixed as well. Use signs for the input bits. Write $U$ for the uniform product law on the remaining cube. Let $\mu,\nu$ be two laws there whose marginals through order $4d$ agree with $U$, for a positive integer $d$.

The query labels have a common fixed width. A deterministic clipped evaluation at label $z$ either returns a pair of proposals or declares the label heavy, using at most $s$ new sites. Write $`\gamma(x)`$ for the fraction of heavy labels on input $x$. Fix a locality bound $K'$ and put
```math
\ell=2^{K'+1}-1,\qquad \theta=1/(8\ell),\qquad
G=\{x:\gamma(x)\le\theta\}.
```
Assume on every word of $G$ a pair of $K'$-local maps $`F_x`$ agrees with the light evaluations. Use the affine identity of [the local argument](../bit-redundant-seeds/local.md#what-locality-supplies). One recipe at $z$ uses $\ell$ other labels from independent fair directions. Each is individually uniform. If all are light, their XOR is $`F_x(z)`$. Such a recipe always exists on $G$. The identity also shows that two different such pairs disagree on at least a $`1/\ell`$ fraction of labels. There is no correctness or locality assumption on the remaining words.

Consider any deterministic interaction of $T$ steps, each receiving $`F_x(z)`$ at a chosen label. Each next choice depends only on the history of these replies and the fixed data. Count only whole replies, including both directions. At the end the binary test may use a decision tree on at most $d$ further sites chosen by the history. Complete behaviour arbitrarily on words outside $G$. Put $`\bar\gamma=\mathbb E_U\gamma`$, which also equals the mean under either law when $s\le4d$, by leaf expansion. For $`s/d`$ sufficiently small in terms of $K'$ the two probabilities of a positive final test differ by at most
```math
C_{K'}\left(\sqrt{\bar\gamma}+(T+1)(s/d)^2\right).\qquad (1)
```
There is no bound on the number of possible histories. The same estimate holds on averaging fixed private coins. A map need only be specified on $G$ for this statement. Its behaviour there, including the actual reply at a heavy label, is specified by light recipes.

## A bound independent of history length

Write $`\lambda(x)=(1-\gamma(x)/\theta)_+`$. Let $`\psi_j(x)`$ be $\lambda(x)$ times the unit basis vector of the first $j$ replies, and zero off $G$. Prefixes, including all their output bits, are distinct basis vectors. Work with the Euclidean norm in this space. For every $j$ and every $x$,
```math
\sum_i\|\psi_j(x)-\psi_j(x^{(i)})\|\le C_{K'}s,\qquad (2)
```
where $`x^{(i)}`$ flips site $i$.

Indeed let $`p_i(x)`$ be the fraction of clipped label evaluations reading site $i$ at $x$. Its sum over sites is at most $s$. Heavy status can change only on a read of $i$, so the sum of absolute changes in $\lambda$ is at most $`s/\theta`$. For two good neighbours with different reply histories, the full maps differ. If the clipped path at $x$ is light and avoids $i$, that path gives the same actual reply at both words. Thus $`p_i(x)+\gamma(x)\ge1/\ell`$ in this case. At most $`s/(1/\ell-\theta)`$ sites qualify. The extra cost for a change in direction of the basis vector is at most two each. When one amplitude vanishes only its change is needed. This proves (2), including at bad words. The reasoning would fail for histories recording the evaluation paths. Distinct paths need not signal different maps.

On the product cube let $\mathcal L$ multiply each Walsh coefficient by its degree, equivalently
```math
(\mathcal L v)(x)=\frac12\sum_i(v(x)-v(x^{(i)})).
```
The equivalence follows on characters. For $`\|v\|_U^2=\mathbb E_U\|v(x)\|^2`$, (2) gives $`\|\mathcal L\psi_j\|_U\le C_{K'}s`$. By orthogonality, the part of any such history above degree $d/4$ has norm at most $`4C_{K'}s/d`$.

## Averaging a degree cutoff

Let $P$ be the average of orthogonal projections $`P_t`$ onto degrees at most $t$, for integers from $`\lceil d/2\rceil`$ through $d$. Apply it coordinatewise in any of the history spaces. For a pointwise linear operator $A(x)$ between two such spaces with polynomial entries of degree at most $h\le d/4$ and operator norm at most $b$ everywhere,
```math
\|(AP-PA)\psi_j\|_U \le C_{K'} b \frac{h}{d}\frac{s}{d} .\qquad (3)
```

To verify this, multiplication by $A$ has norm at most $b$ and in the Walsh basis connects only degrees at distance at most $h$. Multiplying by a character takes symmetric differences of the site sets. The commutator at $t$ consists of the two crossing blocks, with opposite signs. They have orthogonal domains and orthogonal ranges restricted to degrees in $`(t-h,t+h]`$. Its absolute pairing between an input vector and an output test vector is bounded by $b$ times the product of their norms on that band. By Cauchy–Schwarz in $t$ and at most $2h$ band occurrences per degree, averaging costs at most $4h/d$ times the product of full norms. We may first discard input degrees up through $d/4$ since they occur in no band. The preceding tail estimate then gives (3) by duality. This adapts the [two crossing blocks](../bit-redundant-seeds/labels.md#equal-names) to rectangular maps and uses the extra smallness of the input tail.

## Appending the actual reply

For an old history $a$, its next requested label is fixed. Run one affine recipe with random directions and stop at any heavy evaluation. Let $`u_a(x)`$ be the probability of getting a fully light recipe. Let $B(x)$ send the basis vector at $a$ to the sum over successful recipes of their probabilities times the unit vectors at the corresponding extended histories. Use the raw XORs throughout, even away from $G$. Both $u_a$ and the entries of $B$ have degree at most $\ell s$, since each fixed recipe is computed by such a tree and each leaf is a product of bit indicators. The columns have disjoint supports and column norms at most $u_a$.

Correct each column by multiplying by $`f(u_a)`$, where
```math
f(u)=\frac{1-(1-2u)_+^6}{u}\quad(0\lt u\le1),\qquad f(0)=12 .
```
Call the resulting matrix $V$. It is a contraction everywhere since $`0\le uf(u)\le1`$. On $G$ we have $`u_a\ge1-\ell\theta\ge1/2`$. All successful XORs there agree with the true reply, and $`u_a f(u_a)=1`$. Thus pointwise on **all** words,
```math
V\psi_j=\psi_{j+1}.
```
This holds off $G$ because both vectors vanish. The correction is needed to avoid paying an erasure error at every step.

We give details of the polynomial approximation used with (3). The function $f$ has four continuous derivatives on $[0,1]$, by the removable singularity at zero and the sixth power at the join. Let $`B_m f(u)`$ be the expectation of $f$ at the average of $m$ independent bits of mean $u$, a polynomial of degree at most $m$. A Taylor expansion through order three with bounded fourth-order remainder gives uniformly
```math
B_m f(u)= f(u)+\frac{u(1-u)f''(u)}{2m}+O(m^{-2}).
```
Indeed the centered average has mean zero, variance $`u(1-u)/m`$, signed third moment $`u(1-u)(1-2u)/m^2`$ and fourth moment $`O(m^{-2})`$ by expansion and independence. Consequently $`p_m=2B_{2m}f-B_m f`$ approximates $f$ to $`O(m^{-2})`$. These are ordinary Bernstein polynomials with the leading error cancelled.

Replacing $f$ by $`p_m`$ gives $`V_m`$ of degree at most $`(2m+1)\ell s`$ and uniform operator error $`O(m^{-2})`$, by the same disjoint supports. Let $M$ be the largest power of two with $`3M\ell s\le d/4`$. Thus $`M^{-1}=O_{K'}(s/d)`$. Write $`V_M`$ as $`V_1`$ plus the successive differences $`V_{2m}-V_m`$ for powers of two $m\lt M$. Each difference has norm $`O(m^{-2})`$ and degree at most $`6m\ell s\le d/4`$. The first term has bounded norm and degree at most $`3\ell s`$. Summing (3) over this decomposition, using the convergent sum of $1/m$ over powers of two, yields
```math
\|(V_M P-PV_M)\psi_j\|_U\le C_{K'}(s/d)^2,\qquad
\sup_x\|V(x)-V_M(x)\|\le C_{K'}(s/d)^2 .\qquad (4)
```

## Compare with the true histories on the two laws

For $`\omega=\mu,\nu`$ let $`e_j=\|\psi_j-P\psi_j\|_\omega`$. We want this under $\omega$, where high-degree mass could be very different from its product value. The norm under $\omega$ of any **polynomial vector of degree at most $2d$** equals its product norm by squaring and using the prescribed marginals. In particular $`\|P\psi_j\|_\omega\le1`$.

Initially $`\psi_0=\lambda`$ in the empty-history coordinate and $P1=1$. Since $`(1-\lambda)^2\le\gamma/\theta`$, we get
```math
e_0\le\|\lambda-1\|_\omega+\|P(1-\lambda)\|_U\le2\sqrt{\bar\gamma/\theta}.
```
For the next layer use the pointwise contraction of $V$ to transport the pre-existing error. Write $`\tau=C_{K'}(s/d)^2`$ for a common bound in (4). Then
```math
\begin{aligned}
e_{j+1}
&\le e_j+\tau+\|V_M P\psi_j-P\psi_{j+1}\|_\omega\\[0pt]
&=e_j+\tau+\|V_M P\psi_j-P\psi_{j+1}\|_U\\[0pt]
&\le e_j+3\tau .
\end{aligned}
```
The equality holds since the vector has degree at most $d+d/4$. The final step uses (4), $`\psi_{j+1}=V\psi_j`$ and product contraction of $P$. In particular the error in the preceding state was multiplied by at most **one**.

For each final history let the diagonal entry of $`A(x)`$ be its binary terminal test. This matrix has entries of degree at most $d$, including when the last decision tree depends on the history. The true acceptance probability under $\omega$ differs from $`\mathbb E_\omega\langle\psi_T,A\psi_T\rangle`$ by at most $`\mathbb E_\omega(1-\lambda^2)\le2\bar\gamma/\theta`$. Replacing both vectors by $`P\psi_T`$ costs at most $2e_T$ by Cauchy–Schwarz. The resulting scalar has degree at most $3d$ and its expectations agree exactly. This proves (1). Setup and any prior conditioning are outside the argument. The price of the last tree is its degree allowance alone.

The comparison avoids inferring probabilities from unnormalized squared weights on a constrained word. Directly truncating the vector of entire maps on the product cube would control its product error. It need not by that argument control the error on the constrained law. Here the stepwise estimate supplies precisely the latter control.

## Checks and dependencies

[Transport.lean](Transport.lean) proves localization for rectangular matrices satisfying the degree restriction, averaging given the squared band bound and coverage, the input tail estimate from the squared Laplacian norm, cancellation of the leading Bernstein error and the scalar recurrence. At trust zero with warnings fatal the six reports use only `propext`, `Classical.choice` and `Quot.sound`. The Walsh basis interpretation, (2), contraction of the crossing blocks, Taylor estimate, choice of the last dyadic degree and the interpretation on the constrained laws are hand proofs.

[check_transport.py](check_transport.py) performs exact calculations on nine-bit parity classes. At each of nine steps an OR of two sites is appended to the full history. The average of the degree-one and degree-two cutoffs gives nonzero commutators in all nine steps. The squared norms of the polynomial differences agree across parity classes, while the true squared errors differ at two steps. In 81 terminal comparisons with history-dependent two-site tests, the filtered expectations agree exactly and the exact events differ in 24. This small test exercises the identities. Its bands are too wide relative to the cutoff for a useful asymptotic bound. Separate rational tests on 33 grid points and six dyadic orders check the correction and record sampled errors.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_transport.py
```
