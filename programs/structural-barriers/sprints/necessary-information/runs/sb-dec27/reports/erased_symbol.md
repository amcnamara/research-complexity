# Testing equality after one symbol is hidden

**Hour four supervisor deduction for [chain](../../../../../OBLIGATIONS.md) · candidate.** In both the [original restriction](https://github.com/amcnamara/research-complexity/blob/5aa6420f85445a871491e46cd9008424375e7d19/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md) and the [ordered-pair restriction](https://github.com/amcnamara/research-complexity/blob/5aa6420f85445a871491e46cd9008424375e7d19/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md), any first separate code at pointwise error at most $1/3$ needs at least six different messages. Thus its minimum fixed bit length is **three or four**. This holds for every compatible balanced coloring and does not use the chain lower bound. The earlier [four-bit construction](gate_cost.md#four-bits-for-the-linear-restriction-example) uses two dependent pairs of checks. Here four independent checks suffice with a different acceptance rule.

The sender knows the supplier input. The first decoder gets the message, observer input and reader position. All control counts, computation and descriptions are free, and public coins follow the fixed legal input. No extra communication is allowed.

## Reduction

A sender holds $`A\in F^k`$. A receiver knows $`u\in[k]`$ and a word on all positions except $u$. It asks whether that word equals $`A_{-u}`$. Here $`k\ge128`$ and $`L=|F|\ge128`$. All pairs are allowed.

To embed this problem in either restriction, take the assigned $`k=N^2`$ and $`F=\mathbb F_2^{10N}`$. Fix a supplier set $S$ of size $N/4096$, a position $`i\in S`$, a position $`j\notin S`$, the observer set $`G=\{i,j\}`$ and the all-ones table. Fix any compatible base map $`R^0`$. Every diagonal constraint can be met since the colors are balanced and the diagonal blocks are disjoint. In the original construction let $`B=\{G\}`$ and $d=G$. In the pair construction let $`B=\{(i,j),(j,i)\}`$ and $d=(i,j)$. Write

```math
n_v(z)=\sum_{\ell\notin B} z_{v,\ell},\qquad H_{u,G}=\ker n_u.
```

Change just output row $d$ by adding $`\sum_v A_v n_v(z)`$ to $`R^0(z)_d`$. All diagonal blocks stay fixed since $`d\in B`$. The receiver fills its missing symbol arbitrarily and proposes the restriction of the resulting map to $`H_{u,G}`$. This proposal is independent of the fill. It agrees with the sender's restriction exactly on equality of the visible symbols. Indeed, any discrepancy at $`v\ne u`$ is witnessed by the unit vector at $`(v,\ell)`$ for any $`\ell\notin B`$. The selected intersection is a singleton, so a true proposal enables the one answer and a false one forces zero. The receiver can construct every input it needs. No access to the hidden symbol is required.

## At least six messages

Consider two experiments. First sample $A,u$ uniformly and independently and show the receiver $`A_{-u}`$. In the second experiment resample one uniformly chosen coordinate of $A$ independently before showing the visible word. The sender still has the original word. In the second experiment the answer is one with probability

```math
e=\frac1k+\frac{1-1/k}{L}\le\frac1{64}.
```

If $p,r$ denote the probabilities of output one in these experiments, pointwise correctness requires

```math
p-\frac43 r\ge\frac23-\frac43\left(\frac13+\frac{2e}3\right)\ge\frac5{24}.
\qquad (1)
```

Fix any tape and use the uniform inner product on real functions of $A$. Let $`E_u`$ average coordinate $u$, an orthogonal projection, and $`T=k^{-1}\sum_u E_u`$. For a message $m$ let $`f_m`$ be its indicator on sender words and let $`g_{m,u}`$ denote the receiver's probability of answering one as a function of the shown word. Extend it to the full cube by ignoring coordinate $u$. Resampling acts by $T$, which is self-adjoint. Hence the fixed-tape contribution to the left side of (1) is

```math
\mathbb E_{u,A}\sum_m g_{m,u}(A)\,Z_{m,u}(A),
\qquad Z_{m,u}=E_u(I-4T/3)f_m.
```

Indeed the second experiment pairs $`f_m`$ with $`Tg_{m,u}`$. Move $T$ onto the first argument and apply $`E_u`$ there because $`E_u g_{m,u}=g_{m,u}`$. In particular the resampled coordinate is allowed to equal the hidden one.

For any $f$, put $h=(I-4T/3)f$. Projection and averaging give $`\mathbb E_u\lVert E_u h\rVert^2=\langle h,Th\rangle`$. The key estimate follows from

```math
\lVert f\rVert^2-9\langle h,Th\rangle
=\langle (I-4T)f,(I-T)(I-4T)f\rangle\ge0.
```

The last sign follows by averaging the complementary projections. Thus $`\mathbb E_{u,A}\sum_m Z_{m,u}^2\le1/9`$, since the message indicators partition all words. Also $`\sum_m Z_{m,u}=-1/3`$ pointwise. With $M$ messages, taking positive parts and then Cauchy–Schwarz gives

```math
\mathbb E_{u,A}\sum_m g_{m,u} Z_{m,u}
\le\frac{\mathbb E_{u,A}\sum_m |Z_{m,u}|-1/3}{2}
\le\frac{\sqrt M-1}{6}.
```

This also holds after averaging tapes. For $`M\le5`$, the right side is strictly below $5/24$, contradicting (1). The unequal weights of the two experiments matter because a receiver must meet the success requirement separately on matches and mismatches.

## A simpler four-bit upper bound

Use four independent public probes, each consisting of a uniform ambient vector $z$ and a uniform binary linear functional $`\lambda`$ on the output. Send the four bits $`\lambda(R(z))`$. A probe is usable when $`z\in H_{u,G}`$. Reject on any usable discrepancy with the proposed map $W$. On agreement keep the proposal with probability one for at least three usable probes, $61/64$ for exactly two, and zero otherwise. On a kept proposal use the prescribed observer gate and table bit. Return zero on rejection. This uses only a finite public tape.

The usable count $J$ is binomial with four trials of probability $1/2$. A true proposal is kept with probability $`343/512\gt2/3`$. For a false proposal the nonzero difference on the hyperplane has kernel fraction at most half. The functional catches a nonzero value with probability half. Thus a usable probe passes with probability at most $3/4$, with equality at rank one. The worst false keep probability is

```math
\frac{(3/4)^4+4(3/4)^3+6(61/64)(3/4)^2}{16}
=\frac{2673}{8192}\lt1/3.
```

For **three probes using only the usable count and agreement flags**, rejecting every discrepancy can only help. On an agreeing transcript the false-to-true likelihood ratio at rank one is $`(3/4)^J`$. The cheapest way to retain true mass $2/3$ keeps all mass at counts three and two, then $1/6$ more mass at count one. The resulting false mass is $`199/512\gt1/3`$. A rank-one visible difference preserving the favorable gate exists by changing one symbol in the embedding. This last calculation restricts the decision rule to those flags. It leaves arbitrary three-bit encoders and decoders open.

## Evidence

[Exact checks](erased_symbol.py) cover 384 differences between restricted maps in small analogues, all 65,536 four-message maps on three binary symbols, the rank-one probe law and the error constants. The best weighted difference on this tiny cube is $1/9$. The large-alphabet contradiction uses the separate bound on $e$.

[Lean](ErasedSymbol.lean) checks the operator inequality from self-adjointness and the quadratic bound, and the final five-message contradiction from the stated scalar estimates. The embedding, projection identities, Cauchy–Schwarz step and protocols are hand arguments. No independent review or priority claim. The checks used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/erased_symbol.py"
F="$PWD/$D/ErasedSymbol.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```
