# Independent check of the three-party deletion counterexample

**CHECK · i20-check-many · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the GHZ game](i20-timing-many.md) at
`a82bf47afca28d88c39f9540a68f6fc0ee8baf02`. I saw the title and
supervisor brief before recording possible alternative high-dimensional
optima, redundant settings, adaptive tag responses and cancellation
of the coherent signal. The [two-party review](i20-check-bipartite.md)
supplies the marginal price convention. No result about an erasure
curve is needed.

The game has three independent uniform private questions of sizes
$`6,320,320`$, one answer sign per party and a deterministic target
sign. Score the target times all answers on every trial. Allow any
finite prior input-independent entanglement. The no-message
supremum is attained at $`u=(7+6\sqrt2)/150`$. Every single
setting deletion without renormalizing the law costs at least

```math
\frac{1}{324\cdot150}.
```

This improves the verified margin for this construction. Nevertheless
gain $`\delta\downarrow0`$ requires and suffices to spend marginal
message entropy of order $`\delta^2\log_2(1/\delta)`$. Thus positive
whole-setting gaps do not imply a gain bound linear in discarded
wire probability for general three-party games.

## Operator bounds and attainment

Use the [23 coefficients](i20-timing-many.md#the-23-terms-that-determine-the-value)
of $K$ in the parent, also listed explicitly by `support` in
[the independent replay](i20-check-many.py). Work in a shared
unit vector $`\psi`$, purifying if necessary. Local observables are
Hermitian contractions. The identities below also permit a zero
observable at a deleted setting.

For the first group, move Bob's sum or difference onto the bra
and Charlie's onto the ket. Alice's intervening operator has norm
at most one. Bound each contribution by half the sum of the two
squared vector lengths. By the parallelogram identity the sum over
both signs is bounded by four. Call the deficit $`d_0`$.
Let $`d_1,d_2,d_3`$ be the shortfalls below one for the following
three product expectations in order

```math
A_ZB_1C_0,\qquad A_ZB_0C_1,\qquad A_XB_2C_2.
```

Let $`c_A,c_B,c_C`$ be the deficits from $`2\sqrt2`$ of the three
CHSH expressions in the order of the party using its rotated settings.
Indeed with local $`U,V`$ and remote $`R,S`$, Cauchy–Schwarz gives

```math
\langle U(R+S)+V(R-S)\rangle\le 2\sqrt{\|U\psi\|^2+\|V\psi\|^2}\le2\sqrt2.
```

Write $D$ for the sum of all seven deficits. If $W$ denotes the
sum of $`1-\|M\psi\|^2`$ over Bob's and Charlie's ten observables,
then $`D\ge W/2`$. In the three products use the same half sum
bound for Bob and Charlie, covering their first three labels once
each. For their two rotated pairs use the tangent to $`2\sqrt x`$
at two, paying at least $`1/\sqrt2`$ per unit squared-norm loss.

For attainment, among Pauli strings using identity, $Z$ and $X$,
only $`III,ZZI,ZIZ,IZZ,XXX`$ have nonzero GHZ expectation, all one.
Bob and Charlie use $`I,Z,X`$, with rotated settings
$`(Z\pm X)/\sqrt2`$ on all parties. Alice uses $`Z,X`$ at those
names. For her plus and minus use $`\mathrm{diag}(1,s)`$ and
$`\mathrm{diag}(t,1)`$ for arbitrary $`s,t\in[-1,1]`$.
The first group gives $`2+2`$ independently of these parameters,
the three products give three and each rotated pair gives
$`2\sqrt2`$. Hence the sparse maximum is $`K_*=7+6\sqrt2`$.

## Uniform deletion bound

Delete either partial Alice setting, retaining the sign $`\sigma`$
of the other. Replace each remaining contraction $M$ by the
reflection with diagonal blocks $`M,-M`$ and common off-diagonal
block $`\sqrt{I-M^2}`$ on a local auxiliary qubit initially zero.
All products involve only one setting at each party so all deficits
are preserved. This step is only for the sparse deletion estimate.
The squared-norm penalty for the tags uses the original contractions.

Put $`e_i=\sqrt{2d_i}`$. The surviving first-group expectation is
bounded by $`2\|(C_0+\sigma C_1)\psi\|`$. Since $`4-2x\ge(4-x^2)/2`$,
the parallelogram identity gives
$`\|(C_0-\sigma C_1)\psi\|\le e_0`$. Each of the three perfect
products above moves $`\psi`$ by $`e_i`$ for its own index.
Thus $`P=A_Z B_1 C_1`$ approximates $`\sigma I`$ on the state to
$`e_0+e_1`$, and $`Q=A_X B_2 C_2`$ approximates identity to $`e_3`$.
Both orders of their product approximate $`\sigma I`$ on the
state to $`e_0+e_1+e_3`$.

For a rotated pair put $`H=(R+S)/\sqrt2`$. Expanding the two
squared norms gives

```math
\|(U-H)\psi\|^2+\|(V-(R-S)/\sqrt2)\psi\|^2=\sqrt2\,c.
```

Since $U$ commutes with $H$, $`RS+SR=2(H+U)(H-U)`$. The
anticommutator on the state has norm at most
$`2(1+\sqrt2)2^{1/4}\sqrt c\le6\sqrt c`$.
This is the elementary CHSH sum-of-squares step, compare
[Bamps and Pironio, section II](https://arxiv.org/pdf/1504.06960#page=2).

For the corresponding local pair $`Z',X'`$ the remote
$`R,S`$ reproduce the two local observables on the state with
errors $`e_i,e_3`$. In particular

```math
Z'X'\psi-SR\psi=Z'(X'-S)\psi+S(Z'-R)\psi.
```

Reversing the roles bounds the opposite product. Thus the local
anticommutator costs at most $`6\sqrt c+2(e_i+e_3)`$. The index
$i$ is one for Alice and Bob and two for Charlie by the products
listed above.

Swap the local pairs successively between $`PQ`$ and $`QP`$.
At each swap other-party operators commute with the pair and
preserve norms. The alternating sum of the three adjacent vector
sums is $`(PQ+QP)\psi`$. Combining with both endpoint errors,

```math
2\le 2e_0+6e_1+2e_2+8e_3+6(\sqrt{c_A}+\sqrt{c_B}+\sqrt{c_C}).
```

Cauchy–Schwarz bounds the square on the right by
$`[2(4+36+4+64)+108]D=324D`$. Hence $`D\ge1/81`$.
Deleting Alice's $Z$ or $X$ costs a whole perfect product and
deleting a rotated Alice label costs at least $`2\sqrt2-2`$.
A whole Bob or Charlie deletion costs at least $`1/2`$ by $W$.

## Reconstructing the full table in a rotated basis

Give Bob and Charlie private independent uniform six-bit tags
$`d,e`$. For each missing base triple $`(a,j,k)`$, with Alice
numbered from zero, use $`s=1+10a+2k`$ and $`t=1+10a+2j`$.
Write $`\chi_i`$ for the Walsh character indexed by the six bits
of $i$. One can generate the sign by multiplying $`\chi_t(e)`$
by $`\chi_s(d)`$ when $`\chi_t(e)=\chi_{t+1}(e)`$ and by
$`\chi_{s+1}(d)`$ otherwise.

Rotate the two Charlie characters to
$`v_\pm=(\chi_t\pm\chi_{t+1})/\sqrt2`$. They remain orthonormal
for the uniform measure. This missing block is exactly

```math
\frac{\chi_s(d)v_+(e)+\chi_{s+1}(d)v_-(e)}{\sqrt2}.
```

Thus it pairs two orthogonal coordinates with coefficient
$`1/\sqrt2`$. For each fixed Bob label the pairs of Bob
coordinates never repeat. The same holds at fixed Charlie label
for the rotated pairs. All these coordinates are orthogonal to
constants. The replay verifies this directly with the integer
sign matrices $M$ of size 64. Each has zero sums on both axes and
$`MM^\mathsf{T}M=2048M`$. Its two nonzero singular values are
$`64/\sqrt2`$. The column spaces at a fixed Bob label are mutually
orthogonal, as are the row spaces at fixed Charlie label.

For arbitrary tag-conditioned responses take the vector coefficients
of $`B_{j,d}\psi`$ and $`C_{k,e}\psi`$ in these bases. In the
constant coordinates the contribution to 150 times bias is exactly
the sparse score on tag-averaged contractions. Compute $W,D$ for
these averages. Bessel's inequality after removing constants
bounds total squared norm of the used nonconstant coefficients
by $W$. Alice's operator between the two vectors in each pairing
is a contraction. Thus the missing triples together contribute
at most $`W/(2\sqrt2)\le D/\sqrt2`$. In particular 150 times
bias is at most $`K_*-D/4`$, attained at the untagged optimum
by ignoring tags.

Deletion can be represented by zeroing that single observable.
Deleting an Alice label costs at least $`1/81`$ in $D$.
Deleting a single tagged Bob or Charlie label gives an averaged
contraction of norm at most $`63/64`$, hence
$`D\ge[1-(63/64)^2]/2=127/8192\gt1/81`$. These cases cover
all 646 deletions, with the same absolute normalization.

## Recovering and pricing the signal

On the plus question Alice measures in the computational basis.
Her outcome one occurs jointly with this question with probability
$`r=1/12`$. At $`s=0`$ in Alice's plus observable this event
uses a fair answer and contributes zero. The other trials already
supply the entire optimum, with Bob and Charlie measuring as above
before transmission.

On the event prepare a control with amplitudes
$`\sqrt{1-p},\sqrt p`$, where $`0\lt p\le1/2`$. Send an active
flag and two blank data registers only on the second branch,
sending a vacuum on the other branch and on non-event trials.
Take a fixed three-hop tour from Alice through Bob and Charlie
back to Alice. Copy their local recorded setting and answer into
the respective active slots by reversible controlled additions.
At Alice apply the target sign times both recorded answers,
denoted by $m$, as the active phase. Reverse all three hops and
copies. At Alice erase the active flag controlled by her retained
qubit. For each record the resulting control is
$`\sqrt{1-p}|0\rangle+m\sqrt p|1\rangle`$ with a common blank
travel register. Measuring $X$ gives signed bias $`2\sqrt{p(1-p)}`$.
The old records are retained on both branches and therefore do
not reveal which branch was taken.

Every send has active mass $`rp`$ and fixed active dimension at
most $`640^2`$. The vacuum block separates because Alice's
orthogonal control records persist through the last return.
Thus $`\delta^2=p(1-p)/36`$, total leading loss is at most
$`6rp\le36\delta^2`$ and total entropy at most
$`6[H_2(rp)+rp\log_2(640^2)]`$. No signal announcing event
membership is supplied to the other parties.

For the reverse bound project each message onto a leading eigenket
of its true marginal. Against true vector $x$ and projected vector
$y$ the squared error after insertion of $P$ is
$`\|P(x-y)\|^2+\|(I-P)x\|^2`$. Summing the increases gives squared
distance at most total leading loss $L$. The projected map is a
product of local contractions and hence has unnormalized score at
most $u$ by pulling back each answer observable. The two scores
differ by at most $`2\sqrt L`$. If the total price is below one
bit, grouping each spectrum into the leading eigenvalue and the
remainder gives $`L\lt1/2`$ and price at least $`H_2(L)`$ by
concavity. Therefore the price is at least $`H_2(\delta^2/4)`$
for small gains, as claimed.

## Reproduction

The independent integer and rational replay checks 614,400 signs
(333,824 positive), incident subspace dimensions, nine combinations
of $`s,t\in\{-1,0,1\}`$ for the GHZ strategy and both phase signs
at four rational probe amplitudes. The dimension-64 block products
fit signed 64-bit integers. Both parent checks passed.
[Lean](i20-check-many.lean) verifies `ManyReview.transfer` and
`ManyReview.aggregate` for the product reversal norm and the
improved error budget. They use `propext`, `Classical.choice` and
`Quot.sound`. The other operator, tag and communication arguments
are handwritten. Use NumPy 2.3.4 and Lean 4.19.0 with built Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-many.py
file="$PWD/metrics/information-dec20/i20-check-many.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen if deletion renormalizes the law, a selector is free or
classical records cannot be copied coherently. No minimality or
priority claim.
