# Total positive separation with clipped continuations

**Supervisor candidate for [obstruction and family](../../../../../OBLIGATIONS.md).** Main snapshot 420f0f2fc759d6b3dece7db0f3654a2e73c3c30e. In [the interval test](layer_gaps.md#statement) bad layers subtract from the gain in the chosen interval. For clipped branches one can discard every negative term separately, even with arbitrary variation of the reference acceptance level.

## Claim

Use either benchmark and the nonuniform model of the interval test. Thus $`N`$ counts all positions including ignored ones in K3 at parameter one, or all edges for labelled HALF-CLIQUE with ceiling half threshold. Use one finite input-independent law of DAGs per length. Charge each binary AND or OR and unary NOT once, including input inversions, with constants, wires, sharing and fan-out free. Require polynomial mean size and polynomial mean total size of the positive unbounded fan-in descriptions of the successive NOT inputs after every earlier prefix is fixed, including unreachable ones. These descriptions have depth at most two.

Allow draw-dependent NOT cap $`0\le q_i\le K L`$ and width $`1\le D_i\le L^c`$ with fixed constants and $`L=\log_2 N`$. In each frozen branch use only positive combinations of weight thresholds and answers agreeing with the target on at most $`D_i`$ consecutive layers and clipped to zero below and one above. Count their implementation. Put

```math
a(q)=\min(q,\lfloor\log_2 L\rfloor),\qquad
C(q)=2^{a(q)}-1+L\sqrt{q-a(q)}.
```

Write $`Y_w`$ for the least acceptance probability on a yes word of weight $`w`$ and $`Z_w`$ for the greatest on a no word there. Both labels occur throughout the middle third at large lengths. Then

```math
M=\sum_{N/3\le w\le 2N/3}(Y_w-Z_w)_+
   \ \le\ O\big(\mathbb E_i D_i(1+C(q_i))\big). \qquad (1)
```

At depth three with $`q_i\le\lfloor L\rfloor`$ one may use $`L^{5/2}[q_i\gt0]`$ in place of $`C(q_i)`$. This last estimate targets the full cap. All costs, widths and caps can be correlated.

## Keep the selection outside the derivative

Use [the outer placement](layer_gaps.md#from-the-interval-sum-to-a-fixed-circuit) with native inner order $`V=\lfloor\sqrt{N/8}\rfloor`$ for K3 or $`V=\lfloor s/128\rfloor`$ for ambient native order $`s`$. There are $`B`$ fixed ones, $`F`$ optional positions and $`Q=\binom V2=\Theta(N)`$ data positions, with $`B+Q\lt N/3`$ and $`B+F\gt2N/3`$. Use a uniform optional count $`j`$ in $`0,\ldots,F`$ in fixed order. Neither the circuit draw nor the data experiment depends on this count.

Use [the paired placement](../tickets/sim-limit-advantage/hidden.md#force-both-labels-at-the-same-weight) inside the data. Join a clique of size $`\lceil V/2\rceil-v/4`$ to a pool of $`\lfloor V/4\rfloor`$ vertices, isolating the rest, for $`v=4\lfloor V^{1/6}/4\rfloor`$. Generate product edges $`X`$ in the pool at a uniform bias in $`[5/32,3/16]`$. On a uniform $`v`$-set replace the internal edges by a uniformly relabelled graph with a clique of order $`v/4`$, or a bipartite graph, keeping the count. The embedding fails with probability smaller than any inverse polynomial. Use identical placements on failure. Both weights equal $`W=B+j+w_0(X)`$, with data weight $`0\le w_0\le Q`$.

Fix $`e(w)`$ to indicate middle weights with positive gap in the **original** law. For every completion each middle weight occurs exactly once as $`j`$ varies. Thus the expected yes minus no output times $`e(W)`$ is at least $`M/(F+1)-o(1/N)`$. Truncate combined costs at a sufficiently large polynomial by replacing expensive draws by zero. Markov loss is $`o(1/N)`$. Keep $`e`$ unchanged.

Fix remaining draw $`i`$ and optional count. For transcript $`t`$ use provisional responses $`U_t,V_t`$ at labels zero and one. A clip on $`[l,l+d-1]`$ becomes cuts at $`l+d`$ and $`l`$, respectively. Thus both responses are increasing and $`U_t(w)\le V_t(w)\le U_t(w+D_i)`$ when in range. For actual transcript $`T(X)`$ put

```math
U(X)=U_{T(X)}(W),\qquad h(X)=V_{T(X)}(W)-U(X)\ge0.
```

[Same-weight hiding](../tickets/sim-limit-advantage/hidden.md#hide-the-placement-keeping-the-weight-index) bounds the selected difference above by $`\mathbb E[e(W)h(X)]+o(1/N)\le\mathbb E h(X)+o(1/N)`$. Indeed expanding all paths at each fixed weight leaves constant depth and polynomial size. Select $`W`$ before the final thinning. The chance that either selected description needs two retained edges is $`O(V^{-6}+V^{2/100-17/8})=o(1/N)`$. Condition just on the final set, exterior and internal count at fixed bias. These determine the final supports and $`e(W)`$. Each original or relabelled slice has identical one-edge means. Charge the exceptional supports unconditionally. No second union over weights is needed.

Apply [the product estimate (12)–(15)](../tickets/sim-limit-crossover/clips.md#provisional-labels-and-product-inputs) to the unselected $`h`$. Its hypotheses hold with pool size $`\Theta(N)`$ and logs taken at ambient length. The estimate uses no correctness premise. In detail, normalized read marks $`b_f`$ are one on transcript pivots. Residuals $`(1-b_f)\Delta_f U`$ are nonnegative. Their expected sum is $`O(1+C(q_i))`$ by integrating the unmarked full derivative and subtracting the signed marked sum. Along $`D_i`$ uniform zero insertions the likelihood ratio on the central window is at most two. The mean residual cost there is $`O(D_i(1+C(q_i))/N)`$. The charge proportional to initial $`h`$ has coefficient $`O(D_i L/(N\theta))=o(1)`$ for retention $`\theta=\Theta(1/L)`$, with negligible exceptional tails. Absorb it. With zero cap take empty marks. At depth three and positive cap pad with constant tests and use [restarted estimates (5)–(6)](../tickets/sim-limit-depth/restart.md#signed-and-unsigned-estimates), giving retention $`\Theta(L^{-2})`$, the same read tail and signed cost $`O(L^{5/2})`$. Averaging and multiplying by $`F+1\le N`$ proves (1).

## Sharpness conditional on supplied bands

Suppose all widths in the marginal law of $`(q_i,D_i)`$ are available at every start at one polynomial size bound. Allow fresh finite randomness conditional on each pair. For positive cap use [the bucket comparison](../tickets/sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover). Every middle word has signed advantage $`\Omega(D_i C(q_i)/N)`$. At full cap and depth three use [the deeper comparison](../tickets/sim-limit-depth/construction.md) with factor $`L^{5/2}`$. Both use position sampling on the whole word and the supplied clips, so the same construction applies to K3. At zero cap take one common central start and use a single clip of the allowed width. Its gap is one inside and zero elsewhere. Each type has nonnegative gaps throughout, and the minimum of an average dominates the average of minima, with the reverse for maxima. This attains (1) in order for any depth-two profile, and the depth-three bound for profiles supported on zero and full cap.

This leaves the cost of obtaining growing bands from ordinary size open. No assertion about redesign at fixed indivisible atom masses or about scattered gaps for general continuations follows. [Finite controls](gap_mass.py) check selection, translation and the one-edge averaging boundary. The proof depends on the cited candidates and awaits independent review. Priority open.
