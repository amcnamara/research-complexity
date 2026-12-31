# A necessary disagreement pattern at a near-cubic record

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author deduction**
[Brief](../../../../SPRINT.md) · [Weighted estimate](weighted.md) at `8888f284e52ac3c059f1e6888d82d6133c423ac7`

## Decision

On the hypothesis of arbitrarily small records against the near-cubic rate, a minimum graph must do the following. Fix a majority sign per comparison over the weighted probes. Resolve the graph once to those reference signs, even if the joint choice never occurs. Measure how a change at each gate propagates through this fixed linear graph to a basis of mixed observations. For **almost every** probe there must be $`\Omega(m)`$ strict minority gates whose propagated columns are independent and each still needs $`\omega(\log m)`$ nonzero entries after subtracting **any** combination of its predecessors in that list. This holds even modulo $`O(m\log m)`$ arbitrary directions fixed before drawing the probe. With $`O(m\log^2 m)`$ such directions the required support still diverges.

This is a necessary condition on the original triangular system. Only the disagreements with **actual strict** comparisons contribute. Dense columns of a formal matrix at signs that never disagree earn nothing. The conclusion does not force those dense comparisons to disappear together on another input.

## 1. A finite inequality with adaptive exceptions

Take $`b=m+1`$, the weighted spaces $`E_a`$, probes $`q_a`$, $`p,d,h,\Phi_a`$ and $`\epsilon`$ of [weighted (1)–(3)](weighted.md#2-a-bound-with-arbitrary-shared-directions). The probes can be fixed before all the following choices. They need only satisfy the stated generic conditions for the graph. Use $M$ physical gaps $`g=B_0w+A[g]_+`$, and let $`s_a=|I_a|`$ count the strict ones. Suppose $`M\le b^D`$ for a fixed integer $`D\ge4`$. Use

```math
 \ell=\lfloor h/(16D)\rfloor,\qquad r+\ell\le d/4,\qquad
 T_*=\frac d8\min\left(1,\frac{h\log_2 b}{4(r+\ell+h)}\right).
```

Allow up to $`b^{h/8}`$ reference choices fixed before drawing $a$. Each gives a binary vector with diagonal matrix $`S`$, a row selector $P$ and a subspace $`H\subseteq\mathbb R^d`$ of dimension at most $r$. Put

```math
 R=(I-AS)^{-1},\quad X=PRB_0,\quad c_i=(PRA)_{:i}.
```

Choose $P$ selecting $d$ rows so that $X$ is invertible on mixed coordinates. Such rows exist by injectivity and triangularity. The columns $`c_i`$ give the net effect of changing the positive part at slot $i$ on the selected later gaps, with the reference substitutions kept throughout. For any set $J$ of labels put

```math
 H_J=H+\mathrm{span}\{c_i:i\in J\},\qquad
 b_i(J)=\min_{z\in H_J}|\mathrm{supp}(c_i-z)|.
```

The disagreement set $`D_a`$ consists of the strict labels where the actual bit $`\mathbf 1_{\{g_i(q_a)\gt0\}}`$ differs from $`S_{ii}`$. Except on at most an $`\epsilon`$ fraction of weights, for **every** listed choice and **every** $`J`$ of size at most $`\ell`$,

```math
 s_a+\sum_{i\in D_a\setminus J} b_i(J) \gt T_* .                 \qquad (1)
```

In particular $J$ may remove the largest contributions after the probe, and the remaining costs are recomputed modulo their entire span.

**Proof.** The identity

```math
 Xw=P g(w)-PRA\big([g(w)]_+-Sg(w)\big)
```

holds on all inputs. In a neighborhood of $`q_a`$ within $`E_a`$ the tied rows stay zero and the strict signs stay fixed. Extend that linear piece to the directions $`\Phi_a v`$. The first term can use at most $`s_a`$ rows, since $P$ selects distinct coordinates. Only $`D_a`$ contributes to the second term. Modulo $`H_J`$ this gives an exceptional row count at most the left side of (1). For each reference there are at most $`(M+1)^\ell\le b^{h/8}`$ choices of $J$, by encoding a sorted list with a padding symbol. Thus all $`(X,H_J)`$ fit the list in weighted (3), using rank allowance $`r+\ell`$. That estimate proves (1). All columns are fixed for a reference while the actual signs can vary arbitrarily. Only the weight used to draw a single probe is random.

## 2. Cost at one record

If at one of these probes some reference and exception set give $`\sum_{i\in D_a\setminus J} b_i(J)\le B s_a`$ for $`B\ge0`$, (1) gives a child of size strictly less than $`M-T_* /(1+B)`$ whenever the probe is outside the exceptional fraction. It suffices for the displayed condition to hold on a fraction **greater than** $`\epsilon`$. The child deletes the strict maxima on that one probe, shares all the ties, and feeds ordinary retained prices. This computes the full smaller support for every real price with no repair. No reference resolution has to be implemented in the child. A bound on this mean disagreement cost is a sufficient condition that allows very large support at rare or consistently signed gates.

Conversely put $`L=M(1-f(m-k)/f(m))`$ at a strict record with $`M=G(m)`$. Then $`s_a\lt L`$ for every probe. If $`T_*\gt L`$, outside the exceptional fraction there are distinct $`i_1,\ldots,i_{\ell+1}\in D_a`$ with

```math
 b_{i_j}(\{i_1,\ldots,i_{j-1}\})\gt T_*/L-1                 \qquad (2)
```

at every step. Otherwise at a failed step (1) has left side at most $`s_a T_*/L\lt T_*`$. In fact the columns of **all** disagreements with $`b_i(\varnothing)\gt T_*/L-1`$ have rank at least $`\ell+1`$ modulo $H$, by (2). This uses adaptive removal of a span. Merely having many nonzero columns would allow them all to be parallel.

For $`f(m)=m^3/\log_2^2(2m)`$ at putative records with $`M/f(m)\to0`$, use $`D=4`$. We have $`L\le 3kM/m=o(d/\log m)`$. For $`r=O(m\log m)`$ the threshold $`T_*=\Omega(d)`$ gives (2) with right side $`\omega(\log m)`$. For $`r=O(m\log^2 m)`$ it gives $`\omega(1)`$. Either conclusion holds on at least a $`1-\epsilon`$ fraction of the weights simultaneously for the listed choices. At records for larger polynomial degrees with $`L\ge T_*`$ this single observation has no such force. The multiple-test growth requirement is in [weighted Section 4](weighted.md#4-one-costed-child-and-the-growth-test).

## 3. A two-sided requirement

Let $`\pi_i^+,\pi_i^-`$ denote the probabilities of the two strict signs for a uniformly drawn weight. Use a reference taking the more frequent strict sign at each gate, choosing arbitrarily at equality. Thus $`\Pr(i\in D_a)=\min(\pi_i^+,\pi_i^-)`$. Write $`\theta=T_*/L-1\gt0`$. For **any** predetermined set $F$ of at most $r$ columns put their span in $H$. Then

```math
 \sum_{\substack{i\notin F\\ b_i(\varnothing)\gt\theta}}
       \min(\pi_i^+,\pi_i^-)
 \ \ge\ (1-\epsilon)(\ell+1).
```

Indeed (2) supplies at least this many labels before averaging over the good weights. This inequality concerns sign frequencies, without adding any gates from different children. It also implies the same lower bound on the sum of the minority probabilities outside **any** fixed set of that size, even chosen by ranking those probabilities. The exceptional weights can depend on $F$.

## 4. What this test leaves open

Sending the reference and the chosen exceptional columns costs only the list size in the proof. It cannot describe arbitrarily many possible actual resolutions. Proving small mean residual cost on a sufficient share of weights for some minimum representation would give the deletion above. Nothing here bounds signed coefficients, output reuse or the density of their net effects. The [global control](control.md) at `cf269379b8ddfeaf1c078761bfbd3cbf20134394` explains a failure of global column sparsity on supplied graphs. It does not settle the minority condition for minima. There is no sign analogue asserted for arbitrary two-lift pairs. This is a hand deduction from weighted (3) and the triangular identity. The Lean coverage of the thinning estimate is recorded with that proof.

## 5. Verification

[Disagreement.lean](Disagreement.lean) proves the selection step and the rank implication from (1) given that residual costs can only decrease when adding the first exceptions, and vanish on the span in the quotient. Apply it with vectors $`c_i+H`$ in $`\mathbb R^d/H`$ and threshold $`\theta`$. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The linear identity, list size, invocation of weighted (3), rate and frequency bounds are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Disagreement.lean")
node graph/github_math.cjs "$d/disagreement.md"
```
