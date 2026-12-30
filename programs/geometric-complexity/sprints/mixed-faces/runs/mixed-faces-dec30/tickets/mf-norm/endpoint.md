# The price of approaching the smallest possible mixed norm

**Author candidate for [slack](../../../../../../OBLIGATIONS.md).** Use [the fixed-lift problem (2)](norm.md#1-decision) and the [sprint coordinates](../../../../SPRINT.md). The estimates here are independent of the random matrix inputs in the general upper bound. All costs refer to joint moment recovery on available support rectangles. We use the raw minimum $\Gamma$, before rounding up to one.

## 1. Results

Let $`d=m^2`$. At each test and label even a lift with arbitrarily many slots must pay at least

```math
 \Gamma_*=\frac14+\epsilon_*,
 \qquad \epsilon_*=\frac{(1-m2^{-m})^{-1/2}-1}{4m}
                     =\Theta(2^{-m}).                                  \qquad (1)
```

There is a size cost to approaching this value. Fix any admissible projected body $K$. For all sufficiently large $m$, arbitrary $`p\ge 1`$ and $`\epsilon_*\le\epsilon\le m^{-3}`$, the minimum lift width for $`\Gamma\le1/4+\epsilon`$ on all tests and labels is

```math
                 \Theta\left(\mathrm{xc}(K)+p/\epsilon\right).          \qquad (2)
```

In particular the exact endpoint costs $`\Theta(\mathrm{xc}(K)+p2^m)`$, including odd bank lengths. For $`\epsilon_*\le\epsilon\le 1/(64m)`$ the same lower bound holds and the upper bound has an extra $`O(pm^3)`$ term. Requiring success on at least half the labels on a fixed positive fraction of tests leaves the order in (2) unchanged. Fix the lift and **one** preimage per atom before choosing any test. The lower bounds hold for every such choice. The upper bounds use one section simultaneously and independent auxiliary coordinates with no output. They say nothing about actual payments. In particular this refinement below the sprint's convention $`\gamma\ge1`$ cannot be substituted for the cost of merely meeting $`\gamma=1`$.

## 2. The one-word obstruction

Write $\sigma$ for the sign word on the fixed side and $\omega$ for that on the free side, transposing tensor order if needed. Write $q$ for the prescribed **sign** word. Every available rectangle misses the whole fiber $`\sigma=q`$. With $`Z=\sigma\otimes\omega`$ the common second moment on the remaining pairs is

```math
 S=\mathbb E[1_{\sigma\ne q}ZZ^\top]
   =(I_m-2^{-m}qq^\top)\otimes I_m .
```

This is positive definite. A function $f$ supported on the remaining pairs satisfies $`\|S^{-1/2}\mathbb E[fZ]\|_2\le\|f\|_{L^2}`$ by orthonormality of the masked whitened coordinates. Multiply the moment identity by $`S^{-1/2}`$ and take traces to obtain $`\Gamma\ge \mathrm{tr}(S^{-1/2})/(4d)`$, which is (1).

## 3. A lower bound stable under excess cost

Fix one label and test with $`\Gamma\le1/4+\epsilon`$. Drop zero terms and write each contribution as $`a_i v_i u_i^\top`$ with $`a_i\gt0`$, $`\|v_i\|_2=\|f_i\|_{L^2}=1`$ and $`u_i=\mathbb E[f_i Z]`$. Let $`\Delta_i=1-v_i^\top u_i`$. The trace identity and orthogonal projection onto the sign products give

```math
 \sum_i a_i\Delta_i\le\epsilon d,\qquad
 2\Delta_i=\|f_i-v_i^\top Z\|_{L^2}^2\ge\|u_i-v_i\|_2^2.                 \qquad (3)
```

Before the test, let $U_i$ be the projection of the original nonzero slack support at this label onto the side now being considered. Let $`\alpha_i=\Pr[\sigma\in U_i]`$, put $`Q_i=U_i^c`$ and define

```math
 T_i=\mathbb E[1_{Q_i}\sigma\sigma^\top],\qquad
 \ell_i(q)=1_{Q_i}(q)\,q^\top T_i^\dagger q .
```

The dagger is inverse on the range and zero on the kernel. For uniform $q$ the mean of $\ell_i$ is $`\mathrm{rank}(T_i)\le m`$. Availability implies $`q\in Q_i`$, hence $`qq^\top\preceq\ell_i(q) T_i`$ by Cauchy–Schwarz on its range. Because $f_i$ vanishes on the missing rows, (3) controls the component in the $m$ directions $`E=q\otimes\mathbb R^m`$,

```math
 \|\Pi_E v_i\|_2^2
    \le \frac{\ell_i(q)}m v_i^\top(T_i\otimes I_m)v_i
    \le \frac{2\ell_i(q)}m\Delta_i .                                    \qquad (4)
```

Let $`L=1/(64\epsilon)\ge m`$. Call a term large here if **both** $`\alpha_i\ge 1/16`$ and $`\ell_i(q)\gt L`$. Project in $E$ away from the vectors $v_i$ of all large terms and denote the resulting orthogonal projector by $R$. Every other term satisfies

```math
                         v_i^\top R u_i\le (4L/m)\Delta_i .              \qquad (5)
```

For $`\ell_i(q)\le L`$, use $`v_i^\top R u_i\le (3/2)\|Rv_i\|_2^2+\|u_i-v_i\|_2^2/2`$, (3) and (4). For $`\alpha_i\lt 1/16`$, reshape $v_i$ as a matrix $W$ of unit Frobenius norm. Then $`\mathbb E\|W^\top\sigma\|_2^4\le3`$ by the fourth moment of a sign sum (expand and keep even multiplicities) and Cauchy–Schwarz between columns. So $`v_i^\top u_i\le(\mathbb E[1_{U_i}\|W^\top\sigma\|_2^2])^{1/2}\le(3\alpha_i)^{1/4}\lt3/4`$. Now $`\Delta_i\ge1/4`$ and $`\|u_i\|_2\le1`$ suffice.

Taking the projected trace gives $`\mathrm{rank}(R)/4\le4L\epsilon d/m=m/16`$. At least $`3m/4`$ distinct large slots are necessary.

**Across tests.** Independently sample the fixed side and its word uniformly at each label. A slot has $t$ candidate labels where some side has $`\alpha_i\ge1/16`$. Each such label prevents availability with probability at least $`1/32`$. At each one the probability of exceeding $L$ on the sampled side is at most $`m/L`$. Hence for $`t\ge1`$ the expected number of labels where that slot can be both large and available is at most

```math
                  t(31/32)^{t-1}m/L\le32m/L .
```

Use independence at the other labels and bound the prefactor by the geometric sum. A slot with $t=0$ contributes zero. Success at half the labels on a fraction $\delta$ of tests forces $`32bm/L\ge3\delta pm/8`$. Together with the need to lift $K$ this proves the lower bound. The count uses the original supports before joint minimization. A choice of different preimages **after** a test would invalidate the averaging.

## 4. Unused coordinates attaining the bounds

Append independent nonnegative coordinates, one per new slot, with zero output. Choose their values at the fixed atom preimages as indicators of the sets specified below, zero on all other labels. This keeps $K$ unchanged and uses one inequality per slot. All rectangles are of the form $`U\times\{-1,1\}^m`$ in the chosen orientation. Install both orientations at every label in advance. A slot for that label is available whenever $`q\notin U`$. It can be positive at another preimage of a winner, so this construction concerns availability on the section only.

For each free coordinate index $b$ and each pair of fixed-side indices $`a\lt c`$, supply both signs of the test $`\sigma_a\ne\pm\sigma_c`$ as two separate indicators. This makes the scalar function
$`(q_a\sigma_a-q_c\sigma_c)\omega_b`$
available on one of them. The vectors $`h_{ac}=q_a e_a-q_c e_c`$ satisfy

```math
               \frac1m\sum_{a\lt c} h_{ac}h_{ac}^\top
                        =I_m-qq^\top/m .                               \qquad (6)
```

These $`O(pm^3)`$ slots handle the directions orthogonal to $q$ in the first factor. The norm of each listed function is the length of its vector $h_{ac}$. They will also allow arbitrary nonnegative weights on these differences.

### Near the endpoint

For $`2^{-m}\le\epsilon\le1/(64m)`$ choose $N$ the largest power of two at most $`2^m m\epsilon`$, **or** the smallest power of two at least $m$ if the former is smaller than $m$. Then $`m\le N=2^r`$ and $`m\epsilon/2\le\theta=N/2^m\le2m\epsilon`$. Partition the sign cube into cosets of a subgroup of size $N$ on which the second moment is the identity. Indeed take $m$ distinct binary characters on $r$ bits including the coordinate characters. Their evaluations give an injective map into the sign cube with subgroup image, and distinct characters have zero pairwise inner product by cancellation. Coordinate sign multiplication preserves the second moment.

For each coset $Q$ and each $b$ install the indicator $`1_{\sigma\notin Q}`$. For the coset containing $q$ use the function

```math
   f=1_{\sigma\notin Q}\,\langle q/\sqrt m,\sigma\rangle\,\omega_b .
```

Its norm is $`\sqrt{1-\theta}`$ and its moment is $`(1-\theta)(q/\sqrt m)\otimes e_b`$. Use $`(q/\sqrt m)\otimes e_b`$ divided by $`4(1-\theta)`$ as reading vector. For (6) take the vectors $`h_{ac}\otimes e_b`$ divided by $`4m`$. Their combined matrix is $`I_d/4`$. The normalized cost is

```math
 \frac14+\frac{(1-\theta)^{-1/2}-1}{4m}\le\frac14+\epsilon ,
```

since $`(1-\theta)^{-1/2}-1\le\theta`$ for $`0\le\theta\le1/2`$. The cosets cost $`2pm/\theta=O(p/\epsilon)`$ slots.

### Exact attainment for every large bank length

For $m$ a power of two, take $N=m$ above. The words in a coset are orthogonal, so removing the coset has exactly the same effect on the $q$ direction as removing only $q$. To treat arbitrary large $m$ we use two partitions with positive weights.

Choose the largest power of two $k$ at most $`m/16`$, so $`16\le n=m/k\lt32`$. We need two assignments $`g_1,g_2`$ of the $m$ positions to $k$ buckets, each with weights $`w_{ja}\in[1/4,3/4]`$ such that

```math
 w_{1a}+w_{2a}=1,\qquad
                 \sum_{a:g_j(a)=t}w_{ja}=n/2\quad(j=1,2).             \qquad (7)
```

Here $j$ indexes the two assignments locally. To construct them, draw boundaries at $`tn`$ for $`1\le t\lt k`$ on $m$ consecutive unit intervals numbered starting at one. At a boundary with floor $l$ and fractional part $s$, take the four positions $`l-1,l,l+1,l+2`$. Send them left under $g_1$ with weights $`(2+s)/4`$ and right under $g_2$ with complementary weights. This allocates exactly the length on each side of that boundary within the four intervals. On the remaining whole intervals within each bucket both assignments go there. Total mass per bucket is $n$. Its two boundary contributions to the first and second assignments differ by at most three, including end buckets. At least $`n-6\ge10`$ whole intervals remain there. Split each equally at first, then transfer at most $`3/2`$ total evenly between the assignments to balance them. The weights stay in the indicated interval, proving (7).

For each assignment separately multiply signs by a Walsh column of length $k$ repeated by bucket, using each of the $k$ characters of the group of $`\log_2 k`$ bits once as a bucket name. More explicitly the multipliers at position $a$ are the values of its bucket character at a common group element. All buckets occur, so the subgroup has size $k$. As before install a slot for the complement of each coset and each free coordinate. This costs $`O(pm2^m/k)=O(p2^m)`$ in total.

Write $`u_j=(w_{ja}q_a)_a`$. On every word in the coset of $q$ other than $q$ itself, the inner product with $u_j$ is zero by (7) and the sum over all characters at a nonzero element. Thus $`1_{\sigma\ne q}\langle u_j,\sigma\rangle\omega_b`$ is supported on the available coset complement. We now show why these two directions suffice with (6).

Set $`\lambda=1-m2^{-m}`$, $`\delta=\lambda^{-3/2}-1`$ and $`\beta=2(1+\delta)/m`$. Then

```math
 I_m+\delta qq^\top/m
    =\beta\sum_{j=1}^2 u_j u_j^\top
         +\sum_{a\lt c}
           \left(\beta\sum_{j=1}^2 w_{ja}w_{jc}-\delta/m\right)
                            h_{ac}h_{ac}^\top .                        \qquad (8)
```

Indeed conjugate by the sign diagonal of $q$. The off-diagonal entries agree and the row sums on both sides are $`1+\delta`$ by (7). All coefficients are nonnegative for large $m$ since the weights are at least $`1/4`$ and $`\delta\to0`$.

Tensor (8) with the free identity to obtain $`S^{-3/2}=\sum_h c_h hh^\top`$ with one available slot per summand. For each term choose

```math
 f_h=1_{\sigma\ne q}\langle h,Z\rangle,\qquad
 v_h=c_h S^{1/2}h/4 .
```

The difference functions already vanish at $q$. The moment is $Sh$, so the total matrix is $`S^{1/2}S^{-3/2}S/4=I_d/4`$. The total cost is $`\sum_h c_h h^\top S h/4=\mathrm{tr}(S^{-1/2})/4`$. This attains (1). When $`\epsilon_*\le\epsilon\lt 2^{-m}`$ use this exact construction. Starting with a minimum lift of $K$ proves (2), since $`pm^3\le p/\epsilon`$ in its stated range.

## 5. The sign-block control after both minimizations

Use the lift in [Available slots, §3 before appending cells](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md#a-genuine-lift-with-the-required-ties) at `906ca09701e3abdc9e94008b06079043e27dddc1`. For each $`k\mid m`$ its raw minimum at **every** test and label, also after optimizing the common preimages, is exactly

```math
               \Gamma_{\rm block}=\frac{2^k}{4k}.                       \qquad (9)
```

Here the one-selector part carries nonnegative $`2^k\times 2^k`$ tables per label and block pair of mass equal to the label weight, with common block marginals by equations. Singles, mixed products and selector-bank readings are the corresponding moments as in the cited lift. The scaled cube guard contains all remaining binary words and costs strictly positive loss at every test. Thus at zero loss the guard has zero weight. At a positive label the fixed bank is deterministic, so the displayed mixed products are the fixed bits times the free means. Independent free bits at each label realize all such fractional winners. Conversely the binary winners all occur. This verifies the entire face. On a one-selector atom the label and all singles are deterministic, forcing all table entries under **any** preimage as in [Paid cells, §2](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b`. All other slacks are zero or constant there and give no available nonempty slot. Width is $`O((p+2m)^2)+pd4^k/k^2`$.

On each pattern rectangle the restricted sign second moment on one bank is $`2^{-k}`$ times the direct sum of the fixed sign outer product and the free identity. Hence the restricted two-bank second moment has largest eigenvalue $`k^2 4^{-k}`$. Cauchy–Schwarz and trace give (9) as a lower bound even with all slots admitted and arbitrary replacements. This is the [Mixed readings, §5](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md#5-sharp-control-for-the-support-estimate) bound at `29c0c5cb148a9b95a744984604b98397a033c986`.

For equality start with all pattern indicators and vectors $`a\otimes c/4`$ on their block pair for sign patterns $a,c$, extended by zero. Their pointwise sum is $Z/4$. At a test fixing the first side, precisely the patterns with first component equal to the prescribed block are unavailable at that label. **Move each omitted pattern to the slot with the first component negated.** This slot is available, since it is supported on that label only. Its vector and its moment are both negatives of the omitted ones. Doubling its vector supplies both terms with the same total norm. Reverse the banks for the other side. Summing the original costs $`2^{-k}k/4`$ over the $`(m/k)^2 4^k`$ slots proves (9). The move preserves moments and can lose the pointwise identity.

For $`p=m=2^k`$ with $k$ a power of two this gives $`m/(4\log_2 m)`$ at polynomial width. It rules out a universal constant or polylogarithmic bound at arbitrary polynomial width. It does not do so at cubic width. Append the unused coordinates of §4 and one section can force all their values to zero, keeping (9). Another section achieves (1). The minimum for the augmented description is exactly (1). The old constraints and all outputs stay identical. For a cheaper comparison the four unused cells per label and bit pair in the cited Available slots §2 already give cost at most $`1/2`$, by reading the cell with the fixed bit mismatched and the free bit one.

## 6. Scope and comparison

The cited block and unused-cell constructions, the forced preimages and the unrestricted pattern trace estimate are prior project inputs. The added steps are the complement transfer after erasure, the missing-word leverage bound near equality and the two weighted partitions for exact recovery. The [leverage identity](https://arxiv.org/pdf/1109.3843v2#page=2) is the usual sum of diagonal entries of a projection, here applied to missing words. The Walsh partition uses elementary cancellation of binary characters. In addition to [the search record](norm.md#6-proof-inputs-and-attribution), local searches included Hadamard orthogonal arrays, pairwise independence and the complete graph Laplacian. Priority and independent review are open.

For $`m^{-3}\lt\epsilon\lt 1/(64m)`$, the quadratic number of differences per free coordinate in (6) is the extra cost to remove. The first missing implication for the main sprint is stronger. There is no reason given here why an inexpensive outer lift should come within tiny excess of $`1/4`$, or even attain a constant norm. No statement concerns a changing optimizer or a signed graph.

**Exact replay.** Run the following from the repository root.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-norm
python3 -B "$d/endpoint.py"
```

[The replay](endpoint.py) checks the four tied atoms, the spurious mixed entry, 165 mixtures in eighths, 252 block erasures, 310 cosets, 2,096 weighted Walsh sums and 443,588 matrix entries. It tests the affine identity (8) at two rational parameter values, together with a rational bound on the radical. These are finite controls. The all-size construction, lower bound and lift geometry are hand arguments.
