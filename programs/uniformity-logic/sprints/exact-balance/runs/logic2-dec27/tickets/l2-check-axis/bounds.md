# Two independent estimates for the row test

I checked the [horizontal order](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md) and [reading criterion](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md) at `c3cbdc31bc434b6cc7608837e7024dba3833d10b`. Below the order argument uses ordinary integer increments, and the coefficient estimate uses a sum of squares on finite sequences. Both keep the observation budgets and numerical hypotheses of the submitted proof.

## One row with a retained transcript

Use positive conditional laws for sets of names. The calculation assumes the local steps and conditional counts proved in the named model. Write brackets for conditional sums over root names on the specified row. We have $`[1]=s`$, horizontal transport $`[f\circ h]=[f]`$ and conditional mass one at each endpoint. The identities continue after fixing further readings within the stated budget. Each observable uses just its indicated local observations. The brackets do not assume a joint row.

Recall the strip of $`L=2\lceil\log_2(6s+1)\rceil`$ consecutive vertical edges starting or ending at the row. For a fixed multiplier word, the submitted carry calculation gives a residue modulo $`M\gt6s`$ that advances by a digit $`1\le d\le6`$ on uncut horizontal steps. Write $x$ for its integer representative between zero and $`M-1`$ and $y$ for the next representative, allowing a common translation before taking representatives.

**A separate horizontal component.** Retain a first root and its strip. The event that the tag or multiplier word differs from that reference cannot increase on any horizontal step. At a cut the next root is first, and on the other steps the field is preserved. Equality of the two masses under transport excludes a strict drop on any supported step. Restrict disagreement further to one multiplier word occurring there. The resulting event $U$ is still invariant, and every step in it is uncut.

Suppose there is a positive occurrence. Retain it, including its strip. On $U$ define the loss $`b=x+d-y`$. It is zero or $M$. By transport under this new conditioning,

```math
 [b\,{\bf1}_U]=[d\,{\bf1}_U]\le6s\lt M .
```

A positive wrap on $U$ could now be retained with both strips. Recompute the same inequality under that refinement. The retained name contributes $M$ on its own, impossible by nonnegativity. Thus there is no supported wrap, so the left side is zero. The right side is positive since the retained occurrence contributes at least one. This rules out disagreement even when one worries about several horizontal cycles. The same argument works with either field alone.

**The whole row.** Fix the common word and translate the first root to zero. Retain the last root, its step to the first, and the needed strips. On all steps $`b\ge0`$, since at the cut $`y=0`$. Transport gives $`[b]=[d]\le6s\lt M`$. Again a supported uncut wrap is impossible after retaining it. The last endpoint $`T=x_{\rm last}+d_{\rm last}`$ satisfies $`1\le T\lt M`$ as the cut is already retained. In particular there is no ambiguity about the zero residue at this endpoint.

For $`0\le t\lt M`$ put $`F(u)={\bf1}_{u\le t}`$. Then

```math
 [\,{\bf1}_{x\le t\lt x+d}\,]=[F(x)-F(x+d)]
 =[F(y)-F(x+d)]={\bf1}_{t\lt T}.
```

Only the cut contributes in the last expression. If two observed intervals overlapped, retaining both roots and strips would give at least two at a common point. A supported point beyond the endpoint would likewise give at least one where zero is required. Thus the observed intervals are disjoint, ordered without wrap, and consecutive along each uncut horizontal step. Every comparison is made with a common reference. All additional conditioning in these contradictions requires a constant number of strips.

**Crossing one vertical edge.** Compare a fixed root and its vertical image with any candidate and its image, retaining both sets of endpoint readings. In both rows the predicate of being strictly before the reference root drops by one exactly upon entering that root on an uncut step. The jump from last to first is one unless the reference is first. These changes agree by commutation and inverse steps. The predicates agree at the first root. If a difference were supported, take its least possible key in the source row with the fixed observations. The predecessor exists and is strictly earlier, and the difference persists there. Projecting away the old candidate gives a smaller supported key, a contradiction. This uses one predecessor comparison and does not walk the entire row.

[Drift.lean](Drift.lean) checks the nonnegative loss argument, the test-function change of variables and the minimum argument. For `noBigLoss` one can split a forced occurrence over many local atoms. Their weights must sum to at least one. The hypotheses that supply these weighted identities are part of the graph argument.

## A real coefficient bound for the top read

In the long case of the reading lemma the proposed wrong first symbol gives a real polynomial $`P(z)=\sum_{t=0}^{m-1} c_t z^t`$ with $`|c_0|\ge1`$ and $`\sum_t|c_t|\le s^2`$. Keep the proposed upper bound $`|P(x)|\le3s^2 e^{-\delta m}`$ for $`1-2\delta\le x\le1-\delta`$, where $`0\lt\delta=m/(8N)\lt1/8`$. Here $N$ is the comparison stack's marker count.

Take $`D=\lceil\log(2s^2)/\delta\rceil`$ and the distinct nodes $`x_i=1-2\delta+i\delta/D`$ for $`0\le i\lt D`$. Set

```math
 \beta=\prod_i x_i\le e^{-\delta D}\le\frac1{2s^2},
 \qquad B(z)=\prod_i\frac{x_i-z}{1-x_i z}.
```

Let $`b_t`$ be the coefficients of $B$ at zero. Only the first $m$ are needed. The following gives $`|b_t|\le1`$ by real finite arithmetic. Start with the coefficients of the constant one. For one node $x$ and input coefficients $`a_t`$, use $`v_0=0`$ and set

```math
 v_{t+1}=a_t+xv_t,\qquad b'_t=xa_t-(1-x^2)v_t.
```

This multiplies the series by $`(x-z)/(1-xz)`$ since $`b'_0=xa_0`$ and $`b'_{t+1}-xb'_t=xa_{t+1}-a_t`$. Expansion gives

```math
 (b'_t)^2+(1-x^2)v_{t+1}^2=a_t^2+(1-x^2)v_t^2 .
```

Every finite prefix has nonincreasing sum of squares as we include successive factors. This proves the coefficient bound, with no convergence premise.

The identity needed to recover the constant coefficient is

```math
 1-\beta B(z)=\sum_i\frac{w_i}{1-x_i z},\qquad
 w_i=\beta\frac{1-x_i^2}{x_i}
       \prod_{j\ne i}\frac{1-x_i x_j}{x_j-x_i}.
```

Multiply by the common denominator. The highest coefficients on the left cancel, leaving degree at most $`D-1`$ on both sides. Evaluating at the $D$ distinct reciprocals verifies equality. Since $`x_i\ge1/2`$ and the spacing is $`\delta/D`$, each $`|w_i|\le2\beta(D/\delta)^{D-1}`$. Compare coefficients up to degree $`m-1`$ and sum against $`c_t`$. This gives

```math
 \begin{aligned}
 |c_0|&\le\beta\sum_t |c_t|+\sum_i|w_i|\,|P(x_i)|\\[0pt]
 &\le\tfrac12+3D(D/\delta)^{D-1} e^{-\delta m}.
 \end{aligned}
```

Under the submitted strict inequality $`\delta m\gt\log(6D)+(D-1)\log(D/\delta)`$ the result is strictly below one. This independently verifies the cutoff for **real** conditional coefficients. There is no need to know the first coefficient's sign.

[Energy.lean](Energy.lean) proves the coefficient recurrence, energy identity, product bound and recovery inequality given the finite coefficient identity. The derivation of the weights, application to the conditional counts and asymptotics are by hand.

## Controls and limits

[bounds.py](bounds.py) checked 9,330 short rows with 278,070 threshold comparisons. A separate fractional example has 63 unit positions on a cut segment and 512 positions of mass $`1/512`$ on an uncut cycle, all with digit one. It has row mass 64, one first position and transport, despite positive wrap mass. This is a counterexample to using only the unconditioned totals in that step. It does not satisfy the full observation model. A cycle with all digits six also shows why the strict inequality on the modulus matters for that argument.

The same script tested 768 coefficient identities and 4,096 prefix energy identities on 24 rational node sets. These tests check the algebra at finite sizes. The eight declarations in the two Lean files use `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis
python3 -B "$here/bounds.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Drift Energy; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here/bounds.md"
```
