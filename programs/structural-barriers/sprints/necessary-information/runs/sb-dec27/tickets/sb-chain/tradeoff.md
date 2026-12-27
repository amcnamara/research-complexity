# Pointwise error changes the table exponent from one to three

**Candidate for the table family.** This is a separate public-coin result for the [opening family](https://github.com/amcnamara/research-complexity/blob/72811d8a0aa7e3069f92bc1d8f62c4e8a547d390/programs/structural-barriers/BASELINE.md#a-family-attaining-the-scale). The exponent describes the whole curve up to absolute factors. It does not assert a ratio between consecutive integer optima.

Take integers $h\ge 2$, $b\ge 1$, $t=bh$ and $p\ge 0$. The supplier sees $x\in[h]^t$, the observer sees $u\in[t]$ and a table $V$ of $h$ arbitrary $b$-bit words, and the reader sees $(u',i,j)$ with $u'=u$, $i=x_u$ and $j\in[b]$. For independent public randomness $R$, require

```math
\Pr_R[D_R(B_R(A_R(x),u,V),u',i,j)=V_i[j]]\ge 2/3
```

on **each** legal input fixed before $R$. The first and second messages have fixed lengths $p,q$ with padding. The reader has no first message. Local work and public descriptions are free. Write $`q_*(p)`$ for the smallest such $q$ and $H_2$ for binary entropy in bits. Then

```math
\max\left\{(1-H_2(1/3))b,\ \frac{bh}{128\ln 2}\,2^{-3p/t}\right\}
\ \le\ q_*(p)\ \le\ 9b\max\{1,h2^{-3p/t}\}.
\qquad (1)
```

Thus $`\log_2(q_*(p)/b)=\max\{0,\log_2 h-3p/t\}+O(1)`$ uniformly. In particular the slope is sharp when $p/t$ grows below the crossover at $`(\log_2 h)/3`$. At and beyond that point the cost is of order $b$. Achieving $q=O(b)$ requires $`p\ge(t/3)\log_2 h-O(t)`$. No logarithmic prefactor is lost. Exact finite optima and optimal constants remain open. Minimizing the larger message still costs order $t$ since either $p\ge t$ or the second lower bound is a constant times $t$.

## Construction with pointwise success

Set $`m=\lceil t/3\rceil`$. Publicly select a uniform cyclic shift of $m$ consecutive coordinates, and an independent fair bit. Partition $[h]$ into $K$ consecutive blocks as evenly as possible, where $K$ is the largest integer at most $h$ with $K^m\le 2^p$. The supplier packs the $m$ block numbers in cyclic order as one base-$K$ integer, using the unique message when $K=1$. Pad to $p$ bits.

On a selected row, the observer sends the corresponding block of table entries in order, padded to $`q=b\lceil h/K\rceil`$ bits. The reader uses its own $i$ to find the offset and reads bit $j$. Off the selected rows the observer sends zeros of the same length and the reader outputs the fair bit. Each fixed input succeeds with probability $`1/2+m/(2t)\ge 2/3`$. The shift can be sampled exactly from public coins. Neither message length varies with it.

For $K=h$, $q=b$ already, in particular at $`p=\lceil m\log_2 h\rceil`$. Otherwise $`K\ge 2^{p/m}/2`$ and

```math
\frac{3p}{t}-\frac{p}{m}
=\frac{3m-t}{t}\frac{p}{m}
\le \frac{2\log_2 h}{t}\le 2.
```

Consequently $`q\le b(1+8h2^{-3p/t})`$. For comparison, taking $m=t$ serves every row exactly. The same block estimate then gives $`q\le b(1+2h2^{-p/t})`$, matching the deterministic fiber lower bound up to a constant. Concentrating the first budget on one third of the coordinates changes that exponent from one to three.

## Converse with the actual conditional index

Sample $X,U,V,J$ independently and uniformly, then set $I=X_U$, $U'=U$. Average success of $2/3$ under this law is enough. We may regard $R$ as finite by grouping seeds inducing the same maps. Let $M=A_R(X)$ and $C=(R,M,U)$. Let $P$ be the joint law of $(C,I)$ and $Q$ keep the same $C$ but use an independent uniform index. Measure relative entropy and mutual information in nats here. Independence of the coordinates, conditional entropy subadditivity and the first length give

```math
D(P\Vert Q)
=\frac1t\sum_{u=1}^t \mathsf I(X_u;M\mid R)
\le\frac{\mathsf I(X;M\mid R)}{t}
\le d,\qquad d=\frac{p\ln 2}{t}.
\qquad (2)
```

At fixed $c=(r,m_0,u)$ the table is still uniform and independent of $I$. Write $W=B_r(m_0,u,V)$. For **every** $i,j$ let $a_{ij}$ be twice the success probability over this table minus one for the decoder on $(W,u,i,j)$. This defines scores even for indices of zero posterior mass, by extending unused decoder inputs arbitrarily. Put

```math
g(c,i)=\frac1b\sum_{j=1}^b |a_{ij}|.
```

Thus $0\le g\le1$ and $`\mathbb E_P g\ge 1/3`$. At this fixed $c$ each predicted bit and its error flag reconstruct the true bit. The true bit’s mutual information with $W$ is at least $`(\ln 2)(1-H_2((1-a_{ij})/2))\ge a_{ij}^2/2`$ by the binary entropy bound (or differentiate twice). Since the table bits are independent, the sum of their individual mutual informations with the report is at most the entropy of $W$. Squaring each average by Cauchy–Schwarz gives

```math
\sum_{i,j}a_{ij}^2\le 2q\ln 2,\qquad
\mathbb E_Q g^2\le\frac{2q\ln 2}{bh}.
\qquad (3)
```

Only the second moment uses the uniform index. To transfer the actual mean without shrinking the exponent, take $`s=3(d+\ln 4)`$. Jensen applied on the support of $P$ gives

```math
\ln\mathbb E_Q e^{sg}
\ge\mathbb E_P\ln(e^{sg}Q/P)
=s\mathbb E_P g-D(P\Vert Q)\ge\ln 4.
```

By convexity at **half** the argument,

```math
e^{sg}=(e^{sg/2})^2
\le(1-g+ge^{s/2})^2\le 2+2e^s g^2.
```

Together these force $`\mathbb E_Q g^2\ge e^{-s}=2^{-3p/t}/64`$. Substitution into (3) gives the exponential term in (1). For the floor, holding $c,i$ fixed gives a sum over the $b$ bits of at most $q\ln 2$. Average this inequality over $P$ and use concavity of $H_2$ on the actual errors averaged over $P,J$. This gives $`q\ge b(1-H_2(1/3))`$.

## Where the error quantifier matters

The preceding lower bound already covers deterministic protocols with uniform average error at most $1/3$. Conversely, any such protocol can be randomized at the same lengths to work pointwise. Draw independent uniform public permutations of the $t$ coordinates, the $h$ symbols separately in each original coordinate and the $b$ bit positions. Mask all $bh$ moved table bits by independent fair bits. Use the symbol permutation at $u$ to move the table entries and at $u'$ to move the queried index. The reader removes the corresponding mask bit. For each fixed legal input the new word is uniform independently of the moved address and bit position. The mask makes the moved table independent of all three. This is exactly the test law above. Fixing a seed by averaging gives the other direction. This equivalence uses the symmetry of the task and the public coins.

The [earlier control](https://github.com/amcnamara/research-complexity/blob/72811d8a0aa7e3069f92bc1d8f62c4e8a547d390/programs/structural-barriers/TRANSFER.md#two-controls-before-investing-in-an-extension) gives $`q\ge(1-H_2(2/5))bh`$ for $p\le t/100$. Keep that better constant there. The variation estimate can lose all advantage as $p/t$ grows. Equations (2) and (3) instead allow a highly concentrated conditional index. Earlier disclosure of $i$ to the observer would permit one entry at $p=0$, so this is a fixed-order communication law.

## Verification boundary

[Bias.lean](Bias.lean) proves `ChainBias.change_measure` on finite distributions from $`D(P\Vert Q)\le d`$, $`\mathbb E_P g\ge 1/3`$, $0\le g\le1$ and $d\ge0$. It uses the exponential tangent in place of Jensen and includes zero $P$ masses on the support of $Q$. Both it and `ChainBias.exp_score` report only `propext`, `Classical.choice` and `Quot.sound`. The reduction to these hypotheses, entropy bounds, construction and interpretation are hand deductions. This result has no independent verdict and makes no priority or class claim.

Run from the repository root with Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies. For the local build use

```sh
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd lean
"$HOME/.elan/bin/lean" ../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/Bias.lean
```
