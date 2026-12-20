# Which changes of measure preserve the private rate bound?

CHECK · `i20-check-coefficient` · 20 December 2026. Reviewed the
[signed bound](i20-coins-coefficient.md) at `1dca85885` and its
[coupling premise](i20-coins-exponent.md) at `5fe40b3db`.
Prior exposure includes the [rate](i20-check-private.md) and
[first tilt](i20-check-strong.md). Before reading the two new proofs
I singled out adaptive mask shifts, singular entropy derivatives,
loss of strictness at high degrees and illegitimate exchange of limits.

**Confirmed within the four-letter model.** Take a private protocol with
uniform input $X$, fixed message alphabet of log size $nR$, independent
reveals $A$ of density $`r=1/3`$ seen only at the decoder and report $Z$.
Both parties can randomize. Put $`q=1-r`$, $`\ell=\log_2 3`$,
$`d=2-\ell`$, $`R_*=qd+1/3`$. Let $Q$ be any law on the input, message
$J$, mask and report with both of these divergences in bits at most
$`n\kappa`$.

* Full divergence to the actual protocol law.
* Input-report divergence to the ideal law of uniform input and a
  uniformly chosen word differing everywhere from that input.

For $`R\to R_*`$ from either side and $`0\lt\kappa\to0`$,
set $`\rho=\sqrt\kappa`$ and $`\mu=\mathbb E_Q|A|/n-r`$. Then

```math
R_*-R\le (2+d)\mu+o(\rho). \qquad (1)
```

There is no conditional mask law prescribed under $Q$. This distinction
matters when restricting a common mass to exceptional observations.

## Independent check of the conditioning

The second divergence implies validity and bounds the entropy deficits
of $X$ and of $Z$ given $X$. The first bounds the information between
input and report given message and actual observation, by the decoder
Markov property under the reference law. It also bounds the sum of
expected binary divergences of the sequential mask probabilities
$`p_i=Q(A_i=1\mid X,J,A_{\lt i})`$ against $r$. Thus
$`\mathbb E(p_i-r)^2=O(\kappa)`$ for a uniform site.

Use the parent's sequential uniforms with second threshold
$`b=r+10^{-4}`$ producing mask $B$. Given $`X,J,A`$ these uniforms
are independent on a product of intervals. Resample the report
independently given the same data. This realizes **the new law** even
if conditioning on the report originally changed the mask.

Write $`K=\kappa\log_2(1/\kappa)`$. Against the parent's product reference
for pairs, each conditional divergence costs $`O((p_i-r)^2+\kappa)`$
within half the threshold gap and $`O(\log(1/\kappa))`$ otherwise.
The latter range has probability $`O(\kappa)`$, so
$`I(X;A,B\mid J)=O(nK)`$. Also $`\mathbb E|A\setminus B|=O(n\kappa)`$.
Giving the actual observation after the buffered one therefore costs
$`O(nK)`$ in additional input information. Giving the buffered observation
after the actual one costs at most
$`n\ell(b-r-\mu)+O(nK)`$, by adjoining the valid report first and
counting only newly revealed letters. Conditioning on the buffered
observation as well as the actual one cannot increase the residual
input-report information here, by the independent resampling.

Extend $B$ independently to density $t$ to get $T$. Use the parent's
$P$ for the input letter posterior given the message and other extended
observations. Write $`\Delta=\ell-\mathbb E H(P)`$,
$`j=H(J\mid X)/n`$. The arrival-order identities from the prior tilt
review apply with base $b$, since $B$ is independent of input and
message. The lower bound on remaining input entropy per site after the
actual observation and message is $`2q-R+j-2\mu-O(\kappa)`$.
The upper bound is $`(q-\mu)\ell-\int_b^1\Delta+O(K)`$.
This leaves exactly $`-d\mu`$ in the rate lower bound. The integrated
collision cost $`\int_b^1\mathbb E(P\cdot V)`$ is $`O(K)`$ by the same
arrival order, where $V$ is the response at a buffered erasure.

## A bound that includes null reveals

Condition on $`F=(X,J,i,T\setminus\{i\})`$. Write $`U`$ for the vector
of report probabilities at this site given $`X,J,A,i`$.
Let $`\theta`$ be the probability of a buffered reveal given those data,
$`v=(1-\theta)/(1-b)`$, $`p=\mathbb E[A_i\mid F]=r+\eta`$ and
$`\xi=1-qv-A_i`$. Write $`E_F`$ for conditional expectation.
Then $`E_F v=1`$, $`E_F\xi=-\eta`$ and
$`\mathbb E\xi^2=O(\kappa)`$, since on the good threshold range
$`\xi`$ vanishes at reveals and equals $`(r-p_i)/(1-p_i)`$ at erasures.

Set $`y=A_i/p`$ if $`p\gt0`$ and $`y=v`$ otherwise.
Then $`E_F y=1`$, $`V=E_F[vU]`$ and the true reveal vector
$`D=E_F[yU]`$ defaults to $V$ on a null branch. The effective signed
vector $`L`$ satisfies $`rL=E_F[(1-qv)U]`$. For the actual and reference
inside responses $O$ and $`O_0`$, respectively, use weights

```math
a=1-(1-t)v,\quad c=(t-r)v+ry,\quad tO=E_F[aU],\quad tO_0=E_F[cU],\quad a-c=\xi+\eta y .
```

These identities include $`p=0`$. On active intervals $`t\ge2/5`$,
$`c\ge1/15`$ since $`v\ge1`$ at erasures and $`y\ge1`$ at reveals.
Also $`y\le3c`$. By weighted Cauchy–Schwarz on each output component,

```math
t\|\sqrt O-\sqrt{O_0}\|^2\le t\sum_{z:O_0(z)\gt0}\frac{(O(z)-O_0(z))^2}{O_0(z)}\le E_F[(a-c)^2/c]\le30E_F[\xi^2]+6\eta^2.
```

A zero reference component forces a zero actual component. The last
step is [formalized](i20-check-coefficient.lean). The expected squared
root distance is thus $`O(\kappa)`$ even as $p$ vanishes.
Also $`r(L-D)=E_F[\xi U]+\eta D`$ has second moment $`O(\kappa)`$.
This permits use of the genuine $D$ from the start at cost $`O(\rho)`$
in the preliminary entropy and square estimates, since entropy is
Lipschitz in square roots on this alphabet.

## Strictness and the derivative

For the [weights](i20-coins-private-weights.txt) I recomputed the
integrals directly at $b$. In the independent antiderivative,
multiply each old power integral on the **new** interval by
$`(2b/(1-b))^k`$. For $`k\ge50`$ the log slope at most $`-4`$ bounds
the unweighted power integral by $`1/200`$. The minimum certified
slack exceeds 0.001045, including the constant. All 80 endpoint
strictness tests passed and $`m_0=\int M=1+16569/25000000`$.

Thus the erased correction controls $`\int\mathbb E(1-\|V\|^2)`$
by the independent-bit expansion. The signed square correction is
nonnegative since the same expansion for $L$ uses squared real
coefficients and the weight changes sign once with zero integral.
Replacing $L$ by $D$ costs $`O(\rho)`$ here. The local collision
repair for $D$ costs $`O(K^{3/4})`$. Indeed a violating sequence at
vanishing collision cannot have a limiting unused letter, since
uniformizing the input on the whole complement would then give strict
slack. The smaller mass at each letter is consequently bounded by a
constant times the collision, sufficient by entropy continuity.

The preliminary inequalities therefore sandwich $`\int\Delta`$
between $`\max(0,m_0(1/3-j))-O(\rho)`$ and $`1/3-j+o(1)`$.
Hence $`j\to1/3`$ and both integrated slack and erased impurity
vanish. At a limiting point mass $V$ the endpoint tests strictly
favor equal splitting between the other two valid letters and zero
mass on the erased point. Convex interpolation preserves strictness.
Compactness on each closed active interval gives this profile in
probability for $`(V,D)`$.

Now $`E_F[\xi(U-V)]`$ costs $`o(\rho)`$ in integrated mean norm.
Reveals contribute only on exceptional thresholds. On erasures
$`v\ge1`$ and $`E_F[v\|U-V\|^2]\le1-\|V\|^2`$, so Cauchy–Schwarz
suffices. Thus $`r(L-D)=\eta(D-V)+o_{L^1}(\rho)`$. The square change
is $`\eta/r+o_{L^1}(\rho)`$ and its leading term integrates to zero
against the square weight since $`\mathbb E\eta=\mu`$ at every density.

For entropy, use the template with mass $`1-r/t`$ on a largest atom of
$V$ and $`r/(2t)`$ on each other valid letter. Subtract its entropy
tangent from entropy and express the difference in square roots.
The gradient is continuous even at zeros and vanishes at the template.
Its supremum on the segment between the two root vectors tends to zero
in probability and is uniformly bounded. The displayed root estimate
and Cauchy–Schwarz make the integrated residual $`o(\rho)`$.
The tangent gives $`\eta\log_2(2(t-r)/r)`$ for the change in
$`tH(O)`$ from $`tH(O_0)`$, up to the same error.
The mask information bound contributes
$`\mu\log_2(q/(t-r))`$ by differentiating the negative conditional
entropy $`-(1-p_i)h((t-p_i)/(1-p_i))`$ on good thresholds.
The averaged sum is $`2\mu`$. Therefore
$`\int\Delta\ge\max(0,m_0(1/3-j-2\mu))-o(\rho)`$.
Substitution in the input bound proves (1).

## Scope of transfer and checks

In the [critical converse](i20-coins-critical.md), a restriction of
the lifted common mass of size $`\beta`$ still has both dominations.
Normalize it and use $`n\kappa=-\log_2\beta`$. If its mass stays
bounded below on a subsequence, (1) has remainder $`o(n^{-1/2})`$
there, using a positive upper budget if needed. For total sent rate
$`R_*+u/\sqrt n+o(n^{-1/2})`$ this excludes such mass on
$`n-|A|\ge nq+(u/(2+d)+\tau)\sqrt n`$ for fixed $`\tau\gt0`$.
This is the signed input to that converse. Replacing the shift by an
unsigned divergence bound or interchanging fixed-gap limits would
lose this conclusion. No critical achievability or remainder review
is included.

[Python](i20-check-coefficient.py) uses exact fractions for the shifted
table and 195 conditional fibres including 45 null reveal branches,
15 negative entries and 216 shared zero components. The slope check
is numerical. Both parent scripts and Lean files passed. Lean 4.19.0
with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only
`propext`, `Classical.choice` and `Quot.sound` for `RevealReview.fibre`.
All information and limiting arguments are handwritten. Reopen for a
missing divergence bound or a decoder with extra input information.
No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-coefficient.py
file="$PWD/metrics/information-dec20/i20-check-coefficient.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
