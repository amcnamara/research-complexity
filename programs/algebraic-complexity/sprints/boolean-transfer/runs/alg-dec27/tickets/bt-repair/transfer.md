# How much of the shift must a correction spend?

Let $F$ be any finite real array of ordinary rank $p\ge1$ and maximum absolute entry at most $\delta$. Define

```math
 T_w(F)=\inf\{t\ge0:\ \mathrm{rank}_+(F+tJ)\le w\}.
```

The infimum of the empty set is infinite. Negative entries make a nonnegative factorization impossible. For the Hamming application, $F$ is the signed residual after a **specified** product $B$. At spend $t$ the combined product has width at most $r+w$ and equals $`M-(\epsilon-t)J`$. The desired offset must satisfy $t\lt\epsilon$. At rank zero there is nothing to correct.

For every fixed $a\ge1$ and $C\ge2$, and any width budget $`2p\le w\le Cp^a`$, the worst possible ratio $`T_w(F)/\delta`$ has order $\sqrt p$, with the lower constant allowed to depend on $a$. One can round the exponent and coefficient up to integers. The upper bounds below work for arbitrary arrays. The [matching lower bound](cutoff.md) holds for errors of both signs on the **full** dictator with $r=O(N+p)$, already at $N=O_a(\log p)$. In that example $`T_w(F)/\delta=q/D\gt\sqrt p/(12a)`$ for integer $a$. The width budget charges only the appended factors.

## Upper bounds

For either sign, the following pairs of budget and spend work. Any larger spend also works at that budget. Put $`d_k=\binom{p+k-1}{k}`$ for $k\ge1$.

| Terms | Sufficient spend |
|---|---|
| $4p$ | $`\delta\sqrt{2p}`$ |
| $2p$ | $`6\delta\sqrt p`$ |
| $`4d_k`$ | $`\delta(2d_k)^{1/(2k)}`$ |

**Selection.** Use coordinates on the column space. Given $m\ge p$, select at most $m$ columns so each original column can be expressed in them with coefficient sum in absolute value at most

```math
 L_m=\sqrt{\frac{mp}{m-p+1}}. \qquad (5)
```

This is the real case of [Mikhalev and Oseledets, v4, Theorem 4.2](https://arxiv.org/pdf/1502.07838v4#page=5) and Cauchy–Schwarz. Here are the details. If the number of columns is at most $m$, use all of them. Otherwise take $m$ coordinate vectors maximizing the determinant of the sum $G$ of their outer products. This determinant is positive by spanning. After appending any other vector $v$, sum the Gram determinants for all $m+1$ possible single deletions. Cauchy–Binet counts each squared minor $m+1-p$ times, so the sum equals $`(m+1-p)\det(G+vv^\top)`$. Maximality bounds this by $(m+1)\det G$. The determinant lemma gives $`v^\top G^{-1}v\le p/(m+1-p)`$. Writing the selected columns as $U$, the coefficient vector $`U^\top G^{-1}v`$ represents $v$ and has this squared norm. Cauchy–Schwarz gives (5). Selected vectors represent themselves and $L_m\ge1$.

**Two signs.** At $m=2p$ this gives $`L_m\le\sqrt{2p}`$. For a selected column $u$ use both $`\delta\mathbf1\pm u`$ with the positive and negative parts of its coefficient. Raise each target column's total weight to $t/\delta$ by splitting spare weight equally between the two signs of the first selected column. This is [the earlier signed correction, equation (6)](https://github.com/amcnamara/research-complexity/blob/595d59281ed0831e7714c694a4cb50bc6e8874e6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/sensitivity.md#repairing-a-signed-error-with-positive-summands). All added constants are included. Negating the represented coefficients works for the other sign.

**Three generators per pair.** Take $`m=\lfloor4p/3\rfloor`$, so $`m/(m-p+1)\le4`$. Use pairs of selected columns and at most one singleton. For a pair $u,v$ with coefficients $c,d$, choose any budget $`b\ge3(|c|+|d|)`$. Put $h=(b-c-d)/4$. The three generators and their weights are

```math
 \begin{array}{c|ccc}
   &\delta\mathbf1+u &\delta\mathbf1+v &\delta\mathbf1-(u+v)/2\\[0pt]
 \hline
    &c+h &d+h &2h
 \end{array}
```

They are nonnegative since $`b\ge\max(c+d,d-3c,c-3d)`$. Their combination equals $`\delta b\mathbf1+cu+dv`$. Use both signs for a singleton. In each target column the minimum required budgets sum to at most $`3L_m\le6\sqrt p`$, so any chosen total $`t/\delta\ge6\sqrt p`$ can be distributed by assigning all surplus to the first group. At most $`m+\lceil m/2\rceil\le2p`$ generators are used, also when fewer than $m$ columns exist. This gives the second row of the table.

**Trading degree for a smaller constant.** Take the symmetric tensor power $`v^{\otimes k}`$ of every column in its $p$ coordinates. Their span has dimension $s\le d_k$ by counting monomials. Use the selection proof with dimension $s$ and $m=2s$. For every linear functional $\ell$ on the original coordinates, applying $`\ell^{\otimes k}`$ to each representation gives

```math
 |\ell(v)|^k\le\sqrt{2s}\,\max_{u\ {\rm selected}}|\ell(u)|^k.
```

By separation, every original column therefore lies in $`(2s)^{1/(2k)}`$ times the convex hull of the selected columns and their negatives. Indeed a separating linear functional would violate this inequality. Use the two-sign construction in the **original** space. This proves the third row. Compare [Barvinok, v2, Theorem 1.1](https://arxiv.org/pdf/1204.0471v2#page=1), which gives the same type of linear-functional comparison by tensor powers with at most $`1+(d_k+d_k^2)/2`$ selected points and factor $`d_k^{1/(2k)}`$.

## The strict shift test

For fixed $k$, $`(2d_k)^{1/(2k)}\le 2^{1/(2k)}\sqrt{e(p+k-1)/k}`$. Thus for every constant $A\gt0$ one can fix $k$ large enough that, for all sufficiently large $p$,

```math
 \delta\le A\epsilon/\sqrt p
 \quad\Longrightarrow\quad
 \mathrm{rank}_+(F+tJ)\le4d_k
 \quad\text{for some }0\le t\lt\epsilon .
```

The degree of the polynomial budget may depend on $A$. In particular, no positive lower constant times $\sqrt p$ works against **all** polynomial degrees simultaneously. At linear width, the first row already suffices when $`\delta\sqrt{2p}\lt\epsilon`$.

Conversely let an allowed error bound $\delta_p$ and a shift $`0\lt\epsilon_p\le1`$ satisfy $`\delta_p\sqrt p/\epsilon_p`$ unbounded. For **each fixed** polynomial budget, dominate it by $`Cp^a`$. On arbitrarily large lengths $`\delta_p\ge12a\epsilon_p/\sqrt p`$. Use the [cutoff example](cutoff.md) with actual error $`\epsilon_p D/q\lt12a\epsilon_p/\sqrt p`$. Every $t\lt\epsilon_p$ fails. This proves that boundedness of the ratio is precisely the condition for a polynomial guarantee on **all** such errors as $p$ grows, allowing arbitrary input lengths. A particular approximation can still be easy outside that regime.

## Placing either sign of an arbitrary error

Let $F$ now be supplied on $u$ rows by $v$ columns. Put $`b=\lceil\log_2\max(u,v)\rceil`$ and $`s=\delta\sqrt{2p}`$. Again use the full predicate $f(x)=x_1$. The supervisor's constant-margin control works immediately if $s\le1-\epsilon$. Use $N=1+b$, pad $F$ by zeros, and factor $`(1-\epsilon)J\mp F`$ by the first row of the table. Add both orientations on the other bits. This costs at most $2(N-1)+4p$ summands.

Otherwise reserve $`h=\lceil s\rceil`$ additional bits and take $N=1+h+b$. Put the array, padded by zeros, on the rectangle where all reserved row bits are one and all reserved column bits zero. Write $l(x),r(y)$ for the two indicators, $R_{xy}=l(x)r(y)$, and $F'$ for the full zero extension. Both ordinary rank and maximum absolute entry are preserved. For one reserved oriented mismatch $f_i(x)g_i(y)$, with $f_i$ the row bit and $g_i$ one minus the column bit, use

```math
 f_i g_i=(f_i-l)g_i+l(g_i-r)+lr .
```

Both differences are nonnegative. Keep the first two terms, the reverse mismatch, the two orientations at each free bit and the constant $`(1-\epsilon)J`$. Combine the $h$ copies of $R$ into $`hR\mp F'`$ using at most $4p$ terms by the first row of the table on the rectangle and zero extension of both factors. Thus for either sign the supplied product has total width at most

```math
 1+3h+2b+4p=2N-1+h+4p.
```

This works even at $\epsilon=1$. Restricting a full correction to the original rectangle recovers $`tJ\pm F`$. Conversely a factorization there extends to the full correction with at most two extra terms since $`1-lr=(1-l)+l(1-r)`$. The Hamming premise permits both signs of **every** bounded array at the stated bit cost. For the specific cutoff example formula (4) needs just one reserved bit.

## A single sequence against every polynomial budget

For a uniform choice of hard instances, let $L=L(p)$ be any integer sequence tending to infinity with $`L\le\log_2\log_2 p`$ eventually. Choose any admissible $\epsilon_p$, and take

```math
 \delta_p=L\epsilon_p/\sqrt p,\qquad
 p_i=\lfloor p/2^i\rfloor\quad(1\le i\le L).
```

Use a block diagonal error. In block $i$ take the [graph and anchor array](cutoff.md#graphs-and-anchors) in dimension $p_i$, with $D_i=6i$, prime $`\sqrt{p_i}/2\lt q_i\le\sqrt{p_i}`$ and budget $`w_i=2p_i^i`$. Scale it by $\delta_p/D_i$. Fill the unused rank $`p-\sum_i p_i`$ by a diagonal block with entries $\delta_p$. This gives exact rank $p$ and entry norm $\delta_p$.

To check the count uniformly, $`p_i\ge p/(2\log_2 p)`$ for large $p$, so all $q_i\gt D_i$. The logarithm of the left side of (1) is $`O(w_i^3)`$ with an absolute constant since $`K_i\le2w_i`$ and $`\log m_i\le(3i+1/2)\log p_i=O(\log w_i)`$. Meanwhile $`m_i/w_i^3\ge\sqrt{p_i}/2^{6i+4}`$ tends to infinity uniformly. All the required missed labelings therefore exist at once.

Place this array by the construction above. Since $`\log m_i=O(L\log p)`$ and $`h\le\lceil\sqrt2 L\rceil`$, the bit length is $N=O(L\log p)$ and $r=O(N+p)$. For any fixed budget $`Cp^a`$, choose a fixed integer $i\gt a$. Eventually $i\le L$ and $`w_i\ge Cp^a`$. Restriction to block $i$ forces

```math
 \frac{t}{\delta_p}\ge\frac{q_i}{D_i}
 \gt\frac{\sqrt{p_i}}{12i}
 \ge c_i\sqrt p
```

for a constant $c_i\gt0$, under either sign. Hence $`t/\epsilon_p\ge c_i L`$, eventually greater than one. This is a **single** sequence, with vanishing relative error $`\delta_p/\epsilon_p`$, on which no polynomial correction keeps a positive shift. The exact cutoff of the first example was for a prescribed polynomial. No common constant independent of the polynomial is asserted here.

The slowly growing overhead in the bit count is necessary in kind. If $N=O(\log p)$, the full array has only polynomially many rows, so whenever $\delta\lt\epsilon$ the nonnegative array $F+\delta J$ already has polynomial width by the identity factorization. For the single sequence $L$ can grow arbitrarily slowly. Enlarging the bit length to $N=p$ gives the same negative result with $r=O(N)$ and polynomial budgets in $N,p,r$.
