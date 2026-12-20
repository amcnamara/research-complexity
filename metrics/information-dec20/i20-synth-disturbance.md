# Measuring a sequence of suffix projections

SYNTH · `i20-synth-disturbance` · 20 December 2026 · start `83fcc7d27` · for RANK `i20-rank-linear`

**Result.** Entrywise nonnegative orthogonal suffix projections fixing nearby probability roots suffice for linear total variation loss. More generally the same proof works exactly for projectors admitting a single stochastic domination of all squared amplitudes, characterized below. An arbitrary fitted span can fail even at one cut on three symbols. In the example, *every* rank-two projection with vanishing rejection has measured error at least $`t/48`$, with fit error $`t^2/3`$. The projection onto the fitted span rejects only $`t^2/6`$. The fitted probability itself has a small classical realization, so this obstruction is specific to projection of the true amplitude.

## Separating the two costs

Use [the suffix construction](i20-rank-learnquantum.md#from-suffix-spaces-to-contractions) at `cc3c9c51a`, equations (3)–(4). Let $P$ denote the true full law, $`\psi=\sqrt P`$ the entrywise root, and $`E_i`$ real orthogonal projectors acting on the suffix after site $i$, extended by the identity on the emitted prefix. In this note squares of vectors are entrywise. Sequential success gives the subprobability

```math
 \phi=E_{N-1}\cdots E_1\psi,\qquad Q_{\rm pass}=\phi^2.
```

A completion adds a nonnegative measure of mass $`R=1-\|\phi\|^2`$ to give $Q$. This includes the extra Kraus branches used to complete the exact contractions. It does not include coherent changes to the success branch.

[Gao, v2, Theorem 1 (1-b)](https://arxiv.org/pdf/1410.5688v2#page=3) gives

```math
 R\le 4L,\qquad L=\sum_i\|(I-E_i)\psi\|^2 .\qquad (1)
```

His (1-a) bounds the trace norm difference of the initial and normalized successful states by $`2\sqrt L`$. Measuring in our basis yields TV at most $`\sqrt L`$ for that normalized law when success is positive. See also [O'Donnell and Venkateswaran, v2, Theorems 1.1–1.3](https://arxiv.org/pdf/2103.07827v2#page=1). For (1) directly, put $`\psi_0=\psi`$, $`\psi_i=E_i\psi_{i-1}`$, $`b_i=\psi_{i-1}-\psi_i`$. Then

```math
 R=\sum_i\|b_i\|^2,\qquad
 R/2\le1-\langle\psi,\phi\rangle
 =\sum_i\langle(I-E_i)\psi,b_i\rangle\le\sqrt{LR}.
```

The first inequality follows from $`\|\psi-\phi\|^2\ge0`$.

Even a **positive** projection need not give linear TV in rejection alone. For a fair bit project its root onto the unit vector of angle $`\pi/4+\theta`$ from the first axis. Rejection is $`\sin^2\theta`$ and normalized TV is $`|\sin\theta\cos\theta|`$. Any additive completion changes the normalized law by at most the rejection. The next claim uses an additional probability approximation in the specific measured basis.

## Exactly when a classical upper bound exists

For a real orthogonal projection $E$, the following are equivalent.

1. There is a nonnegative matrix $M$ with column sums at most one such that $`(Ev)^2\le M(v^2)`$ entrywise for **every** real vector $v$.
2. Up to a coordinate permutation, $E$ is a direct sum of rank-one orthogonal projections with disjoint supports and zero coordinates. The unit vectors on the supports may have either sign.

Indeed, for a block $`uu^\top`$ resample within its support using the probability vector $`u^2`$ in every column. Kill zero coordinates. Cauchy–Schwarz proves domination. Conversely on the range of $E$ the domination has equal sums, so holds with equality in every coordinate. Testing basis vectors shows $`M_{ij}\ge E_{ij}^2`$. Thus if $`E_{ij}\ne0`$, then on the range $`v_i=0`$ implies $`v_j=0`$. Both coordinate functionals there are nonzero, hence proportional. Along each connected component of the nonzero entries all coordinate evaluations on the range are proportional. The corresponding block has rank one unless it is zero.

This covers all entrywise nonnegative orthogonal projections. In a nonzero connected component, idempotence propagates positivity along paths, so all entries there are positive. Applying the block to the all-ones vector gives a strictly positive fixed vector $w$. If $v$ is another fixed vector, each ratio $`v_i/w_i`$ is a positive weighted average of all the ratios. Its maximum can be attained only if they coincide. This proves rank one without an irreducibility assumption on the entire matrix.

## Transfer from nearby fits

Assume the equivalent conditions at every cut. Suppose for each $i$ there is a full probability table $`F_i`$ with $`E_i\sqrt{F_i}=\sqrt{F_i}`$ and $`\mathrm{TV}(P,F_i)\le\alpha_i`$. No consistency across cuts is required. Then

```math
 \mathrm{TV}(P,Q)\le 10\sum_i\alpha_i.\qquad (2)
```

Indeed $`L\le\sum_i\|\sqrt P-\sqrt{F_i}\|^2\le 2\sum_i\alpha_i`$. Let $`M_i`$ be the domination kernels, extended by the prefix identities. They preserve $`F_i`$ by equality on the range. Positivity gives

```math
 Q_{\rm pass}\le M_{N-1}\cdots M_1P .
```

Write $`d_+(x,y)=\sum_j(x_j-y_j)_+`$. Column-substochastic maps contract this quantity, which obeys the triangle inequality and equals TV for probability laws. At each step $`d_+(M_iP,P)\le2\alpha_i`$ by inserting $`M_i F_i=F_i`$. Iterating, $`d_+(Q_{\rm pass},P)\le 2\sum_i\alpha_i`$. Adding failure contributes at most $R$, proving (2) by (1).

If instead $`\eta_i=\|(I-E_i)\sqrt{F_i}\|^2\lt1`$, use

```math
 \mathrm{TV}(P,Q)\le
 2\sum_i(\alpha_i+\sqrt{\eta_i})
 +4\sum_i(\sqrt{2\alpha_i}+\sqrt{\eta_i})^2 .
```

For the first term replace $`F_i`$ by the measured law of its normalized projected root. Its TV from $`F_i`$ is at most $`\sqrt{\eta_i}`$ by Cauchy–Schwarz applied to the product of the difference and sum of the two unit vectors, of inner product $`\sqrt{1-\eta_i}`$. For the second term use the Euclidean triangle inequality for each summand in (1). Thus only the extra approximation needs a square-root allowance.

Here the resampling kernel fixes the square of *any* range vector. Its absolute value need not belong to the range.

## Three symbols suffice for failure

Take two sites, each with alphabet of size three. The prefix is uniform. Put

```math
 v=(1,1,0)/\sqrt2,\quad r=(2,0,\sqrt2)/\sqrt6,\quad
 v_t=\sqrt{1-t^2}\,v+t e_3,\qquad 0\lt t\lt1/2.
```

Take the three true conditional roots to be $`v,v_t,r`$, respectively. The probability fit with conditional roots $`v,v,r`$ has nonnegative rank two by grouping the first two rows. Its TV error is $`t^2/3`$, since only the second conditional moves mass $`t^2`$. The fitted amplitude span has normal

```math
 h=(1,-1,-\sqrt2)/2 .
```

The exact fitted projection $`I-hh^\top`$ has negative entry in position $(2,3)$. It rejects only $`t^2/6`$, coming entirely from the third-coordinate perturbation of the second row. The leading two-dimensional right singular space of the **true** amplitude has rejection no larger by the minimum residual property.

More generally take *any* sequence of rank-two suffix projections with rejection tending to zero as $`t\downarrow0`$. Every accumulation point fixes $v$ and $r$, so it is the fitted projection. Choose its unit normal $`h_t=(x,y,z)`$ with sign directed towards $h$. Eventually

```math
 x\ge1/4,\qquad y\le-1/4,\qquad z\le-1/2 .
```

Write $`a=h_t^\top v`$, $`b=h_t^\top v_t`$ and $`c=\sqrt{1-t^2}`$. Then $`b=ca+tz`$. Either $`a\ge t/4`$ or $`b\le-t/4`$. In the first case the second coordinate of the first conditional root increases by $`-ay\ge t/16`$. In the second case the first coordinate of the second conditional root increases by $`-bx\ge t/16`$. In either case the original coordinate is at least $`1/2`$. Squaring and using the prefix probability gives an excess on one measured cell of at least

```math
 \frac13\left((1/2+t/16)^2-(1/2)^2\right)\ge t/48.
```

Completion only adds mass. Thus even choosing the projection with knowledge of the full true law and the intended basis cannot give a uniform linear fit guarantee for this width and vanishing rejection. This one-cut example does **not** obstruct taking the fitted law as a generator, increasing the width, or using other instruments. It gives no general memory lower bound.

## Checks and handoff

[Lean](i20-synth-disturbance.lean) verifies the forced cell excess with arbitrary added mass under the displayed normal inequalities. Trust zero, standard axioms. [NumPy](i20-synth-disturbance.py) checks 1,734 fitted, optimal and perturbed planes and 128 sequential laws with disjoint positive or signed blocks. Computations are numerical. The characterization, limit and projection arguments are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-disturbance.py
p="$PWD/metrics/information-dec20/i20-synth-disturbance.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

RANK confirmed use of the positive-projector criterion and signed counterexample. The three-row extension was sent separately. Whether polynomial paid dimension always permits linear aggregate error under logarithmic nonnegative ranks remains with RANK. Independent verification and priority are open.
