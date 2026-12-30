# A false tie from one selector field

**SPIN · transfer · author evidence.** A fixed finite penalty can preserve a whole box of scores, including every exposed face. If even one accessible state has a reading outside the target hull, no such penalty works on all signed fields. The sparse test below separates losing the face from losing the value. A test that prices just one bit from the original symmetric starting point would miss the failure.

## What the field observes

Fix a nonempty finite state set $S$, one vector $`v_s`$ per state and arbitrary finite internal costs $`c_s`$. Subtract the minimum cost once so that $`\min_s c_s=0`$. The price $w$ arrives last. The score returned is

```math
g(w)=\max_{s\in S}(w\cdot v_s-c_s).
```

The observed face is the convex hull of **all** winning $`v_s`$. Several states can give the same observation. This convention does not count multiplicities or permit an unrelated decoder. Put $`P_0=\mathrm{conv}\{v_s:c_s=0\}`$ and $`P_*=\mathrm{conv}\{v_s:s\in S\}`$. For a target polytope $P$ write $`h_P`$ for support and $`F_P`$ for its full maximizing face.

* All observed faces equal $`F_P(w)`$ for all real $w$ exactly when $`P_0=P_*=P`$. Indeed zero price forces $`P_0=P`$. If $`v_s`$ lies outside $P$, strict separation gives a direction $u$ with gap $`\gamma=u\cdot v_s-h_P(u)\gt0`$. Along $tu$ this state beats every observation inside $P$ by at least $`t\gamma-c_s`$ for large $t$. Conversely when the hulls agree, zero-cost states already attain the entire face in convex hull and positive costs lose strictly.
* Exact values on all real prices give the same condition. For fixed $u$ and sufficiently small $`t\gt0`$ only zero-cost states can win, so $`g(tu)/t=h_{P_0}(u)`$. At infinity the quotient tends to $`h_{P_*}(u)`$. Equal supports determine compact convex sets by separation. **Uniformly bounded absolute error** on all real prices is equivalent just to $`P_*=P`$, since $`0\le h_{P_*}-g\le\max_s c_s`$. A two-state interval with costs zero and one loses a zero-price tie despite this error guarantee.
* Suppose $`P_0=P`$ and $`\lVert w\rVert_\infty\le R`$. For every $`v_s`$ outside $P$, require
  $`c_s\gt R\min_{x\in P}\lVert v_s-x\rVert_1`$.
  This is necessary and sufficient for all observed faces on the closed box. Weak inequality suffices and is necessary for values. In fact the largest possible $`w\cdot v_s-h_P(w)`$ on the box is that right side. For $`R=1`$, having this maximum at most $`r\ge0`$ says precisely that $`v_s`$ satisfies all support inequalities of $`P+rB_1`$, with $`B_1`$ the closed unit ball in the sum norm. Use homogeneity and separation, then scale by $R$. Compactness attains the maximum. Equality creates a false tie unless another state already beats the target.

These are elementary support arguments. Infinite energy would remove a state from $S$. A cost chosen after seeing $w$, even as a function of its size, changes the quantifiers.

**Matching control.** For the two incident edges of a two-edge star, all matchings give the triangle with vertices $`00,10,01`$. On two free binary spins with these literal readings and a penalty $`M\gt0`$ on $11$, the exact value threshold is $`M\ge R`$. All faces require $`M\gt R`$. At $`(R,R)`$ and $`M=R\gt0`$ the forbidden corner ties both single edges. Hold the second field at $`M+1`$ and move the first through $M$ to see the failure with just one varying input. If instead the feasible states are the matchings themselves, the same edge readings work at every price. The latter has a hard exclusion.

## The sparse threshold and its asymmetric perturbation

Use [the sparse mask](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.md) and [the price proof through equation (2)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/count.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The primary deficit $`\delta=s-A`$ counts missing displayed row choices and bound disagreements. The state space here is the **mixed** sparse display, after the row conditions, with its actual products. For this comparison only, target the readings $`\pi`$ of the $`\delta=0`$ face. This is a soft exposure test on that display. Its states already have hard restrictions. It is not a model of independent boundary spins.

Recall the input. For $`n=t+m`$, $`t,m\ge2`$, there are $`N=4\lceil n(n-3)/4\rceil`$ copies and $`s=9N/2`$ rows. Write $`Y_i`$ for selector singles and $`Z_{ij}`$ here for their recorded pair entries. They are binary even off the face, where $`Z_{ij}`$ can differ from $`Y_iY_j`$. On the face the selected singles and pairs are exactly the correlation vectors. Put $`p=m^2+1`$. For each list of orders let $B$ be the historical secondary score, with bonus $p$ per selector, penalty $2p$ per selector pair, the payload square and the negative odd cross prices. All squares are expanded in the recorded coordinates.

The following three facts suffice. They come from the cited sparse argument, using the [supervisor's prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`.

1. On $`\delta=0`$, $`B\le p`$ with equality just at the $`t(m+1)`$ single-selector prefixes. In particular both first and second selectors occur separately. With at least two selected, one order's odd cross prices already cover the payload square, and $`p-p(u-1)^2\le0`$ for selector count $`u\ge2`$.
2. On any generator $`B\le p(1+\delta)`$. To see the key case, at most $`\delta`$ groups are spoiled by defects. With $g$ good selected and $a$ spoiled selected selectors the positive selector gain after good pair penalties is at most $`p(1+a-(g-1)^2)`$. The payload square contributes at most $`p-1`$. This suffices unless $`a=\delta`$ and $`g=1`$. Then all payloads are good and the good selected selector's odd prices cover their square.
3. Turn on the first two selectors alone, then switch their reading link from both exits to its pair. Just its bound source disagrees. The resulting state has $`\delta=1`$, $`B=2p`$ and $`(Y_1,Y_2,Z_{12})=(1,1,0)`$. Its projected point violates $`Y_1+Y_2-Z_{12}\le1`$, valid throughout the target.

Remove the constant primary offset and write the score as $`B-M\delta`$. At $`M=p`$ the switched state ties the valid winners. At $`M=p+1`$ every invalid state loses by at least $`\delta`$. Both observations are inherited. At this second setting a change to the price of $`Y_1`$ **alone** from the symmetric start never causes failure. Some valid winner already takes either bit value, so gains from that change cannot close the gap.

**Change just one boundary field after fixing an asymmetric baseline.** Keep $`M=p+1`$ and permanently add $`2Y_2`$. Now move only the coefficient of $`Y_1`$ from $p$ to $`p+a`$ with $`a\ge0`$. All other prices, costs, states and the projection are fixed. Subtract $p$ as well. The exact maxima are

```math
\begin{aligned}
\delta=0 &: \quad \max(2,a),\\[0pt]
\delta\ge1 &: \quad 1+a.
\end{aligned}
```

For the first line a double selection loses at least $p$ before bonuses and gains at most $`2+a`$. Either single-selector bonus is attainable in full. For the second line every invalid state gains at most $`2+a`$ against loss at least one, and the switched link attains equality. Thus $`0\le a\lt1`$ retains every target tie. **At $`a=1`$ the value is right and the face is wrong.** For every $`a\gt1`$ all winners are invalid. At $`a=2`$ even the tie between the two groups of valid prefixes is hidden. The excess stays one for $`a\ge2`$, consistent with identical individual bit ranges.

**Unbounded loss needs a different direction.** Return to $B$ and add $`\lambda(Y_1+Y_2-Z_{12})`$ for $`\lambda\ge0`$, keeping $`M=p+1`$. This is one combined field, affecting three raw coefficients. After subtracting $p$, the legal optimum is $`\lambda`$, and the illegal optimum is $`2\lambda-1`$ by the same gap and switched link. The error grows without bound. For any finite replacement $M$, the same state gives excess at least $`\lambda+p-M`$. This separates three issues often conflated in the sparse test.

The historical display has $`9N+1`$ coordinates with the single third-product sum. The modified field uses one representative bit and the combined field uses two and one existing reader. These perturbations need no new state or product. The price list has $`O(N)`$ entries, $`O(N\log(2N))`$ indexed bits for the small integral tests, plus the encoding of a variable integer bonus. All statements use one deterministic display per size, with no random choices. They charge no gates, scalar calls or lift inequalities. They say nothing about the cost of optimizing the display.

## Prior comparison and verification

* [Gu and Perales, v2, 17 July 2012, Theorem 3](https://arxiv.org/pdf/1204.1084v2#page=4) encode a binary function in the ground states of a square Ising system. A ground-state relation at the design price alone cannot exclude a state under future unbounded fields.
* [Choi, v1, 30 April 2008, Theorem 4.2](https://arxiv.org/pdf/0804.4884v1#page=9) gives one-to-one minimizers with prescribed distributed biases and strict ferromagnetic strengths depending on the target data for a minor embedding. The magnitude requirement matters even for ties.
* [De las Cuevas and Cubitt, v3, 14 June 2016, Definitions 3–4](https://arxiv.org/pdf/1406.5955v3#page=15) measure parameters and spins polynomially in the term count, target size and $`2^k`$ for locality $k$, with simulator strengths allowed to grow. [Reinhart, Engel and De les Coves, v3, 9 September 2026, Definition 35](https://arxiv.org/pdf/2407.13428v3#page=21) and [Theorem 68](https://arxiv.org/pdf/2407.13428v3#page=37) are the closest uniform comparison. Their polynomial runtime in target size and common graph for varying cutoff at fixed target still allow local interactions and energy shift to vary. The target itself is input. Neither requirement supplies a single fixed finite cost function before all fields. These published results are comparisons only.

The input from `sparse-count` is a prior author candidate. No dependence here on the proposed lift count, host realization, class multiplicities or the compilation preprints. [fields.py](fields.py) checks the historical source hashes and all $250000$ nonspare states per order at $`n=4`$, with all six spares strictly rewarded. The original `prices.py` also passed. Each order has six valid winners and two extra ties at $`M=5`$. At $`M=6`$ the new check covers eight bonuses and five combined fields per order. [Fields.lean](Fields.lean) proves the invalid upper estimate, the comparison at the threshold, the scalar ray argument given bounded deviations and the escape inequality. Each declaration reports only `propext`, `Classical.choice` and `Quot.sound`. The sparse dictionary, realization of the bounds, hull and tie arguments remain hand proofs. This is author verification. Priority is open.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/fixed-fields
python3 -B "$t/fields.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$t/Fields.lean")
```
