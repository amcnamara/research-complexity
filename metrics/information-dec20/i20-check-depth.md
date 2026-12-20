# Selected reports without agreement across lists

**CHECK · i20-check-depth · 20 December 2026.** I verified [TIMING (2)–(7)](i20-timing-depth.md) at `7f2cbb385` against [COINS](i20-coins-strong-general.md) at `6fd1be078`. The fixed-wire threshold survives selection of a diverging number of coordinates. I use an information-density argument for the two charges and a finite seed reduction that preserves receiver information. I had checked [the full-report change of law](i20-check-conversion.md). Before reading this extension I flagged set-dependent conditioning, failure of the mixed-history independence properties, forbidden cells at rare posteriors and correlated protocol abandonment.

## Scope

Use fixed finite alphabets. Alice sees $`X^n`$, Bob alone sees the conditionally independent observations from $A$. A single message $M$ with log alphabet size $b$ precedes the questions. Let $C$ be an independent shared seed and $`T=(C,M)`$. Private coins are allowed. Write $J$ for the supremum over input priors of $`I(X^n;M\mid Y^n,C)`$ in bits. The desired joint answers to a list are membership tests on a single product report with rows from $B$. The protocol may answer different lists by unrelated kernels. Let $\beta$ be one minus maximum TV over words and lists, averaging observations and all coins.

For a report alphabet of size at least two, $k$ questions identify $`l=\min(n,\lfloor k/\lceil\log_2|\mathcal Z|\rceil\rfloor)`$ selected letters. Decode unused strings to fixed letters. Test just these nonadaptive lists, padding when needed. They are available even if sequential questions are permitted and the list can be disclosed to the decoder all at once. Take $`l\ge1`$. A singleton report needs no communication.

Let $R$ be the maximum over priors of the minimum $`I(X;F\mid Y)`$ over random maps from observations to reports, drawn from the input alone, giving the prescribed report law on every row. A maximizing prior $\pi$ exists by continuity and compactness of the fixed feasible set. At this prior I obtain

```math
\beta\le2^{-l(R-b/n)_+^2/K^2},\qquad J/n\ge\beta R-O_{A,B}(l^{-1/2})
```

for a finite experiment-dependent $K$. In particular the wire and information rates at fixed TV tolerance $`0\lt\varepsilon\lt1`$ and diverging depth are $R$ and $`(1-\varepsilon)R`$.

## The two budgets

Use the product prior $`\pi^n`$, write $`P=\pi A`$ and $`P_*=\pi B`$ for the letter pair laws, and independently choose a uniform $l$-subset $S$ after the message. Write $`P_0`$ for the resulting protocol law. At this fixed prior arbitrary shared randomness can be reduced to a finite seed. For each seed value keep the **randomized** encoder and decoder kernels. The possible vectors of all input-conditional joint probabilities of message, observation and selected answers for every list, augmented by the prior-specific conditional mutual information given this seed value, form a compact set by continuity. The expectation is a finite convex combination by Carathéodory. This preserves the required marginals and that prior's information cost, bounded by the original $J$. Making all private coins public could increase this cost.

Conditional on each set $s$, intersect the actual marginal of $`X_s,Z_s`$ with $`P_*^{\otimes l}`$ by minima. Its mass is at least $\beta$ because TV contracts under decoding and averaging other inputs. For each selected pair multiply all compatible records by the same retained fraction, assigning zero at a null actual cell. Pool using the original set weights, then divide once by total mass $`\alpha\ge\beta`$. If $\alpha$ vanishes the bounds are immediate. Put $`a=-\log_2\alpha`$, $`t=a/l`$. The new law $Q$ obeys

```math
\alpha Q\le P_0,\qquad \alpha Q_{S,X_S,Z_S}\le P_{0,S}\otimes P_*^{\otimes l}.
```

Both corresponding divergences are at most $a$. The set law can change, and the decoder's original conditional independence need not persist.

## Mixed histories and repair

Fix a set of positive tilted mass. Pad unselected letters by a constant. Work under $`Q^s`$, the law given that set, and define $`U_i=(T,X_{\lt i},Y_{\gt i})`$. Project the full divergence to these records. The original factorization gives this lower bound on the divergence

```math
D(Q^s_{X^nY^n}\Vert P^{\otimes n}),\qquad I(T;Y^n\mid X^n),\qquad I(Z^n;X^n\mid T,Y^n).
```

Indeed the residuals are the divergences to the original conditional encoder and decoder averaged under the new law. The three-term sum minus

```math
\sum_i D(Q^s_{X_iY_iU_iZ_i}\Vert P Q^s_{U_i\mid X_i} Q^s_{Z_i\mid U_iY_i})
```

is exactly

```math
\sum_i I(X_i;X_{\lt i})+\sum_i I(X_i;Y_{\lt i},Z_{\ne i}\mid U_i,Y_i,Z_i).
```

To see this, cancel the cross entropies against $P$. Expand $`H(X^n\mid T)-H(Y^n\mid T)`$ by replacing each observation in order by its input, then expand $`H(X^n)`$ and $`H(X^n\mid T,Y^n,Z^n)`$ in forward order. This accounts for all gaps in (3). Compare the mixed histories of [Tyagi and Watanabe v2, Theorem 4 proof](https://arxiv.org/pdf/1805.04625v2#page=13). Their distortion argument supplies the entropy step. Report support here uses a second divergence.

Discard unrequested nonnegative terms, average with $`Q_S`$ and divide by $l$. Draw $I$ uniformly among the selected indices conditional on the record, and write $`X,Y,Z`$ for those letters and $`U=(S,I,U_I)`$. Fitting the tag law conditional on $X$ instead of using its unconditional law subtracts $`I_Q(X;S,I)`$ from the average divergence. The second budget dominates the summed coordinate divergences at each set in expectation, so convexity gives

```math
D(Q_{XYUZ}\Vert P')\le t,\qquad P'=P Q_{U\mid X}Q_{Z\mid UY},\qquad D(Q_{XZ}\Vert P_*)\le t.
```

The [full-report repair](i20-check-conversion.md) now applies. Under $`P'`$ choose a random response map given $U$ by sampling its value independently for each observation from the decoder kernel. It realizes this output marginal and cannot increase information conditional on the observation. The pair marginal is within $`2\sqrt t`$ TV of the target. Since $Q$ avoids forbidden pairs, projecting the first divergence to forbidden status bounds their $`P'`$ mass by $`1-2^{-t}\le t`$. A map using any forbidden response on an accessible observation at a supported input leaks at least the minimum positive observation probability times its encoder weight at that input. Redirect all such maps there to valid constants, changing joint mass by $`O_A(t)`$.

For clarity, conditional entropy of a fixed finite $X$ given any finite $V$ changes by at most a constant times the Euclidean distance between square roots of joint probabilities. In root coordinates $r$ the derivatives in each column are $`-2r_{xv}\log_2 p(x\mid v)`$. Their total squared norm is bounded on the segment by $`4|\mathcal X|\max_{0\le z\le1}z\log_2^2z`$ since total squared mass is at most one. Boundary derivatives extend by continuity. Root distance is bounded by square root of divergence or square root of twice TV. Applied to the two conditional entropies, this pays $`O_{A,B}(\sqrt t)`$ for the initial comparison and redirection.

Let $`b_x`$ be the redirected report row. For supported inputs $`D(b_x,B_x)\le e=O_{A,B}(\sqrt t)`$ by division by the least positive entry of the fixed prior. Let $`b_0`$ be the least positive target probability. With $`\rho=\min(1,e/b_0)`$, every cell of $`B_x-(1-\rho)b_x`$ is nonnegative. For excess mass this follows from $`b_x(z)\ge B_x(z)\ge b_0`$, and forbidden cells have already been removed. Supply this residual by constant maps using a switch of probability $\rho$ independent of the input. The extra information is at most $`\rho\log_2|\mathcal X|`$, even revealing the switch. On prior-null inputs set the entire rule directly. Thus for $`t\le1`$,

```math
R\le I_Q(X;U\mid Y)+O_{A,B}(\sqrt t).
```

## An independent charge by information densities

Put $`v_i=P(X\in\cdot\mid Y_i)`$. With history $`H_i=(S,T,X_{\lt i},Y^n)`$ write $`p_i=P_0(X_i\in\cdot\mid H_i)`$, $`q_i=Q(X_i\in\cdot\mid H_i)`$. Under $`P_0`$ the set is independent, and given past inputs the past observations give no further information about the input, encoder or remaining observations. Hence $`p_i=P_0(X_i\in\cdot\mid U_i,Y_i)`$. Define

```math
D_i=D(p_i\Vert v_i),\qquad W_i=\log_2\frac{p_i(X_i)}{v_i(X_i)}.
```

Evaluate densities on actual support only. Each $`D_i`$ is a function of the record before selection and lies in $`[0,L]`$, where $L$ bounds negative logs of **positive** posterior entries of $P$. Under $`P_0`$ it is the conditional mean of $`W_i`$. The full density sum telescopes to

```math
\sum_i W_i=\log_2\frac{P_0(M\mid X^n,C)}{P_0(M\mid C,Y^n)} .
```

Consequently $`\sum_i\mathbb E_0 D_i\le J`$. Under $Q$ the sum has expectation at most $`a+b`$, by dropping the log numerator and bounding denominator cross entropy by message entropy plus conditional divergence to the original message law. This conditional divergence is at most $a$ by the first budget.

**Selected information.** Convexity on dropping past observations, then projecting onto the true posterior under $Q$, gives

```math
I_Q(X;U\mid Y)\le\mathbb E_Q\frac1l\sum_{i\in S}D(q_i\Vert v_i)\le t+\mathbb E_Q\frac1l\sum_{i\in S}W_i .
```

In the last step subtract $`D(q_i\Vert p_i)`$ inside the sum. Their expectations over **all** coordinates sum to at most $a$ by expanding the first budget in forward input order conditional on $`S,T,Y^n`$. Membership in $S$ is known given $`H_i`$.

**Replacing densities by bounded prices.** For $`V_i=(W_i-D_i)\ln2`$, the conditional mean under $`P_0`$ is zero. The positive exponential has conditional expectation at most $`2^L`$ since $`W_i\le L`$. For the negative exponential use $`\sum_{x:p_i(x)\gt0}v_i(x)\le1`$ and $`D_i\le L`$. Thus $`\mathbb E_0[\exp(|V_i|)\mid H_i]\le2^{L+1}`$. Taylor's formula and $`v^2\le8\exp(|v|/2)`$ give for $`|\lambda|\le1/2`$

```math
\mathbb E_0[\exp(\lambda V_i)\mid H_i]\le\exp(2^{L+3}\lambda^2).
```

Iterate in input order over either the selected set or the entire word, with cardinality $m$. Membership is predictable and the number of terms is fixed, so the log moment is at most $`m2^{L+3}\lambda^2`$. Comparing $Q$ to the normalized exponential tilt of $`P_0`$ gives

```math
\lambda\,\mathbb E_Q\sum_{\rm chosen}V_i\le a\ln2+m2^{L+3}\lambda^2 .
```

Take both signs of $`\lambda=\sqrt{a/m}/2`$ when $`0\lt a\le l`$. At zero divergence the laws agree. After division by $`m\ln2`$ and the parameter magnitude, the expected density average differs from the price average by at most $`O_{A,B}(\sqrt{a/m})`$. This proves (6) and (7) including zero posterior cells.

**Receiver and wire.** Since the bounded prices are nonnegative, domination by $`P_0/\alpha`$ and original uniform sampling give selected expected price at most $`J/(\alpha n)`$. Multiply the information and repair bounds by $\alpha$. Boundedness of $`\alpha\sqrt{\log_2(1/\alpha)}`$ gives the receiver claim, including $`t\gt1`$ when $`\beta\le2^{-l}`$. For wire use the separately audited [sampling estimate (8)](i20-timing-depth.md#charging-the-sampled-information). Its hypotheses hold because the prices are bounded and fixed before selection under $`P_0`$. It adds at most $`L\sqrt t`$ to the full average. Thus $`R\le b/n+K\sqrt t`$, enlarging $K$ to at least $R$ for $`t\gt1`$. Rearranging gives the claimed overlap bound.

The common-report vanishing-error code in [COINS](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) supplies the upper rate. To attain the lower receiver rate, abandon independently using a shared switch of probability $`(\varepsilon-e_n)/(1-e_n)`$ once code error $`e_n\lt\varepsilon`$. Use one fixed message on abandonment. This preserves the wire alphabet and meets TV tolerance by convexity. Conditional on the switch only the active branch can convey information. A common report also supplies answers to adaptively disclosed questions by postprocessing.

## Hostile control

[Python](i20-check-depth.py) examines all two-coordinate subsets of three positions with one prior-null input, partially revealing observations, a noisy message chosen using a shared bit, a list-specific flip and one private decoder mode shared across both answers. Two lists sharing a position can use opposite answers there on a blank. Exact overlap lifting gives mass $`48541/129600`$ and selected-set weights $`(101507,101507,88232)/291246`$. The original price posterior identity and density telescope hold on every positive record. Among 1,124 pooled cells the selected law has no forbidden pairs. After enforcing the one-letter information pattern the resulting law leaks about 0.10123 on forbidden pairs. Redirection moves about 0.17656 of map probability, then constant mixing with weight about 0.11849 restores every target row exactly. Only display values use decimals. This control checks identities at a specified prior and makes no optimality assumption about that prior.

[Lean](i20-check-depth.lean) checks the tilt and wire algebra and the residual mass comparison, reporting `propext`, `Classical.choice` and `Quot.sound`. The parent's Lean and 28 numerical controls replayed. The entropy, support and operational arguments are handwritten. This check gives no conclusion for a message chosen after learning the set, or for arbitrary restricted question families. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-depth.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-depth.lean)
```
