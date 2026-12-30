# A uniform consequence of the binary code bounds

**PRIOR · deduction.** At `ff6899888e36814958d2dd2fe5b50cc579904cb4` the [Hamming report](../../reports/2026-12-30-075327-hamming.md) asks how little a positive signed perturbation can cost. For all sufficiently large $`t=p=q=m`$ the classical first linear programming bound implies

```math
 s\gt \frac{102}{25}m^2,\qquad
 \mathop{\mathrm{rank}}\nolimits_+ K_\rho\gt\frac{102}{25}m^2
 \quad(0\lt\rho\le 1/m).
```

Here $s$ is the support constrained width of (3). The second inequality holds simultaneously down to arbitrarily small positive parameters, so it also bounds their minimum $k$. This beats the ordinary rank $`3m^2+1`$. The scale is still quadratic. Neither the required gain over $`D\log D`$ nor a priority claim for the report follows. The application below is a deduction from older results, with no independent review verdict on the conversions.

## What a nonzero block costs

Use all binary $`t\times p`$ tuples and the report's sign alphabets. The block at $`A,B`$ has entries

```math
 d_H(A,B)+\rho\langle (A-B)X,Y\rangle.
```

Fix a nonnegative factorization of width $a$. Let $`I_A`$ consist of slots used by some row $`(A,X)`$. The diagonal block is zero, so every column $`(B,Y)`$ avoids every slot in $`I_B`$. Thus the block factors through $`I_A\setminus I_B`$. For distinct tuples its ordinary rank gives

```math
 |I_A\setminus I_B|\ \ge\ 1+q\,\mathrm{rank}_{\mathbb R}(A-B). \qquad (6)
```

Indeed the constant and individual signs are orthogonal on each side under uniform averaging. In these full column rank bases the coefficient matrix is the direct sum of the positive distance and $q$ copies of $`\rho(A-B)`$ up to transposition. This only needs $`\rho\ne0`$. Endpoint zeros inside the block do no harm. At zero the copies disappear.

For (3) use $`I_A=\mathrm{supp}(f_A)`$ and $`a=s`$. The real product $`V_B^\top U_A`$ still factors through the directed difference, giving (4) with **no extra one**. The two products in (3) need not have zero mixed terms, so the constant rank charge in (6) is specific to the actual signed blocks. The argument below also applies to any family satisfying (4) alone.

## Two classical inputs

Write $`u=\min(t,p)`$ and $`v=\max(t,p)`$. For each integer $`1\le h\le u`$ there are $`2^{vh}`$ binary tuples whose pairwise differences have real rank at least $`u-h+1`$. This uses the classical Delsarte–Gabidulin family. See [Sheekey, v1, Theorem 2 and §3.2](https://arxiv.org/pdf/1904.05813v1#page=11). Here is the whole argument for the parameters used.

Restrict the linear maps $`z\mapsto\sum_{j=0}^{h-1} c_j z^{2^j}`$ over $`\mathbb F_{2^v}`$ to a fixed $u$-dimensional binary subspace. In binary bases these give the desired shapes up to transpose. Two different coefficient lists differ by a nonzero polynomial of degree at most $`2^{h-1}`$. Its kernel on the subspace has binary dimension at most $`h-1`$ by root counting. Hence the restrictions are distinct and have the claimed rank distance. A minor nonsingular modulo two has odd determinant on the ordinary integer difference.

For $`h=1`$ put $`N=2^v`$. Each position with membership count $w$ serves exactly $`w(N-w)\le N^2/4`$ directed pairs. Summing (6) over distinct pairs gives the Plotkin bound in this setting,

```math
 k\ge 4(1-2^{-v})(1+qu),\qquad s\ge 4(1-2^{-v})qu .
```

As a control, for $`t=p=1`$ this gives the exact $`k=2(q+1)`$. Each of the two off-diagonal blocks is $`J\pm\rho X Y^\top`$ in sign-table notation. [Hrubeš, Lemma 3.9](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15) applied to the rank $q$ signed direction with positive base $J$ gives width at most $`q+1`$ for all sufficiently small positive $`\rho`$. Extend by zeros and add. One parameter works for both blocks.

For larger $h$, add the two directed inequalities (4) or (6). Membership words give a binary code of length $a$, size $`2^{vh}`$ and minimum distance at least $`2q(u-h+1)`$. No linearity of the words is needed. [McEliece, Rodemich, Rumsey and Welch, IEEE IT 23 (1977), p. 157, (1.1), (1.5)](https://authors.library.caltech.edu/records/3mas1-6h321/files/MCEieeetit77a.pdf?download=1) bound the limiting upper rate of binary codes of relative distance at least $`0\lt\delta\lt1/2`$ by

```math
 H_2\!\left(\tfrac12-\sqrt{\delta(1-\delta)}\right).
```

Here $`H_2`$ is binary entropy in bits. The bound applies along subsequences by imposing the weaker integer distance $`\lfloor\delta a\rfloor`$ at every length. The proof uses a family of subsets of the binary cube, with no decoding requirement.

## Exact margin

Take $`t=p=q=m`$ and $`h=\lceil27m/1000\rceil`$. If $`a\le(102/25)m^2`$ infinitely often, these word lengths diverge by injectivity. Their rate is at least $`(27/1000)/(102/25)=9/1360`$ and their relative distance at least $`\delta=973/2040`$. But $`x=1/2-\sqrt{\delta(1-\delta)}\lt1/1880`$ by squaring. Thus

```math
 H_2(x)\le H_2(1/1880)\le\frac{\log_2(1880e)}{1880}
 \lt\frac{62}{5\cdot1880}\lt\frac9{1360}.
```

The middle estimates use $`-(1-z)\ln(1-z)\le z`$, $`e\lt11/4`$ and $`5170^5\lt2^{62}`$. This contradicts (1.5). The calculation needs no fixed lower bound on the parameter, common factorization across parameter values, or symmetry assumption.

**Limit of the transfer.** The report's random masks of length $`128(tp+qu)`$ already meet (4). Even (6) alone has the same obstruction by replacing $q$ there by $`q+1`$ in that construction. The remaining issue is the simultaneous numerical realization of the maps. Improving the binary rate bound alone cannot give the desired order.

**Verification.** [Support.lean](Support.lean) proves the restriction of a signed product to the contributing positions, the directed block rank bound from a nonnegative factorization with zero diagonal blocks, the summed Plotkin estimate and the three rational or integer comparisons in the entropy margin. Lean 4.19.0, `--trust=0 -j2 -DwarningAsError=true` with the checkout's mathlib dependency paths, reports only `propext`, `Classical.choice` and `Quot.sound`. The block rank evaluation, finite-field argument, analytic inequalities and use of the asymptotic coding theorem are on paper.
