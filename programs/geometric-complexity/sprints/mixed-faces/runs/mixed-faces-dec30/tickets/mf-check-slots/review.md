# Width for mixed moments on the available inequalities

**Confirmed.** Let $`p=m`$, $`d=m^2`$ and let $K$ be any fixed outer polytope in the [mixed-face experiment](../../../../SPRINT.md#the-common-experiment). Keep all the specified minimizing faces, including the cross products but no within-bank products. For all sufficiently large $m$, uniformly for $`\gamma\ge1`$, the minimum width is

```math
 b_\gamma(K)=\Theta\left(\mathrm{xc}(K)+
       \frac{pd}{\gamma\ln(2e\gamma)}\right).
```

Width counts inequalities of a real affine lift, with free equations and possibly unbounded fibers, minimized jointly over lifts and fixed atom preimages. For a test let $`I`$ be the available slots. At a label the requirement is

```math
 \sum_{i\in I}v_i\mathbb E[f_iZ^\top]=I_d/4,\qquad
 \mathrm{supp}(f_i)\subseteq U_i\times V_i,\qquad
 \sum_{i\in I}\|v_i\|_2\|f_i\|_{L^2}\le\gamma d .
```

Here $`U_i,V_i`$ are the support projections of the original slack at this label. All replacement pairs may be chosen jointly per test and label. The lower estimate needs only half the labels on a fixed positive fraction of uniform tests. The upper estimate works on every label of every test with the actual slack functions and one vector per available inequality per test, common across labels.

This CHECK is linked to `mf-norm` for [Available slots, section 1](https://github.com/amcnamara/research-complexity/blob/906ca09701e3abdc9e94008b06079043e27dddc1/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) at `906ca09701e3abdc9e94008b06079043e27dddc1`, including its supporting construction in section 2. My previous checks exposed the lower argument, the sign-pattern example and the idea of adding independent variables. I recorded that exposure and the erasure and vector-sharing tests before reading this source. I checked its constants and also derived a version using block majorities and a count of halfspace patterns. Both versions use surviving sign directions.

## Lower estimate

Take any affine lift with $B$ inequalities, free equations and possibly unbounded fibers. Choose a preimage of each one-selector atom once. Its slacks are fixed functions $`F_i(j,x,y)`$. A test chooses a side and a word independently at each label, leaving the other bank free. An available inequality has zero hits because its slack vanishes on the chosen preimages of **all** winning atoms. The permitted scalar replacements on each label are supported on the product of the two original support projections, exactly as in the [fixed-feature check](../mf-check-stability/review.md) at `4f83bc76d208561bae3ea59f1db0a410f50e2e95`.

Apply that result with $`n=3m`$ and $r=0$. If the same available list permits recovery on at least half the labels on a fraction $`\eta\gt0`$ of uniform tests, then

```math
 B\gt\frac{\eta pd}{32768\,\gamma\ln(2e\gamma)}.
```

Also $`B\ge\mathrm{xc}(K)\ge d`$. Indeed the mixed projection contains zero and every standard basis vector. In the direction space allowed by the equations, the common kernel of the inequality normals gives lines through any feasible point. Bounded output kills that kernel, so output dimension is at most the number of inequalities. Taking the maximum of the two lower bounds pays at least half their sum. The constants for partial success may depend on $`\eta`$.

## Testing adversarial erasure

Write $`\sigma=2x-1`$, $`\omega=2y-1`$ and $`Z=\mathrm{vec}(\sigma\omega^\top)`$. Fix a group size limit $`1\le L\le m`$. A slot in a group has sign names $a,b$ and slack $`1_{A_a}(\sigma)1_{A_b}(\omega)`$ on every label in the group, zero elsewhere. Here $`A_a`$ is a translate by coordinatewise sign multiplication of a common nonempty event of measure $`\alpha\le1/(256L)`$. A left choice erases exactly the slots whose first event contains the specified sign word, since the opposite event is nonempty. The right rule is identical.

Draw $`N=2048^2d`$ independent pairs of uniform sign names. Write $`W_i=\mathrm{vec}(a_i b_i^\top)`$. We need a single list with two simultaneous properties.

1. Every fixed choice on either bank erases at most $`N/(64L)`$ slots.
2. Every unit direction $v$ has at least $`N/32`$ indices with $`|\langle W_i,v\rangle|\ge1/4`$.

For the first property, the count $C$ for a specified word on one side satisfies $`\mathbb E 2^C=(1+\alpha)^N`$. The chance of exceeding the limit is at most $`\exp(-N/(256L))`$ by Markov and $`\ln 2\ge1/2`$. Union over $`2^{m+1}`$ choices costs less than $`1/8`$ in probability.

For the second, a single reading $`X=\langle W,v\rangle`$ has second moment one and fourth moment at most nine. Conditioning on the right signs gives at most three times the squared conditional variance. Expand that square over row pairs of the matrix of $v$. Cauchy–Schwarz and the sign-sum fourth moment bound give at most three times the square of the sum of squared row lengths, hence the factor nine. Thus $`3/4\le\mathbb E[X^2 1_{|X|\ge1/2}]\le3\sqrt{\Pr(|X|\ge1/2)}`$.

Here is a check without the ramp contraction. Count readings of magnitude at least $`1/2`$. If some direction has empirical fraction below $`1/32`$, choose one such witness. The sign domain is finite, so there are only finitely many different patterns. In a second independent sample that witness has fraction at least $`3/64`$ with conditional probability at least $`1-1024/N\ge1/2`$ by Chebyshev. The original failure probability is therefore at most twice the probability that some direction has a gap exceeding $`1/64`$ between samples.

Independently swap each matched pair with probability one half. The law is unchanged. Given the pooled sample, a fixed pattern produces a gap distributed as a signed average of $N$ numbers of absolute value at most one. Its one-sided tail at $`1/64`$ is bounded by $`\exp(-N/8192)`$ using $`\cosh s\le\exp(s^2/2)`$.

Each pattern is a union of two affine halfspace patterns on $`2N`$ points in dimension $d$. One halfspace gives at most $`\sum_{\ell=0}^{d+1}\binom{2N}{\ell}`$ patterns. Indeed, ties can be included by a tiny threshold shift. In the parameter space each new bounding hyperplane adds at most the number of regions cut out on it, giving the binomial recursion by induction. Bounding the sum by the binomial expansion at $`(d+1)/(2N)`$ gives failure probability at most

```math
 2\left(\frac{2eN}{d+1}\right)^{2(d+1)}
             \exp(-N/8192)\lt 1/8 .
```

Indeed the positive log term excluding the leading two is below $`68d`$, while $`N/8192=512d`$. A list satisfying both properties exists. **After** observing the list, even $L$ aligned choices erase at most $`N/64`$ positions in total. For every direction at least $`N/64`$ large readings survive. For the surviving set $I$ this gives

```math
 S=\sum_{i\in I}W_i W_i^\top\succeq (N/1024)I_d .
```

## A second choice of supports and actual slacks

Take $`k=\lceil\log_2(256L)\rceil`$. For large $m$ we have $`2k\le m`$ uniformly. Split each bank into $k$ blocks of size at most $`2m/k`$ with at most one even block. Start with the largest odd size at most $`m/k`$ in every block and distribute the remainder in pairs plus at most one single, each to a different block. For $`A_a`$ require a strict majority of signs to agree with $a$ in **each** block. A block succeeds with probability one half for odd size and at least one quarter for even size, since the central tie probability is at most one half. Therefore

```math
 \frac1{1024L}\lt 2^{-k-1}\le\alpha\le2^{-k}\le\frac1{256L}.
```

Let $`\delta_s`$ be the conditional mean of the aligned sign at position $s$. For a block of size $t$ and a sum $Y$ of $t$ independent signs, $`\delta_s=\mathbb E[Y\mid Y\gt0]/t`$ by symmetry. The numerator is at least $`\mathbb E|Y|\ge\sqrt{t/3}`$, using $`(\mathbb E Y^2)^3\le(\mathbb E|Y|)^2\mathbb E Y^4`$ and $`\mathbb E Y^4\le3t^2`$. Thus $`\delta_s\ge\sqrt{k/(6m)}`$. The moment at every label of the group has the same diagonal scaling

```math
 b_i=\mathbb E[F_i Z]=D_0 W_i,\qquad
 (D_0)_{(s,t),(s,t)}=\alpha^2\delta_s\delta_t,\qquad
 \|F_i\|_2=\alpha .
```

Here expectations use independent uniform bank words over the full cubes. Put $`R=6m/(\alpha^2 k)`$, so $`\|D_0^{-1}\|\le R`$. Use the same vector at every label,

```math
 v_i=\tfrac14(SD_0)^{-1}W_i\quad(i\in I).
```

Indeed $`\sum_{i\in I}W_i b_i^\top=SD_0`$, so the recovered matrix is exactly $`I_d/4`$. The inverse order matters for unequal blocks. Since $`\|W_i\|=m`$, the norm sum on any label is at most

```math
 \sum_{i\in I}\alpha\|v_i\|\le256\alpha Rm
       =\frac{1536d}{\alpha k}\le C_1\frac{L}{\ln(2L)}d
```

for an absolute $`C_1`$. Distinct groups use distinct indices. Their slacks vanish identically at labels outside the group, so the simultaneous choices of vectors are compatible.

Take a minimum lift of the specified $K$. Append one independent nonnegative coordinate per new index, ignored by the output. Above every atom, choose an old preimage and set these coordinates to the indicated zeros or ones before any tests. This product lift projects onto exactly $K$. Its new inequalities are counted once each. Put zero vectors on all available old indices and use actual slacks everywhere. Each slack is supported on its own support rectangle. Erased slots are omitted. The method relies on vanishing at the chosen preimages, without requiring vanishing on the entire lifted face.

For large $`\gamma`$ set $`u=c_0\gamma\ln(2e\gamma)`$, $`c_0=1/(4C_1)`$ and $`L=\min(m,\lfloor u\rfloor)`$. Above an absolute cutoff, $`u\ge2`$ and $`\ln(2\lfloor u\rfloor)\ge\ln u\ge\tfrac12\ln(2e\gamma)`$. The function $`x/\ln(2x)`$ increases on $`x\ge2`$, so the group budget fits even when $L=m$. The added count is

```math
 N\lceil p/L\rceil=O\left(d+\frac{pd}{\gamma\ln(2e\gamma)}\right).
```

When $L=m$ there is one group. Otherwise $`L\ge u/2`$. The additive $d$ is absorbed by $`\mathrm{xc}(K)`$.

For the bounded range from $`\gamma=1`$ up to that cutoff, use four cell indicators per label and bit pair, supported only at that label. If the fixed left bit is $q$, use cell $`(1-q,1)`$ with vector $`(1-2q)e_{st}`$. Its value in that coordinate is $`(x_s-q)y_t`$. On the right use $`(1,1-q)`$ for $`x_s(y_t-q)`$. Each chosen cell vanishes on all winners and has norm $`1/2`$. The corrected products have mixed moment $`I_d/4`$ by sign orthogonality. Hence cost $`d/2`$ in norm and $`4pd`$ extra inequalities suffice throughout this bounded range. This completes the uniform comparison.

## Audit of the pinned construction

* For the source's single binomial cap, the tail at $`\lfloor3m/4\rfloor`$ is exponentially small, uniformly below $`1/(256L)`$ eventually. At the first qualifying threshold $j$ the preceding mass ratio is $`j/(m-j+1)\lt3`$. This proves the stated strict lower probability. With $`s=\max(1,\lfloor\log_{24} L\rfloor)`$ independent pieces, the fourth-moment argument gives simultaneous positive deviations with probability at least $`24^{-s}\gt1/(256L)`$. They force the normalized sum above or equal to $`\sqrt{s}/2`$. Nesting of upper tails gives the height bound even with ties.
* For the source's ramp, including zero makes the deviation supremum nonnegative. For one sign, the sum of the two suprema is a supremum over pairs. Bounding the ramp difference by four times the absolute reading difference is valid because exchanging the pair preserves the other terms. This gives the contraction without an extra absolute-value factor. Symmetrization then costs two, and $`8m/\sqrt N=1/256`$ yields failure probability at most $`1/8`$ at deviation $`1/32`$. No independence of the erased indices and direction readings was used.
* With normalized directions $`W_i/m`$, the source's surviving Gram lower bound is $`N/(1024d)`$. For this Gram matrix $G$ the sum of squared dual lengths is $`\mathrm{tr}(G^{-1}GG^{-1})\le1024d^2/N`$. Cauchy–Schwarz yields total length at most $`32d`$, giving the stated norm after multiplying by the slack norm and dividing by the mixed-moment scale. I found no failed premise.

The conclusion concerns available mixed averages for the `slack` obligation. The added coordinates can have zero optimal multipliers and can be dropped without changing any output. This gives no such upper bound for a required pointwise identity, payment by optimal multipliers or a prescribed lift without redesign. Section 3 of the source and the local author's later results are outside this verdict.

## Replay and attribution

[Survivors.lean](Survivors.lean) verifies `survive` and `synthesize` in finite-dimensional real inner product spaces. Given the directional counts, erasure cap, moment pairing with a common linear distortion and its lower norm bound, it proves the surviving quadratic estimate, exact reconstruction and length bound $`256Rm`$. Both print only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic existence, block calculations, lift and width comparison are hand proofs. The lower estimate uses the previous independent stability result.

[erasures.py](erasures.py) uses the full sign grid on five bits with blocks of lengths two and three. This is an algebra check with much larger erasure probabilities than the asymptotic construction. Across 4,096 ordered tests on two labels, 517 distinct one-bank erasure sets all allow exact inversion. Reversing the inverse order fails on at least one bank in 3,968 tests. Four aligned left choices outside the deletion budget erase every name with equal first two signs, killing the sum of those coordinate directions. The replay also checks 16 cell cases and 2,239 binomial thresholds and block partitions.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-slots
python3 -B "$d/erasures.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Survivors.lean"
)
```

**Priority open.** The pinned argument uses the uniform small-ball method of [Koltchinskii and Mendelson, v1, Theorem 2.1 and proof](https://arxiv.org/pdf/1312.3580v1#page=7). The second sampling proof here is a specialization of the threshold counting principle in [Lecué and Mendelson, JEMS 2017, Lemma 2.3](https://ems.press/content/serial-article-files/32190#page=9), which gives a uniform empirical fraction under a VC dimension bound. [Wang, v1, Theorem 3.1](https://arxiv.org/pdf/1403.5969v1#page=9) assumes independent Gaussian entries. Our measurements are rank-one sign products. The support construction must additionally control deletions caused by the same sign names and realize the vectors as moments of nonnegative slacks.

I searched the program, historical and academic indexes for available slots, erasure-robust frames and small-ball estimates, including semantic searches. I checked the above primary statements and queried citations and references for `1312.3580`, `1401.2188` and `1403.5969` and the corresponding DOIs `10.1093/imrn/rnv096`, `10.4171/JEMS/682` and `10.1007/s00041-016-9486-6`. The snapshots include arXiv through 29 December 2026, CS records from 10 November 2026 and Crossref links through July 2026. Several reference lists were empty or partial. I did not reconcile every edition or establish priority for the combination.
