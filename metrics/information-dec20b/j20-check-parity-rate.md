# Private simulation of even triples by visible quadratic laws

CHECK · `j20-check-parity-rate` · start `493850120` · 20 December 2026. Parent [DEPEND](j20-depend-parity-rate.md) `a55a81045`. Prior parity, cyclic and support tests were known. The checkpoint before opening the proof singled out loss on illegal words, near-singular fields and the unchanged mask.

**Confirmed.** Let $`G=E^n`$ with $`E=\{000,011,101,110\}`$ and let $P$ be uniform on $G$. A known request has a private message of fixed length and no common seed. Conditional on each message the decoder law is one member of the closure of the exponential family of all real quadratic scores on the $`3n`$ visible bits. Computation, private coins and parameter description are free. The optimum for whole-word TV at most $`1/8`$ is $`n\log_2(4/3)+O(1)`$ bits even allowing all cross-triple edges with arbitrary label-dependent strengths. The exponential quantity is the number of labels.

## Raw weights, including leakage

For any strictly positive $`w=\exp(H/2)`$ with quadratic $H$, define

```math
 f(w)=\frac{(\sum_{x\in G}w(x))^2}{\sum_x w(x)^2}.
```

All unrestricted sums run over the full binary cube. I prove $`f(w)\le3^n`$ by induction from $`n=0`$. For a mask $`s\in G`$ put $`W_s(x)=w(x)w(x\oplus s)`$, $`A_s=\sum_{x\in G}W_s(x)`$ and $`B_s=\sum_x W_s(x)^2`$. Closure under addition modulo two gives $`\sum_{s\in G} A_s=(\sum_{x\in G} w(x))^2`$. The corresponding sum of $`B_s`$ is at most $`(\sum_x w(x)^2)^2`$ because each ordered pair occurs at most once. Weighted Cauchy–Schwarz gives

```math
 f(w)^2\le \sum_{s\in G} A_s^2/B_s . \qquad (A)
```

There is no division by the legal mass. For example constant weights would violate the desired bound if normalized only on $G$, giving $`4^n`$ instead.

Consider a nonzero mask changing $d$ triples. Exactly two bits change in each. In spin coordinates every cross term between changed and unchanged bits cancels in $`\log W_s`$ because the two copies give opposite signs. Hence $`W_s(x)=U(u,v)V(y)`$, where $u$ records the unchanged bit of each affected triple, $v$ the intact triples and $y$ the changed bits. The factors are exponentials of quadratics. Legality pairs $u$ with the vector of pair parities $`\pi(y)`$ and requires $`v\in E^{n-d}`$. Define

```math
 a(u)=\sum_{v\in E^{n-d}} U(u,v),\qquad b(u)=\sum_{y:\pi(y)=u}V(y).
```

Pinning $u$ leaves an admissible weight in the smaller dimension. Induction gives $`\sum_u a(u)^2\le3^{n-d}\sum_{u,v}U(u,v)^2`$. Every parity fiber has $`2^d`$ words, so $`\sum_u b(u)^2\le 2^d\sum_y V(y)^2`$. Applying Cauchy–Schwarz to $`A_s=\sum_u a(u)b(u)`$ proves $`A_s^2\le3^{n-d}2^d B_s`$. Both factor norms include every assignment. No small conditional probability needs a uniform lower bound.

**Unchanged mask.** Its contribution is exactly $`f(w^2)`$. The other masks have three choices per changed triple. Thus (A) gives the following trajectory for $`f_k=f(w^{2^k})`$, since squaring preserves the score class.

```math
 f_k^2\le f_{k+1} + (3+3\cdot 2)^n-3^n,\qquad 0\le f_k\le4^n .
```

With $`t=3^n`$, any positive excess $`f_k-t`$ forces $`f_{k+1}-t\ge(f_k+t)(f_k-t)\ge 2(f_k-t)`$. This contradicts the upper bound after finitely many squarings. This argument avoids interchanging a supremum and a recursion. It applies separately for every finite positive law. For $`q=w^2/\sum_x w(x)^2`$ the bounded quantity is $`(\sum_{x\in G}\sqrt{q(x)})^2`$, continuous on the closed simplex. Even a component with zero legal mass therefore satisfies the bound.

Penalizing squared deviations of triple Hamming weights from two gives the uniform distribution on the product of the three weight-two letters. More precisely the score is $`-T\sum_i(|x_i|-2)^2`$ for $`T\to+\infty`$. This achieves $`3^n`$ in the closure. It also proves the legal-only face maximum, since sending the scale of any exposing score to infinity gives a uniform law on all its maximizers.

## Label costs and separate upper test

For a mixture $`Q=\sum_{j=1}^M p_j q_j`$, summing square roots, then using $`\sum_j\sqrt{p_j}\le\sqrt M`$, gives

```math
 1-\mathrm{TV}(P,Q)
 \le\sum_x\sqrt{P(x)Q(x)}
 \le\sqrt{M(3/4)^n}.
```

Private encoder randomness can implement any such weights. Each fixed-length message selects at most one conditional law, so a budget of $b$ bits allows at most $`2^b`$ labels.

For an independent upper check choose $M$ distinct translations in $G$ of the weight-two product face, uniformly without replacement. Coordinate flips preserve quadratic degree. At one word, the density ratio against $P$ from one translation is $`D=(4/3)^n`$ with probability $`1/D`$ and zero otherwise. The population mean is one. For $`K=4^n`$ two different sampled indices have density covariance $`-(D-1)/(K-1)`$ since the sum over the entire population is fixed. Thus the expected TV for the uniform menu is at most

```math
 \frac12\sqrt{\frac{D-1}{M}\frac{K-M}{K-1}} .
```

Use the whole population if the desired size exceeds $K$. Fix a menu at most as bad as the average, with no shared randomness in use. At $`1/8`$ the minimum count lies between $`49D/64`$ and $`\lceil16(D-1)\rceil`$ for $`n\ge1`$. Taking the ceiling of the binary logarithm gives the stated bit cost. Lower rates by any fixed positive gap force exponentially small overlap.

[Cuff v3, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) supplies the upper rate by iid sampling already. Uniform translation as channel input gives information density $`\log_2 D`$ on the joint support. The corollary bounds the expected TV for that codebook and channel. Alternative quadratic decoder channels of unbounded interaction range are the additional converse issue. [SYNTH](j20-synth-face-rate.md) `d150e7c15` takes the largest legal-only face per fixed group size and controls the derivative at exponent zero via compactness for finitely many sizes. The value $`3^n`$ supplies that face input. Equation (A) works at the single square-root exponent even for growing groups. The cancellation requires total degree at most two. No claim about positive tilts, exact zero-error price or priority.

## Reproduction

[Python](j20-check-parity-rate.py) uses integer raw weights on two and three triples, including dense cross terms and legal mass below $`2^{-150}`$. It checks 640 masks over two squaring steps and the second moment for all 1,820 size-four menus on two triples. [Lean](j20-check-parity-rate.lean) checks the bounded-trajectory implication and denominator clearing. Run `python3.13 -B metrics/information-dec20b/j20-check-parity-rate.py` and from the math checkout run `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean path. Only `propext`, `Classical.choice` and `Quot.sound` occur. Parent Python and Lean controls also replayed. The mask decomposition, extremizer and operational comparison above are hand proofs.
