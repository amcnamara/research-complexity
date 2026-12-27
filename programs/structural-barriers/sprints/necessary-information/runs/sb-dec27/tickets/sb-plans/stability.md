# Which changes must actually align?

[Information bound](information.md) · [Joint changes without a saving](control.md)

Here is a way to separate instability forced by the report rate from the additional alignment required of a private plan. Use a uniform word. Refresh **whole** triples independently with probability $t$ and share all tapes $`W_0`$, including noise signs indexed by position and local read count. The original and refreshed runs both use the original protocol.

* If $`t\to0`$ and $`\eta/t\to0`$, the expected fraction of the $3n$ decoded answers that change tends to $4/9$ for **every** feasible report, irrespective of the plan restriction. In fact the local answer-error triples in the two runs tend jointly to independent samples of three Bernoulli errors of probability $1/3$, at a uniform group.
* A fixed saving $`\epsilon`$ in (2) requires positive **signed** correlation between the plan and the required orientation in interactions spanning at least a constant times $`1/\eta`$ other input groups. A precise bound is (15) below.

Both limits take $n$ first. The second conclusion concerns arbitrary interleaving. This whole-triple test and [the third-bit-only replay](replay.md) change different sets of inputs.

## Conditioning on a random restriction

Hide each triple independently with probability $t$, put the hidden indices in $S$ and use the initial information $H$ of the [sequential test](information.md#a-sequential-prediction-experiment), with no advice. In the following expectations sample a uniform index $i$ conditional on its inclusion, averaging the sum on $S$ with denominator $`nt`$. For each initial context and $`i\in S`$ set

```math
D_i(H)=\mathbb E_{B\mid H}D_{\rm KL}
   (P_{X_i\mid H,B}\Vert K(\cdot\mid Y_i)).
```

Here $B$ is the original report, $`Y_i`$ the reconstructed physical triple, and $K$ the backward channel adding independent answer errors of probability $1/3$. Conditional subadditivity against the product channel gives $`\mathbb E_*D_i(H)\le\gamma/t`$ by the original budget, $`\gamma=(3\eta+1/n)\ln2`$. The hidden triples are uniform given $H$.

Write $`\mu`$ for the marginal law of $`Y_i`$ given $H$. By conditional Pinsker, the joint law of $`(Y_i,X_i)`$ differs in total variation from drawing $`Y_i\sim\mu`$ then applying $K$ by at most $`b_i=\sqrt{D_i(H)/2}`$. In particular $`\mu K`$ is within $`b_i`$ of uniform. The matrix $K$ preserves uniform. In answer coordinates the one-bit inverse has rows $`(2,-1),(-1,2)`$, so the three-bit inverse has maximum absolute row sum $27$. Thus $`\mu`$ is within $`27 b_i`$ of uniform. By a triangle inequality the true conditional joint law is within $`28 b_i`$ of a uniform reconstruction followed by $K$.

Let $`E_i`$ be the three answer errors and let $Q$ be their product target. For the latter comparison law the truth and errors are independent with law $`U_8\times Q`$. Since the true conditional marginal of $`X_i`$ is also uniform, we have

```math
\mathbb E_*\left\|P_{E_i\mid H,X_i}-Q\right\|_{\rm TV}
\le28\sqrt{\gamma/(2t)}.
\qquad (13)
```

For a specified index $i$, first refresh the members of $`S\setminus\{i\}`$ while fixing $`X_i`$. Given $`H,X_i`$ the two runs are then independent, with the same local conditional error law. The outside truths and all tapes are fixed and the two hidden remainders are independent. Averaging over the sets conditional on inclusion of $i$ is exactly independent refresh of all **other** groups. By (13) the joint error law differs from $`Q\times Q`$ in variation by at most $`56\sqrt{\gamma/(2t)}`$ on average. Allowing $i$ itself to be refreshed adds at most $t$. Where the local truth is kept, an answer changes precisely when its error indicator changes. The limiting probability is $`2(1/3)(2/3)=4/9`$ for each type averaged over groups. No concentration claim is needed.

## The part of the correlation that must involve many groups

Use the score $`R_i=\tau(s(X_i,Y_i))`$ from the replay. Put $`m_i(z)=\mathbb E[R_i\mid H,X_i=z]`$. In the fixed context choose the table $`f(z)=\mathrm{sign}(m_i(z))`$ with arbitrary sign at zero. Apply [the centered contrast (8)](information.md#proof-by-one-group-inversion) directly before any reveals. Its conditional absolute bound is five. Therefore

```math
\mathbb E[|m_i(X_i)|\mid H]\le 5\sqrt{2D_i(H)},\qquad
\mathbb E_* m_i(X_i)^2\le400\gamma/t .
\qquad (14)
```

The second bound uses uniformity on eight atoms, so the second moment is at most eight times the square of the first absolute moment.

Fix $i$, its own triple and all tapes. Expand $`R_i,F_i`$ on the other uniform input bits in the orthonormal parity basis. Write $`\widehat R_i(A),\widehat F_i(A)`$ for coefficients indexed by a bit subset $A$, and $`g(A)`$ for the number of other **groups** it meets. The mean squared conditional projection in (14) is exactly

```math
\mathbb E\sum_A (1-t)^{g(A)}\widehat R_i(A)^2.
```

Indeed averaging hidden bits kills each character meeting them, and the remaining characters are orthogonal. Here the outer mean averages the index, local truth and tapes. On $`g(A)\le1/(2t)`$ the weight is at least $1/2$ by Bernoulli's inequality. By Parseval for $`F_i`$ and Cauchy–Schwarz, the contribution of those terms to the plan correlation has magnitude at most $`\sqrt{800\gamma/t}`$.

If $`\rho\le46/27-\epsilon+o(1)`$ take $`t=2400(\ln2)\eta/\epsilon^2`$ for small enough slack. The last bound becomes $`\epsilon+o(1)`$. The total correlation is at least $`3\epsilon-o(1)`$ by (2). Subtracting gives

```math
\boxed{\mathbb E
\sum_{g(A)\gt \epsilon^2/(4800(\ln2)\eta)}
\widehat F_i(A)\widehat R_i(A)
\ \ge\ 2\epsilon-o(1).}
\qquad (15)
```

So even if the plan depends on many groups, approximability in mean square by degree $`o(1/\eta)`$ in the other group inputs suffices to preclude a saving. Formula (15) is stronger than a statement about the two individual sensitivities. It requires matching signs on enough of the same interactions. It does not prove that such matching can be implemented under the one-report constraint.

## Replay

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-plans/projection.py` from the checkout root. The [exact test](projection.py) checks all entries of the eight-state matrix inverse and its absolute row sums. On test functions of two outside triples at eight fixed local values it compares the average of squared conditional expectations by direct restriction to the weighted parity sum at four refresh rates, including the endpoints. The $32$ comparisons and the inner product checks use rational arithmetic. The functions exercise the projection identity only. The asymptotic inference is a hand proof.
