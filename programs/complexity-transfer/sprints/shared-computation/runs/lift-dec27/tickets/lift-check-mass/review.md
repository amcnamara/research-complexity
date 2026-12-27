# Independent review of the real mass inequalities

**Confirmed.** The verdict covers only (1) and (2) of [the pinned SIGNED proof](https://github.com/amcnamara/research-complexity/blob/b4172ba8cc1b273c7fc0e0e12da8cd47a59da8fa/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/descent.md#L5-L79). It concerns exact labelled identities on the full Index product, with arbitrary real rank-one factors and overlaps. It gives no verdict on support count, graph size, priority or subsequent work.

I previously reviewed TRACE and knew the model and the comparison with signed mass. I froze the repeated-address and correlated-sign tests before disclosure. I derived the signed row Gram argument below and ran the independent checks before reading the parent proof. The two arguments share the conditional law. The parent uses paired orthonormal bases. This check controls all signs by computing one matrix product.

## Why the clause charge survives

Write $h=\lfloor m/2\rfloor$, $p=h/m$, $q=p(1-p)$ and $`\rho=\sqrt{(m-1)q}`$. Draw addresses uniformly and tables uniformly from the slice of weight $h$, independently across parties and coordinates. Every decoded word has positive probability for $m\ge2$. Apply the same conditional expectation given the decoded word to every summand. The sum stays one because the lifted identity holds everywhere.

Discard zero terms. Divide a term by its maximum absolute entry. On a full product this divides out the product of the two separate maxima, so each normalized factor has absolute value at most one. Its image vanishes outside its label $A$.

In any coordinate fixed by $A$, let $t$ count the distinct addresses appearing in nonzero rows. Every nonzero column must have the prescribed bit on all $t$ addresses, since it can be paired with each such row. Let $r$ be the number of occurrences of this bit in a sampled table. Conditional on decoding that bit, the address is still uniform. To contribute, it must be one of those $t$ addresses and the other $t-1$ must also agree. For $t\gt r$ this is impossible. Otherwise the probability is

```math
\frac{t}{m}\prod_{j=1}^{t-1}\frac{r-j}{m-j}
\le \frac{t}{m\,2^{t-1}}\le\frac1m .
```

Indeed $2r\le m+1$ and $j\ge1$. These are independent necessary events in distinct fixed coordinates, even if the actual supports are correlated. Their joint conditional probability is at most $`m^{-w_A}`$, independent of the word on the free coordinates. Fixing the local pairs in the clause coordinates leaves separate bounded factors $u,v$ on the free inputs. We can therefore average the following estimate using the same weights for every free word.

## A single Gram identity for all free subsets

Write $J$ for the free coordinates. Put

```math
D(i,b)=\sqrt{(m-1)/q}\,(b[i]-p),\qquad Q(s)=(s-p)/\rho .
```

The density for conditioning one block on decoded bit $s$ is $1+D(i,b)Q(s)$. It is zero for a mismatch and the reciprocal bit probability for a match. Multiplying these densities gives the conditional average on a free word $z$ as

```math
\sum_{T\subseteq J}\alpha_T\prod_{j\in T}Q(z_j),\qquad
\alpha_T=\mathbb E_{a,b}\left[u(a)v(b)\prod_{j\in T}D(a_j,b_j)\right].
```

The expectations on the right use the **unconditioned** free inputs. Choose $`\epsilon_T\in\{-1,1\}`$ so that $`\epsilon_T\alpha_T=|\alpha_T|`$, including a choice of sign for zeros. Set

```math
H(a,b)=\sum_{T\subseteq J}\epsilon_T\prod_{j\in T}D(a_j,b_j).
```

Each row of $D$ has mean zero and mean square $m-1$. The columns sum to zero, so symmetry gives off-diagonal row inner product $-1$ under uniform tables. In the product of two rows of $H$, any two different subsets have a coordinate appearing only once, hence zero expectation. Equal subsets give squared sign one. Thus

```math
\mathbb E_b H(a,b)H(a',b)
=\prod_{j\in J}\left(1+m\,1_{a_j=a'_j}-1\right)
=m^{|J|}1_{a=a'} .
```

This includes the empty free set. Averaging over two independent address vectors now gives

```math
\mathbb E_b\left(\mathbb E_a u(a)H(a,b)\right)^2=\mathbb E_a u(a)^2,
\qquad
\sum_T|\alpha_T|=\mathbb E_{a,b}u(a)v(b)H(a,b)\le1
```

by Cauchy–Schwarz. No independence of the coordinates within either factor was used.

Expanding $Q$ in the two bit indicators costs $1/\rho$ in absolute coefficient sum. A term indexed by $T$ therefore gives refinements $W\subseteq A$ of codimension $`d_W=w_A+|T|`$ with the extra weight $`\rho^{|T|}`$ exactly cancelled. The clause event pays for $`m^{w_A}`$. Restore each term's maximum and sum. Combining coefficients for the same labelled refinement cannot increase cost. The resulting base identity costs at most the lifted mass. Taking the infimum proves the left inequality below.

```math
\min_c\sum_{A,W}|c_{A,W}|m^{w_A}\rho^{d_W-w_A}
\le R \le
\min_c\sum_{A,W}|c_{A,W}|m^{d_W}.
```

For the right inequality, split each refinement by the address tuple on its fixed coordinates. Each of the $`m^{d_W}`$ choices gives a row indicator times the table test of those bits, scaled by the old coefficient. The pieces add exactly to the lifted term and retain its label. Both minima exist since singletons with valid labels give feasibility and the positive weighted norms have compact sublevel sets in finitely many coefficients. The minimizing identities may differ.

For $m\ge6$, $\rho^2\ge(m-1)(1-1/m^2)/4\ge175/144$. Every weight on the left is then at least $`m^{\min_A w_A}`$, yielding (2) for the ordinary minimum absolute coefficient sum.

## What was tested

[stress.py](stress.py) checks both signs and all address counts up to permutation, the one-block Gram matrix, and two nonseparable sign factors on two free blocks. It interpolates the four conditional means directly in the centered bit basis. For a cost $E+O\rho$ with nonnegative coefficients it checks $E\le1$ and $O^2\rho^2\le(1-E)^2$ in rational arithmetic.

| Alphabet | Tight address counts for the majority bit (either bit on a tie) | Weighted free cost |
|---:|---|---|
| 2 | 1 | $1/2+\rho$ |
| 3 | 1, 2 | $65/81+8\rho/27$ |
| 6 | 1 | $11/18+\rho/9$ |
| 7 | 1, 2 | $1745/2401+24\rho/343$ |

The free test saturates at $m=2$. For odd $m$, replacing sampling without replacement by independent cells of the same bias makes the two-address majority probability $2(1-p)/m\gt1/m$. This would break that proof step. The pinned law passes.

[Gram.lean](Gram.lean) verifies the induction step for the signed Gram identity, the squared norm calculation and the final bounded-factor estimate. In the induction, the kernel for one additional coordinate is $U+DV$ with arbitrary sign choices in $U,V$. Their row Grams are identical by induction, starting from a single sign. The Lean statements use raw sums and assume the one-block moments. The sampling law, density expansion, choice of signs and conversion to labelled identities are hand proofs.

The pinned `fibres.py` passed 4,070 label checks and 74,425 pairs. Its final two-bit check is unweighted. The independent replay above includes the full refinement weight. The pinned `Contraction.lean` and the three printed declarations in `Gram.lean` passed with only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Replay from the root with the built dependencies at the indicated location.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets
python3 -B "$d/lift-check-mass/stress.py"
python3 -B "$d/lift-signed/fibres.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/lift-check-mass/Gram.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/lift-signed/Contraction.lean")
```

## Comparison

[GKRS, ITCS 2019, §3 and Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=9) count rank-one terms. The reviewed quantity charges their maximum entries. The cancellation across subsets is related to [Sherstov, Theorem 4.3](https://arxiv.org/pdf/0906.4291v1#page=17) and [Lee and Zhang, Definition 5 and Theorems 7–8](https://arxiv.org/pdf/1003.1443v1#page=6). For odd alphabets the centered kernel is real with unequal magnitudes, outside the strongly balanced sign hypothesis. The [previous local character estimate](https://github.com/amcnamara/research-complexity/blob/c0e9c9d5fc81e023b2050c8f7887349749ee466e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/rectangles.md) treats one subset at a time on grouped inputs. These comparisons are independent of validity. Local citation coverage was partial (S2AG 2026-11-10, arXiv metadata through 2026-12-25). Priority remains open.
