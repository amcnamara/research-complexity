# Reducing the cost enough to use an absolute gap

The [signed controller](control.md) used an $`O(P^6)`$ bound on a positive simulation at a fixed score. That bound works with a relative penalty on negative acceptance. Here is a different use of the same support charge. It permits the [unequal-cost receiver](https://github.com/amcnamara/research-complexity/blob/2b0c31bcc67911d01dc44a33ca699753f8fdcf50/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-mixed.md#one-sufficient-inequality) with **ordinary absolute difference**. The signed masks can still vary throughout each selected score.

Let $b=1+B$, where $`B=\sum_l b_l+\lfloor W/w\rfloor`$ is the score bound in the controller calculation. In that setting:

* The full signed network $G$ has an everywhere positive implementation correct at **one fixed score**, with $`O(P^5 b)`$ binary gates.
* There are $b$ positive upper bits and $b$ positive veto bits whose count difference equals $G$ on every input, at total joint price $`O(P^5 b^2)`$.
* For every pair of laws on the residual sides, let the network and $b$ depend on the laws with uniform size constants. It suffices to have

```math
              |\mu G-\nu G|\ge b/M . \qquad (1)
```

Here $M$ is a common integer parameter. This gives one full decision with $`\lceil\log_2(m_0+8M)\rceil`$ NOTs and $`o(P^8)`$ gates if $M=o(P)$. The same calculation applies on just the supplying subsequence if (1) holds only there. Other tests satisfying the supervisor's joint criterion can supply the remaining laws.

## Restrict a few arguments instead of computing large compensation lists

Let $`C\ell`$ bound the late local arity. Choose $`\delta\gt 0`$ sufficiently small in terms of $C$ and put $`l=\lfloor\delta\ell\rfloor\ge1`$. Call a late argument heavy at the actual controller value if its support size exceeds

```math
 D=\lfloor W/l\rfloor=O(1+\lfloor W/w\rfloor)=O(b).
```

At any one test with arguments $T$, the total support size, **including repetitions across different arguments**, is at most $W$ by summing [the capacity condition](control.md#select-signed-information-once) over the early indices. Thus strictly fewer than $l$ arguments can be heavy, since $`l(D+1)\gt W`$. The heavy flags and their opposite signs can be computed by counting the mask bits on both rails. No sign of an actual late answer is assumed.

For every argument compute only the first $D+1$ compensation thresholds, stopping earlier at $n+1$ for a bank of length $n$. At a light argument the entire nonzero part is present, since the number of masked ones plus one less the argument is at most $D+1$. The $O(P)$ arguments now take $`O(P^5 b)`$ gates together. Indeed there are at most $D+1$ copies per argument of a signed gate circuit of size $`O(P^4)`$ with positive literal substitutions. The omitted-bit thresholds still fit $`O(P^4)`$ altogether. The actual earlier answers and the positive bridge producing all $`y_j`$ are computed as in the signed controller construction.

For each local $g$ enumerate subsets $`J\subseteq T`$ of size below $l$ and assignments $`\alpha\in\{0,1\}^J`$. Gate each branch by the test that the heavy subset is exactly $J$, using the control rails. In that branch:

1. Clip the cofactor $`g(\alpha,y_{T\setminus J})`$ with only the remaining arguments live. The local monotonicity assumption at fixed control applies to this cofactor. Append truncated compensations only for these light arguments. Recompute unused capacity by subtracting their incidences alone, so the offset in the cut is $`|T\setminus J|`$. Use the same weighted data rank as before.
2. Require each heavy input with $`\alpha_j=1`$ to have $`y_j=1`$. OR these gated answers over the branches. The true heavy assignment is available. Every passing guess is coordinatewise below it, so monotonicity guarantees exactness. A guess of zero never needs the negative literal of a heavy input.

At a fixed true score all guards are accurate. Elsewhere the positive circuit can be arbitrary. Choose $`\delta`$ so small that eventually the branch count per test satisfies

```math
 \sum_{i\lt l}2^i\binom{\lceil C\ell\rceil}{i}
 \le (2e\lceil C\ell\rceil/l)^l\le P^{1/2}.
```

This uses the binomial bound through $l$ with $`l\lt \lceil C\ell\rceil/2`$. Choose the clipping constant separately as in [the two-layer calculation](padding.md#convert-two-layers). The full cost per branch is $`O(P^2\ell^2)`$ using quadratic counting on $`O(P\ell)`$ wires, including any zero slots above a light compensation's true length. The local clipped circuit costs $`o(P^2)`$ and the support-count tables cost $`O(P\ell^2)`$ per branch. The $`O(P^2)`$ late tests therefore cost $`O(P^{9/2}\ell^2)=o(P^5)`$ beyond the shared tables and DAGs. Earlier clipping with the full weighted padding costs $`O(P^4\ell^2)`$. Controller, preprocessing and bridge each fit $`O(P^4)`$. This proves the first bound, with a fixed exponent throughout.

## Make one trial

For every $`0\le s\lt b`$ take the positive simulation $`\widehat G_s`$ and use the two positive bits

```math
 V_s=[S\ge s+1],\qquad U_s=V_s\lor([S\ge s]\land\widehat G_s).
```

Their difference is zero at all other scores. Adding the $b$ differences gives $G$ identically. This costs $`O(P^5 b^2)`$ even with no sharing between scores. If necessary swap the two sets of bits and add the fixed constant one to represent the opposite answer. This orientation is chosen before the input.

In the supervisor's notation use $h=b$, $`A=O(P^5)`$, so the second-moment penalty vanishes. Condition (1) forces $`b\le M`$ and supplies the criterion for every coupling with these marginals. The [mixed receiver, (2)](https://github.com/amcnamara/research-complexity/blob/2b0c31bcc67911d01dc44a33ca699753f8fdcf50/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-mixed.md#one-sufficient-inequality) costs

```math
 512 A P M^2+O(P^2 M^4+P^{7/2}+(m_0+M)^2).
```

The positive bits and signed counts here are a description of the trial. Only the final receiver has physical NOTs. Both regional outputs are included there. Thus $`M=O(P/\sqrt\ell)`$ suffices for the midpoint and $`M=O(P/\ell)`$ for the endpoint. For $M=o(P)$ the guaranteed saving is $`\log_2(P/(P/\ell+M))-O(1)`$. With a general fixed joint trial price $`O(P^a b^2)`$ this argument fits every fixed degree above $`\max(a+3,6)`$ at $M=O(P)$. No choice of degree depends on a desired saving. For the [switched installation](control.md#a-law-that-defeats-global-positive-coverage) the signed classifier has gap one for laws supported on the covered positives against arbitrary residual negatives. The missing input is (1), or another admissible trial, for arbitrary laws.

The added argument is the reduced price in the presence of large switched supports. Monotone cofactoring, the signed count representation and the mixed receiver use earlier ideas. [Heavy.lean](Heavy.lean) checks the heavy-count bound, cofactor identity and sum of bin hits. The first and third use `propext`, `Classical.choice` and `Quot.sound`. The second uses no axioms. Run it as in [the reproduction instructions](checks.md#reproduction) with `file=Heavy`. Running [heavy.py](heavy.py) with `python3 -B` checked 367,160 truncations, 44,398 monotone cofactors and 18,434 bin totals. This is candidate evidence without an independent review.
