# Independent check of the modular walk upper bound

**CHECK · i20-check-walk · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the homogeneous construction](i20-rank-walk.md) at
`e7d435c9ed58755ad6f8d10e12e42e751fe9dba6`. Prior exposure was
the [13-letter witness check](i20-check-two.md) and supervisor's
exact-prefix implication. My frozen failure tests were aliasing
on both residue axes, the sign update, normalization outside the
encoded vectors and an uncharged counter. Below I compute the
continuation metric explicitly on the entire space.

For the same stationary 13-letter target, for $`N\ge1`$ and
$`0\lt\varepsilon\lt1`$ a homogeneous complex quantum generator
of dimension $`O(\sqrt{1+\log(N/\varepsilon)})`$ achieves TV at
most $`\varepsilon`$ on the full first $N$ letters. This includes
all persistent sector labels. The generator starts from its
own initial state and uses no free past outputs, shared seed or
time-dependent control.

## Hidden run expansion

Use the [scaled target matrices](i20-check-two.md#cone-checks).
Temporarily remove the common probability factor $`1/64`$.
The two diagonal axes suffice for all diagonal outputs. Split the
initial state equally on these axes. The other rays are
$`S_\sigma(t)=(t,\sigma,1/t)`$ with $`t=t_0 8^k`$,
$`t_0\in\{1,4\}`$ and $`\sigma\in\{-1,1\}`$.
Their normalizing trace is $`t+1/t`$.

For each sign $s$ the active letters $`B_s,I_s,D_s`$ adjust $k$
by $`-1,0,1`$ respectively and replace the sign by $`s\sigma`$.
On the first axis the multipliers are $`1/8,1,8`$ and on the
second their reciprocals. The total scaled active probability
is $`p=2(8+1+1/8)/64=73/256`$ on every ray.

Each terminal branch starts a fresh run. A reset outputs
$`S_s(1)/2`$ at weight equal to the incoming trace. A probe sends
the weight $`t+1/t+2s\sigma`$ equally to the two axes, and on
a unit axis uses weight one. Completion gives the two diagonal
entries $`(156t+352/t)/16,(478t+180/t)/16`$ with the same
linear rule on the axes. For $`T_s`$ write $`a=t/4+1/t`$.
Directly expanding the output in the two rays $`S_{\pm s\sigma}(4)`$
gives coefficients $`(a\pm5/4)/2`$. Each output ray has trace
$`17/4`$ so the normalized branch weights are
$`17(a\pm5/4)/8`$. These are nonnegative by the gap around two.
An axis input to $`T_s`$ gives the two diagonal branches
$`4a,a/4`$ using the corresponding linear expression for $a$.
All these rules apply to unnormalized inputs, with the common
scale restored for sampling. No hidden outcome is part of the
reported word.

## Two residue axes and two directions

Let $`m\ge4`$ and take moduli $`p_1,q_1,p_2,q_2`$ as the first
powers of $`2,3,5,7`$ respectively above $`\sqrt{2m}`$.
A collision on both axes of one pair in $`[-m,m]`$ would make
the difference divisible by a product greater than $`2m`$.
A nonzero index there cannot be zero modulo two moduli for the
same reason. These are separate requirements. The first makes
the assigned entries unambiguous and the second leaves a usable
pair even when one residue lies on an excluded axis.

Write $`g=\sqrt t/2-1/\sqrt t`$, $`b=g|_{k=0}=\pm1/2`$
and $`c_k=b/g`$. On each rectangular cross matrix $`C_j`$ use
one at the origin, zeros on the rest of both axes, and assign
$`2c_k/l`$ at available pairs, where $l$ is their count. All
other entries are zero. For positive $k$, $`g\ge3\sqrt t/8`$.
For negative $k$, $`-g\ge3/(4\sqrt t)`$. Thus
$`|c_k|\le(4/3)8^{-|k|/2}`$ off zero. Doubling requires a modulus
dividing $k$ and hence $`|k|\ge3`$. The nonorigin squared
Frobenius budget on each matrix is at most
$`(32/9)(1/7+3/(64\cdot7))\lt1`$. Together with the isolated
origin this gives operator norm one. For
$`C=C_1\oplus C_2`$, the block Gram matrix with identity
diagonals and cross block $C$ is PSD. Consequently there are
isometries $`V,U`$ into a common terminal space with
$`V^*U=C`$.

Let $`e_k`$ be the two standard vectors on the first axes in
direct sum, divided by $`\sqrt2`$. Let $`f_k`$ be the analogous
second-axis vector. Their terminal images have inner product
$`c_k`$ throughout the fitted interval. Keep the two lists in
**separate** internal spaces, since the terminal images can
coincide at zero. Internal cyclic permutations implement both
directions exactly, including immediate reversals. A simultaneous
wrap by the product of all moduli returns the inner product to
one outside the interval. It does not restore the nonperiodic
amplitudes, so individual branch probabilities need not remain
correct there.

## Explicit normalization on every complex input

In a sector $`(t_0,\sigma)`$ use three coordinate groups with
vector $`(v,w,u)`$. Set $`x=\|v\|^2,z=\|w\|^2,h=\|u\|^2`$
and $`c=\mathrm{Re}\langle v,w\rangle`$. The intended ray uses
$`(\sqrt t\,e_k,e_k/\sqrt t,f_k)`$ and has $`h=c=1`$.
Write $`y=V(v/2-w)`$. For each sign, before scaling, the
minus and plus terminal weights for $`T_s`$ are

```math
\frac{17}{8}\|y-bUu\|^2,\qquad \frac{17}{8}\left(\|y+bUu\|^2+\frac32 h\right).
```

For the ray $`g^2=a-1`$ and the interference in the fitted
range is $`2gbc_k=1/2`$, giving the required weights. On any
vector their sum is $`17(x/4+z-c+h)/4`$. Indeed the cross
terms cancel, irrespective of the residues. The two resets sum
to $`2(x+z)`$, and the probes use squared norms of
$`v\pm\sigma w`$, also summing to $`2(x+z)`$. Including the
completion and both $`T_s`$ signs, the total terminal effect
after scaling is the quadratic form

```math
H=\frac{183}{256}(x+z)+\frac{17}{128}(h-c).
```

Each active Kraus matrix permutes signs and shifts the first two
groups identically by $`j\in\{-1,0,1\}`$ on the first axes
and the third on the second axes. The respective multipliers
are $`8^{j/2}/8,8^{-j/2}/8,1/8`$. Summing pullbacks over all
six active letters multiplies $`x+z`$ by $`73/256`$ and
$`h-c`$ by $`6/64`$. Thus the **closed form** for the
continuation metric is

```math
G=x+z+\frac{17}{116}(h-c)\ge\frac{215}{232}(x+z)+\frac{17}{116}h.
```

The bound uses $`2c\le x+z`$. On scalar diagonal sectors take
$G$ to be the usual norm squared. Terminal effects there sum
to $`183/256`$ times that norm. Hence on the whole direct sum
$`G=H+\sum_l A_l^* G A_l`$ for the unnormalized active matrices.
Cross-sector coherences cause no extra terms because each active
letter is a permutation of sectors with block maps and each
terminal effect is block diagonal. The parent series gives the
same metric by contraction of the active sum on identity.

In particular $`G\gt0`$ on every nonzero vector and gives exactly
the target traces on encoded rays, even outside the fitted interval.
Conjugate active matrices by $`G^{1/2}`$ and transform each
terminal effect $E$ to $`G^{-1/2}EG^{-1/2}`$. Each branch then
prepares its prescribed normalized next ray, with the same
$`G^{1/2}`$ transformation on vectors. An effect with spectral
decomposition $`\sum_i d_i |i\rangle\langle i|`$ preparing
$`|\phi\rangle`$ has Kraus operators
$`\sqrt{d_i}|\phi\rangle\langle i|`$. Branches are summed for
each visible label. The transformed effects sum with the active
Kraus squares to identity, proving trace preservation for arbitrary
complex inputs. The auxiliary terminal space only supplies effects.

## Coupling and cost

Start with the equal transformed axis mixture. Given a matched
hidden history, active transition weights are correct by the
metric identity. Each update leads to the encoded next ray since
the amplitude scale is $`1/8`$. For $`|k|\le m`$ terminal
weights and branch preparations also agree. Couple all outcomes
until an active displacement first leaves this interval. This
stopping rule is only for the analysis. To reach overflow requires
at least $`m+1`$ consecutive active letters with no terminal
reset, even when the walk can reverse. At any potential starting
position the probability of such a string is $`p^{m+1}`$ by
successive conditioning. A union bound gives TV at most
$`Np^{m+1}`$ for the hidden process up to first disagreement,
hence also for the full observed strings. Through length $m$
agreement is exact.

Use $`m=\max\{4,\lceil\log(N/\varepsilon)/\log(1/p)\rceil\}`$.
The dimension is
$`2+4(2(p_1+p_2)+q_1+q_2)`$, since both first-axis copies are
counted in each of four sectors. Each modulus is at most its base
times $`\sqrt{2m}`$. There is no separate exponent or elapsed-time
register. The [exact homogeneous lower bound](i20-check-two.md#separate-homogeneous-exact-prefix-check)
at `b78f98641` is independent of this construction. This review
makes no fixed-error stability inference.

## Controls and boundaries

The [independent replay](i20-check-walk.py) sums hidden branches
with rational arithmetic on all 28,561 length-four words, comparing
decoded states with integer target matrix products at each prefix.
Separately it constructs ten finite matrix examples, using both
base labels at five cutoffs. It tests the two excluded axes and
joint wrap, PSD terminal effects, both cyclic directions, branch
weights, total mass beyond the fitted range and trace preservation
as an operator identity on the **full sector**. These matrix tests
use floating point. The largest spectral residual on this run
was below $`4\cdot10^{-16}`$.

[Lean](i20-check-walk.lean) verifies `WalkReview.continuation`,
`lower` and `encoded` for the scalar forms, including arbitrary
terminal interference and the positive metric bound. Only
`propext`, `Classical.choice` and `Quot.sound` occur. Both parent
replays passed. The modular assignment, general CP construction
and coupling are handwritten. Use NumPy 2.3.4 and Lean 4.19.0
with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-walk.py
file="$PWD/metrics/information-dec20/i20-check-walk.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The [regular polygon comparison](https://arxiv.org/pdf/1409.4379v1#page=5)
motivates periodic factorizations. The nonperiodic multipliers
remain explicit in the present construction. Reopen for a single
generator required to work at every horizon with fixed memory,
or a model charging additional within-letter workspace. Priority
remains open.
