# A moving core with arbitrarily weighted additions

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof on a proper family of the [direct model](menu.md#model-and-first-adverse-tests). Use $`k=3r`$, $`r=\lfloor n/12\rfloor\ge3`$ and the same [fixed outer body](../om-switch-local/local.md) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. The assumption is [V4 on the supplied zero-function signals](prefixes.md#1-what-must-be-certified-on-a-prefix).

Fix nonnegative integers $s,t$. Consider every mixture of

* an arbitrary law on masks containing a common, unspecified set $`D_0`$ of at least $r-s$ labels, and
* at most $t$ more masks, with **arbitrary real probability weights**.

There is a single $`Q\subseteq H`$ with $`\mathrm{xc}(Q)\le n^{O_{s,t}(1)}`$ and a finite common $`\gamma\ge1`$ such that

```math
 h_Q(w)=h_H(w)\quad\text{on this whole union},\qquad
 \gamma q-a_x\in\gamma H\quad(q\in Q,\ \text{every direct word }x).
```

Consequently the same polynomial-width dictionary pays every tie and losing deficit there by [the support identity](prefixes.md#what-the-lift-retains). A tiny added weight can put linearly many labels of a mask below every fixed frequency threshold. Thus the hypothesis of [the rare-label theorem](cone.md) need not hold. The core law can itself have many different frequencies. This includes [DENSE's varying weights](../om-dense/repair.md) at $s=t=1$, with a different body and a larger polynomial price. Compare [KERNEL's marginal restriction](../om-kernel-radial/margins.md) at `46f0566d8` and [the singleton-winner limit](../../reports/2027-01-01-thresholds.md) at `18c5ee4c4`. Here pair comparisons are essential to the proof.

## 1. Prefixes with a small nonnegative remainder

Follow [the cone transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale) through the bit, guard and terminal zero constraints. Use $`M,P_i`$ for mass and singleton readings, $`L=r(r-1)`$, $`b_x=L a_x`$, and $`H_0,C`$ as in [the residual identity](prefixes.md#1-what-must-be-certified-on-a-prefix). Increasing $t$ to one is harmless. Put

```math
 K=20(t+1),\qquad E=4K+2K t\cdot t!,\qquad J=\max(4,t\cdot t!).
```

Use sufficiently large $r$ depending only on $s,t$ so that $`K(r-1)\lt C`$ and $`LrE/C\lt1/2`$. The finitely many smaller dimensions may use the finite [exposed list](../../reports/2027-01-01-exposed-list.md).

For each set $D$ specified below use the cone $`R(D)`$ in [section 2 of the cone proof](cone.md#2-the-cone-for-a-partition), with constants $J,s$ and complement of $D$ as its small part. It has all word signs and accepts every actual law with frequencies at least $`1/(3J)`$ on $D$ and at most $s$ other labels per mask. It accepts every nonnegative multiple too.

At each prefix $h$ keep the proximity requirement on $`z_h`$ in that proof, and require

```math
 z_h=e+\sum_D y_D,\qquad e\ge0,\quad M(e)\le E/C,\qquad y_D\in R(D).   \qquad (1)
```

The sum uses the sets for this prefix only. For the mode $01$ loss the nonnegative pair and mass terms of $e$ can be discarded, and all its singleton terms sum to $rM(e)$. All remaining modes are nonnegative there. Hence $`b_x^\top z_h\ge-LrE/C`$. At the first nonzero integer pairing the proximity error adds at most $`H_0/C`$. Since their sum is below one, a negative integer is impossible. This proves soundness for **every** list of sets on the live prefixes. By termination and the [facet argument](gates.md) all translated extra points are covered after a common dilation.

## 2. Comparisons at a true row

Take a promised row $w$. Perturb it to $`w'=(1-\epsilon)w+\epsilon u`$, with positive $`\epsilon`$ arbitrarily small and $u$ a generic actual mixture with all frequencies above $1/4$. Such mixtures exist near the uniform law by spanning. Avoid the finitely many vertex ties. For each linear comparison $f$ below nonzero at $w$, require the same sign at $w'$ and $`|f(w')|\ge|f(w)|/2`$. There are finitely many comparisons. The added component $u$ is accepted in (1) with $`D=[k]`$.

Use a successful copy at $w'$ through termination. At prefix $h$ write $`a=(\prod_{i\le h}q_i)/A_h`$, and take $`z_h=a w'`$ as in [the transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale). Compare two readings by their values on $`v_1,\ldots,v_h`$ in lexicographic order, breaking unresolved ties by label index. Each difference $f$ used below has one-norm at most $K$ and is integral on integer arrays after multiplication by $r-1$. Therefore

```math
 a f(w)\gt 2K/C\quad\Longrightarrow\quad
 \text{the first unequal digit comparison is present and positive}.   \qquad (2)
```

Indeed, if all are equal then $`a|f(w')|\le K/C`$ by unrolling the residual. Otherwise the first difference has magnitude at least $`1/(r-1)`$, larger than the residual bound $K/C$ at that step. Its sign agrees with $f(w')$. These arguments allow the perturbation to split any true tie.

## 3. Including the core without knowing its weight

Merge added masks containing $`D_0`$ into the core law, of total weight $`\beta`$ in $w$. For the diagonal use $`y_{ii}=P_i(y)`$. Use all the orders, one per label $i$, of the distances

```math
                      P_i(y)+P_j(y)-2y_{ij}\quad(j\in[k]).
```

In (1) include the unions of at most $`2^t`$ initial segments of these orders with up to $2s$ labels removed. If $`a\beta\le4K/C`$, send the scaled core part to $e$. Otherwise, group the members of $`D_0`$ by their membership patterns in the added masks. There are at most $`2^t`$ groups. At $w$ the distance from one representative to each member of its group is zero, since the expression measures the probability of differing. Its distance to any outsider occurring with probability at most one half **under the core law** is at least $`\beta/2`$. Comparison (2) places all group members before those outsiders. Take a segment ending at the last group member. The union contains the entire core and at most $2s$ outsiders, since the outside frequencies under the core law sum to at most $s$. Deleting the excess gives $`D_0`$. Its cone accepts the scaled core part.

## 4. Splitting the added weights without separating all masks

Write $`A_1',\ldots,A_b'`$ for the remaining added masks of weights $`\pi_i\gt0`$, with $`b\le t`$. Skip this step if there are none. Pick at most $t$ members of $`D_0`$ forming a set $B$ meeting the omissions of every such mask. For **all** sets $B$ of at most $t$ labels, include all final segments of the order of

```math
                 m_j(y)=\sum_{i\in B}(P_j(y)-y_{ij}) .
```

Both types of comparison satisfy the bounds of section 2 since $`\|P_j\|_1\le4`$. For the chosen $B$ put $`d_i=|B\setminus A_i'|\in[1,t]`$. The core contributes zero, giving

```math
  m_j(w)=\sum_{i:j\in A_i'} u_i,\qquad u_i=d_i\pi_i .               \qquad (3)
```

Fix any ordering of the labels by these true numbers. In $`\mathbb R^b`$ consider the nonnegative cone of vectors for which the right sides of (3) are nondecreasing in **this same order**. Slice by sum one. Each vertex has all its positive entries at least $`1/t!`$. Indeed the active equations of full rank have entries in $`\{-1,0,1\}`$, so the absolute determinant is at most $`b!`$ by the permutation expansion. By convex decomposition in the slice, using at most $b$ vertices by affine dimension,

```math
                          u=\sum_v \lambda_v v,\qquad \lambda_v\ge0 .
```

For each such $v$ let $`D_v`$ be the union of masks having $`v_i\gt0`$. Its contribution to (3) is zero outside $`D_v`$ and at least $`\lambda_v/t!`$ inside. All contributions respect the same order, so **the full gap across this boundary is at least that large**. This applies even when two different mask patterns have equal weighted sums. Reverse the weighting to take the law with masses $`\lambda_v v_i/d_i`$. Its mass is at most $`\lambda_v`$ and each label of $`D_v`$ has relative frequency at least $`1/(t\cdot t!)`$.

If $`a\lambda_v\gt2K\cdot t!/C`$, (2) identifies $`D_v`$ as a final segment of the prefix order. Its cone accepts the contribution. Otherwise put this part into $e$. Even before multiplying by $`1-\epsilon`$, the total scaled mass put there is at most $`4K/C+2Kt\cdot t!/C=E/C`$. The reversed contributions sum to the exact added weights. This proves (1) on every prefix.

## 5. Charging all choices and taking limits

Use [the threshold boxes](cone.md#3-paying-for-the-label-split) on the digit comparisons after clearing denominators. Equality and order on a live prefix are forced by the comparisons in sequence. Ranks use the [finite count tables](all.md#5-sharing-the-slots-across-different-group-sizes). The number of core choices is at most $`(1+k^2)^{2^t}(k+1)^{2s}`$, using empty choices for padding. The other orders and segments cost at most $`(k+1)^{t+1}`$ choices. Use all these sets simultaneously in (1). Each membership is determined by rank comparisons, unions and deletions, hence forced on binary digits. Use the conditional small-set inequalities of [the cone proof](cone.md#3-paying-for-the-label-split) for each set. Zero arrays are allowed. The weight decomposition in section 4 is solely a proof of feasibility. It requires no enumeration of mask identities by the lift.

The only disjunctions over systems are the polynomial list of copies and lengths. For each distinct strict winner needed at the perturbed rows keep one successful witness. Finitely many such witnesses give the finite caps for the bit products. Take the convex hull of the projected pieces as in [the prefix proof](prefixes.md#2-the-bounded-polyhedral-test-on-the-actual-bits). The chosen vertices survive, all marked facets are avoided, and support on every original row follows by continuity as $`\epsilon`$ decreases to zero.

## Coverage and gap

[Exact checks](hidden.py) compare 70,140 ordered subset-sum pairs for three added weights, including exact ties. A 24-label example with nonuniform omission counts and unequal core weights checks 140 retained and 64 discarded contributions across 60 scales and laws. It uses coarse readings with reversed index ties to test (2) and the combinatorics, without emulating the external residual graph. [Lean](Hidden.lean) checks resolution of a gap, the distance bound, persistence of one gap under ordered addition, undoing the weights, the error charge and the resulting integer sign. The six trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The determinant argument, ordering, polyhedral costs, geometry and closure are hand proofs. The [source comparison](checks.md#related-work) applies. Priority and independent verification remain open.

Two restrictions matter here. The core members have finitely many patterns at fixed $t$, and the normalized weight slice has dimension at most $t-1$. Arbitrary hidden measures need not offer either bound. The full-list [exponential cost](blocks.md) still applies. The polynomial result here neither decides the full question nor rules out a different lift.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/hidden.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Hidden.lean")
```
