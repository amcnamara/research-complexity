# Independent check of both uniform CHSH receiver coefficients

**CHECK · i20-check-receiver · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`). Prior exposure was
the [marginal wire review](i20-check-bipartite.md). Before opening
the proofs I recorded possible loss of reference coherence, duplicated
information on repeated sends, tail leakage in high dimension and
nonuniform entropy expansions near a singular state.

- **Leading logarithm confirmed.** The [SYNTH estimate](i20-synth-recovery.md)
  at `be4e7494dc8c33d77f588f77479cab33dc9a131f` suffices for coefficient one.
- **Additive coefficient confirmed.** The [TIMING refinement](i20-timing-receiver.md)
  at `0cdb2e33e40704a72a4a39aa39d850f8b7d44e9b` gives
  $`(1+\log_2 e)/2`$. I use a direct entropy difference integral
  and a continuous cutoff for the auxiliary matrix below.

The questions $`x,y`$ are independent fair bits. The score is the
product of answer signs times $`(-1)^{xy}`$, averaged over all
trials. Allow arbitrary finite input-independent pure entanglement
and a finite fixed message schedule encoding private switches,
routing and timing. Keep local environments. At each delivery
charge half the conditional mutual information of the message with
the full purifying reference given all pre-delivery receiver work,
as in [Touchette v1, Definition 8](https://arxiv.org/pdf/1404.3733v1#page=15).
For minimum cost in the sense of infimum in bits at bias at least
$`u+\delta`$, $`u=1/\sqrt2`$, the result is

```math
C_*(\delta)=\delta^2\log_2(1/\delta)+\tfrac12(1+\log_2 e)\delta^2+o(\delta^2).
```

Only the uniform interactive game is reviewed. The two references
may be taken as Bell halves $`R_X,R_Y`$. Any purification of
the same input state is related by an isometry on the full
reference support. This preserves all charges. The proof can use
the canonical basis on that support even if a given purification
mixes the two labels.

## Two charges on a purified circuit

Write $`c=\cos t,s=\sin t`$. Start with the coherent sum over
the two classical input registers and matching references, each
pair of labels having amplitude $`1/2`$. Alice appends the pure
probe $`c|0\rangle+(-1)^x s|1\rangle`$. After tracing her retained
input the probe is pure conditional on the reference label.
Bob's input and reference are independent of this pair. The
first conditional mutual information in bits is $`h_2(s^2)`$.

Bob sends back half of
$`c\Phi^++(-1)^{x+y}s\Psi^-`$ by applying the indicated
isometry controlled on his retained input. The coefficient matrix
of this two-qubit state is a real orthogonal matrix divided by
$`\sqrt2`$. Alice's retained input therefore gives conditional
return entropy one. Let $M$ be the return, $A$ Alice's retained
work, $B$ Bob's retained input and half and $R$ the full reference.
By purity,

```math
S(M\mid AR)=S(B)-S(BM)=2-(1+h_2(s^2)).
```

The second equality follows because at fixed Bob input tracing
the reference and averaging Alice's input leaves the orthogonal
Bell mixture with weights $`c^2,s^2`$. The second conditional
mutual information is again $`h_2(s^2)`$. Replacing both
references by measured labels would lose the return charge.

For Alice observables $`Z,X`$ and Bob observables
$`u(Z+(-1)^y X)`$, the signed product on the two Bell vectors
has diagonal $`u,-u`$ and cross entry $`u(-1)^{x+y}`$.
Thus $`a=\delta/\sqrt2=cs-s^2`$ is attainable for small gains.
We have $`s^2-a^2=2cs^3`$ and $`s/a\to1`$. The total of both
half charges is $`h_2(s^2)=h_2(a^2)+O(a^3\ln(1/a))`$, giving
both upper coefficients.

## Information flow, restoration and the leading term

Use nats below. Denote charges **sent** by Alice and Bob by
$`C_A,C_B`$, total $C$. With all terminal work denoted by
$`\mathcal A,\mathcal B`$,

```math
I(R_X:\mathcal B R_Y)\le2C_A,\qquad I(R_Y:\mathcal A R_X)\le2C_B.
```

For example the first starts at zero, decreases weakly on a Bob
send and grows on an Alice send by
$`I(R_X:M\mid\mathcal B R_Y)\le I(R_XR_Y:M\mid\mathcal B)`$.
This is the chain-rule accounting of [Laurière and Touchette v1,
Lemma 3](https://arxiv.org/pdf/1701.02062v1#page=9).
Measure just $`R_X`$ to get $`J_x=I(x:\mathcal B R_Y)`$.
In a separate comparison measure just $`R_Y`$ to define $`J_y`$.
They obey the same upper bounds.

By [Jain and Nayak v4, Theorem 3.2 and Lemma 3.3](https://arxiv.org/pdf/quant-ph/0603278v4#page=6)
the first unmeasured marginal has root fidelity at least
$`e^{-C_A}`$ to its product of marginals. A purification of that
product restores a Bell pair with $`R_X`$. A padded isometry on
Alice alone can thus make this projection fail with probability
at most $`1-e^{-2C_A}\le2C_A`$. The two restoration isometries
are local and preserve each other's success probabilities.
For the transformed pure state $`\Omega`$, Bell projections
$`P_A,P_B`$ and $`\zeta=P_A P_B\Omega`$, put
$`w=\|\Omega-\zeta\|^2\le2C`$. This is one restoration per side
after all messages.

Write $`H_A=Z_{R_X},H_B=Z_{R_Y}`$, $O$ for the signed score
operator and $`\xi`$ for the unnormalized residual vector in
$`\zeta`$. Pull answers through the isometries by conjugation,
extending by zero. Denote their diagonal blocks at restored input
labels by $`A_x,B_y`$. Put
$`K_A=[A_0,A_1]/2,D_A=P_A K_A`$ and similarly for Bob.
For $`d=u\|\zeta\|^2-\langle\zeta,O\zeta\rangle`$ the following
is the critical vector estimate for either side $i$,

```math
\|O\zeta-u\zeta-uH_AH_BD_i\zeta\|\le7\sqrt d.
```

To verify it, set $`F_y=u(A_0+(-1)^y A_1)`$, let $`e_A,e_B`$
be the input averages of the squared-norm deficits of $`A_x,B_y`$
on $`\xi`$ and $`e=\mathbb E_y\|(F_y-B_y)\xi\|^2`$. Expansion
gives $`e_A+e_B+e=2\sqrt2\,d`$. Restrict the response to original
labels within each reference sector. The discarded norm squared
is at most $`e_A+e_B`$ since
$`(I-A_x^2)(I-B_y^2)\succeq0`$. Replacing Bob's action by $`F_y`$
costs at most $`\sqrt e`$. In the signed result
$`u(A_x^2+(-1)^y A_x A_{1-x})\xi`$, replacing the square by
identity costs at most $`u\sqrt{e_A}`$. The symmetric part of
the remaining product is $`(F_0^2-F_1^2)/2`$. Its norm on the
vector is at most $`(1+\sqrt2)\sqrt e+\sqrt{e_B}`$ by commuting
$`F_y`$ with $`B_y`$ and comparing their squares to identity.
The skew part gives precisely $`uH_AH_BD_A\zeta`$.
Total error is at most $`2\sqrt{e_A+e_B}+3\sqrt e\le7\sqrt d`$.
Interchange parties for the second estimate.

Set $`T=H_BD_B`$ and $`U=H_AP_A`$. Both are contractions from
Bell success into failure, zero on failure. Write
$`\kappa=\langle\Omega,H_A T\Omega\rangle`$. The cross term with
$`\Omega-\zeta`$ differs from this matrix element by at most $w$,
because the range is orthogonal to success. Expanding the score
and absorbing $`14\sqrt{wd}-d\le49w`$ yields
$`\delta\le\sqrt2|\kappa|+51w`$. Also $`d\le2\sqrt w+w`$.
Subtracting the two vector estimates gives
$`\|(D_B-D_A)\Omega\|^2=O(d+w)`$.

For the leading term, compress Bob's side including his reference
to a qubit by taking success to flag zero with work isometry
$`v\mapsto Tv\oplus\sqrt{I-T^*T}\,v`$ and failure to flag one
with work $`v\oplus0`$. After measuring $`R_X`$, average a fair
flip of the label accompanied by conjugation by $Z$ on the flag.
Keeping the flip preserves information by fairness, discarding it
can only reduce information. The resulting qubits have common
diagonal $`(1-p,p)`$, $`p\le2C`$, and opposite coherences of
magnitude $`|\kappa|`$. Their smaller eigenvalue $q$ satisfies
$`|\kappa|^2=(p-q)(1-p-q)`$. Thus for small $C$,

```math
J_x\ge h(p)-h(q)\ge|\kappa|^2\ln((1-2C)/(2C)).
```

Here $h$ denotes binary entropy in nats and zero mass forces
zero coherence. The same argument applies to $`J_y`$. With
$`L=\ln(1/a^2)`$ it suffices by the probe to take
$`C\le a^2(L+1)+o(a^2)`$. Then $`w=o(a/L)`$, so both
informations are at least $`(1-o(1))a^2L`$. This settles the
leading coefficient. The logarithm of $C$ in this estimate alone
would lose precision at the next order.

## An endpoint-safe entropy bound

Use Schmidt coordinates for $`\Omega`$, grouping each party with
its own reference in this analysis, and pad both lists by zeros.
Write $`\sigma=\mathrm{diag}(\lambda_i)`$ for the common spectrum.
Then $`m(V)=\sum_{ji}\lambda_j|V_{ji}|^2`$ is the weighted row
norm squared. We have $`m(T),m(U)\le w`$ by their ranges.
The column-weighted norm squared of $`H_A-U`$ is at most $w$.
The measured Bob sign gives Alice conditional states
$`\sigma\pm E`$, $`E=\sqrt\sigma\,H_B^{\mathsf T}\sqrt\sigma`$.
They have trace one by fairness. Alice's restoration is an
isometry and Bob's local isometry cannot alter Alice's conditional
states, so their Holevo information is $`J_y`$.

The parent symmetrizes a Hessian. For an independent derivation
use the exact scalar identity, including zero by continuity,

```math
x\ln x=\int_0^\infty\left(\frac{x}{1+t}-1+\frac{t}{x+t}\right)dt .
```

For $`t\gt0`$ set $`A=\sigma+tI`$ and
$`Z=A^{-1/2}EA^{-1/2}`$. Positivity of both states gives
$`-I\prec Z\prec I`$. In the average trace difference the affine
terms cancel. The average of the two inverses of $`I\pm Z`$ is
$`(I-Z^2)^{-1}`$. Hence

```math
J_y=\int_0^\infty t\,\mathrm{Tr}\big(A^{-1}[(I-Z^2)^{-1}-I]\big)\,dt\ge\int_0^\infty t\,\mathrm{Tr}(A^{-1} Z^2)\,dt.
```

For $`\lambda_k\gt\lambda_j\gt0`$ the two orders of the pair
give coefficient $`-t f'(t)`$ on $`|E_{jk}|^2`$ where
$`f(t)=1/[(t+\lambda_j)(t+\lambda_k)]`$. Integration by parts
gives $`\int f(t)\,dt`$ over the positive axis, with both boundary
terms zero. Equal eigenvalues give nonnegative terms and zero
eigenvalues give zero matrix elements. Thus

```math
J_y\ge\sum_{\lambda_k\gt\lambda_j\gt0}\lambda_j\lambda_k |(H_B)_{jk}|^2\frac{\ln(\lambda_k/\lambda_j)}{\lambda_k-\lambda_j}.
```

This reproduces the Hessian coefficient including its factor of
two from opposite orders. There is no need to differentiate at a
singular endpoint or exchange an asymptotic limit with the integral.

## Recovering the second coefficient

Let $`b=L^{9/10}`$ and $`v_{ji}=L+\ln(\lambda_j/\lambda_i)`$
on the positive support. Filter $T$ entrywise by
$`g(v_{ji}/b)`$ to obtain $V$, zero elsewhere. An explicit
choice is the autocorrelation of $`\sqrt{30}\,x(1-x)`$ on
$`[0,1]`$, extended by zero. At $`s=|t|\le1`$ this gives
$`g(t)=(1-s)^3(1+3s+s^2)`$, with zero outside the interval
and $`1-g(t)\le5t^2`$. Translated unit vectors for the row
and column coordinates represent this multiplier by inner
products. Compressing $`T\otimes I`$ between the two corresponding
isometries gives $`\|V\|\le1`$. The finite spans suffice.

In either coherence with $T$ or $V$ replace $`H_A`$ by $U$
at cost at most $w$ by weighted Cauchy–Schwarz. The difference
is then controlled by the removed terms of
$`\sum_{ji}\sqrt{\lambda_i\lambda_j}U_{ji}T_{ji}`$.

- Below ratio $`\lambda_j/\lambda_i=a^2L^{-6}`$ the two column
  norms cost at most $`aL^{-3}`$.
- Above $`a^2L^6`$ the two weighted row norms cost at most
  $`w/(aL^3)`$.
- Between these limits one row and one column cost at most
  $`5\sqrt w(6\ln L)^2/b^2`$ after the multiplier loss.

Each term is $`o(a/L)`$. Zero Schmidt weights do not contribute.
Consequently $`|\langle\Omega,H_A V\Omega\rangle|\ge a-o(a/L)`$.

To bound $`p=m(V)`$, use a separate matrix $N$ equal to $`H_B`$
times the mask

```math
n(v)=\tfrac12\left|[-1,1]\cap[v-4b-1,v+4b+1]\right|,
```

evaluated at $`v_{jk}`$ and zero on null rows and columns.
Here bars mean interval length. The mask is one through absolute
value $`4b`$ and zero from $`4b+2`$ onward. Translated indicators
divided by $`\sqrt2`$ give row and column feature norms
$`\sqrt{4b+1}`$ and one. Thus $`\|N\|\le\sqrt{4b+1}`$.
The parent's alternative floor mask also works because each floor
difference gives disjoint row and column blocks and there are
$`O(b)`$ differences. In either case every retained term costs
at least $`(L-4b-2)\lambda_j |N_{jk}|^2`$ by the entropy bound.
Right multiplication by $`D_B`$ and entrywise filtering cannot
increase this weighted row norm.

On the filter support of $`V_{ji}`$, a path through $k$ with
$`e^{-3b}\le\lambda_k/\lambda_i\le e^{3b}`$ uses only the
plateau of $N$ by addition of log ratios. Let $F$ retain the
other entries of $`D_B`$, including null rows and omitting
null columns. Define

```math
E_0=\sum_{ki}|\sqrt{\lambda_i}(D_B)_{ki}-\sqrt{\lambda_k}(D_A)_{ik}|^2=\|(D_B-D_A)\Omega\|^2=O(d+w).
```

The **transpose** in this expression is essential. On the large
ratio tail charge the column weight directly to
$`e^{-3b}\lambda_k`$. On the small ratio tail use twice the
squared discrepancy plus twice $`\lambda_k |(D_A)_{ik}|^2`$.
Summing the row norms of the contractions gives
$`\sum_{ki}\lambda_i |F_{ki}|^2\le2E_0+3e^{-3b}`$.
After filtering the product $`(H_B-N)F`$, the squared weighted
row norm is at most

```math
a^2 e^b (1+\sqrt{4b+1})^2(2E_0+3e^{-3b})=o(a^2).
```

Indeed $`d+w=O(a\sqrt L)`$ and $`b=o(L)`$. No dimension or
minimum nonzero weight enters. By the triangle inequality,

```math
\sqrt p\le\sqrt{J_y/(L-4b-2)}+o(a).
```

The leading estimates already force both $`J_y,J_x`$ to be
$`(1+o(1))a^2L`$ since their sum is at most twice the probe
budget. Hence $`p\le(1+o(1))a^2`$.

Now compress using qubit amplitudes
$`\sqrt{I-VV^*}`$ and $`V^*`$, an isometry. The same fair
symmetrization gives diagonal $`(1-p,p)`$ and coherence magnitude
$`r=|\langle\Omega,H_A V\sqrt{I-VV^*}\,\Omega\rangle|`$.
The square root costs at most $p$ by Cauchy–Schwarz and
$`(I-\sqrt{I-VV^*})^2\preceq VV^*`$. Thus $`r\ge a-o(a/L)`$.
With smaller eigenvalue $q$, $`p-q\ge r^2\ge a^2-o(a^2/L)`$.
Consequently $`p/a^2\to1`$ and $`q/a^2\to0`$. For either $z$
use $`h(z)=z(L+1)-a^2(z/a^2)\ln(z/a^2)+O(z^2)`$.
Continuity of $`x\ln x`$ at zero and one now gives
$`J_x\ge h(p)-h(q)\ge h(a^2)-o(a^2)`$. Exchanging parties
gives the same for $`J_y`$. Summing the two half charges and
converting to bits proves the stated coefficient.

## Controls

The [numerical replay](i20-check-receiver.py) computes both
conditional mutual informations by Schmidt entropies on ten
purified circuits, including input-reference basis rotations
across the two parties. The normalized additive coefficient at
angle $`10^{-6}`$ is about 1.221387, approaching 1.221348.
It also runs 36 complex examples through dimension 128 with
repeated eigenvalues, zero modes and nontrivial matrix tails.
These are floating controls on finite inequalities. The numerical
bandwidths keep $`L-4b-2`$ positive at moderate $L$ and do not
simulate the asymptotic limit.

[Lean](i20-check-receiver.lean) verifies `ReceiverReview.far`
for the uniform squared column bound given the entrywise squared
discrepancy inequality and row contractions. Only `propext`,
`Classical.choice` and `Quot.sound` occur. Both parents' Python
and Lean checks passed. The information, spectral and asymptotic
arguments are handwritten. Use NumPy 2.3.4 and Lean 4.19.0 with
built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-receiver.py
file="$PWD/metrics/information-dec20/i20-check-receiver.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen on conditioning with measured labels in place of the
purifying reference, omitted receiver work or a changed input law.
Finite-gain optimality and priority are separate.
