# A conditional mean can expose the members of a pool

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [Lean](Pool.lean)

Take the [sparse fixtures](fixtures.md) with $`m\ge3`$ cells of $`q\ge2`$ options, $s=mq$, without conflicts. A uniform tied test $S$ selects all markers and one independent option per cell. A screen may discharge a fraction $`\delta`$ of these tests. Giving the choice of that fraction for free only strengthens the following necessary conditions.

## Comparison and pressure on the means

After seeing the **entire signed input**, allow $M$ distinct pooled states. State $j$ has one probability vector $`p^j`$ on rare options and one loss $`f_j(S)=1-u_j(S)+B_j(E(S))`$ with nonnegative internal pairs. Its singleton vector can be approximate. Require only

```math
       u_j(S)\le\sum_i p^j_i\,z(i,S)/h_i+\epsilon                    \qquad (1)
```

at the used tied tests. The left side is the singleton sum in the state. This includes exact mixtures of the conditional means after deletion. One need not have correct child pairs, conditional triples, or any underlying simultaneous choice of a law. The comparison uses the same state on the original selected labels, even when only **some** of the pool are hit. Removing additional selected labels from the singleton reading is harmless. A new cut-dependent split of the mean with no fixed vector satisfying (1) falls outside this test.

On each surviving test allow arbitrary nonnegative charges $`w_j(S)`$ with sum at most one and require only $`\sum_j w_j(S) f_j(S)\le\eta`$, with $`\eta=0`$ for exact comparison at a tie. Extra nonnegative terms can be ignored. By [the option estimate](fixtures.md#many-ties-involving-very-few-labels-per-group), with $`\tau=2^{-4s}+\epsilon`$,

```math
       f_j(S)\ge p^j(S)-\tau,\qquad
       \sum_{i\in S}R_i(S)\le \eta+\tau,\qquad
       R_i(S)=\sum_j w_j(S)p^j_i .                                 \qquad (2)
```

Thus even when the charges vary with the cut, exposure of hit options costs real slack. If every used state is safe and $`\eta=0`$, then every active state individually satisfies $`p^j(S)\le\tau`$. These deductions are covered by `hitCharge`, `exposure` and `zeroTerm` in [Pool.lean](Pool.lean).

## Three resource consequences

**One wide pool, no individual quotas.** Suppose pools with $`\max_i p_i^j\le1/b`$ carry at least $`\gamma\gt0`$ of the charge on a surviving test, with all other terms nonnegative. Some such pool must have $`p^j(S)\le\tau+\eta/\gamma`$. Assume this is below $1/(2s)$. At least half its mass is on options of weight at least $1/(2s)$, so its corresponding set $`D_j`$ has size at least $b/2$ and misses $S$ entirely. For any fixed set $D$ of options,

```math
          \Pr[D\cap S=\varnothing]=\prod_C(1-|D\cap C|/q)
                              \le\exp(-|D|/q).                     \qquad (3)
```

If every surviving test has such coverage, then $`M\ge(1-\delta)\exp(b/(2q))`$. The pool support and even the intended grouping may differ across the list. In particular a comparison using one roughly uniform pool over a constant fraction of all options needs exponentially many choices in $m$. A single pooled state cannot evade this by changing its scalar weight.

**Cover every missed member of a chosen group.** Fix any $g$ options $G$ after reading the input. Suppose that for each survivor $`R_i(S)\ge\nu\gt0`$ for every $`i\in G\setminus S`$. The natural charges $`h_i/s`$ permit $`\nu=1/(3ms)`$. Take $`D_j=\{i\in G:p_i^j\ge\nu/2\}`$. With individual safety, $`\eta=0`$ and $`\tau\lt\nu/2`$, the union of these sets for active states is exactly $`G\setminus S`$. Indeed each required option must occur at this threshold in at least one active state by the total charge bound, and a selected option cannot.

The same conclusion holds for the union over states of weight at least $`\nu/(2M)`$ if $`\eta+\tau\lt\nu^2/(4M)`$, even using only the aggregate bound in (2). A smaller weight accounts in total for less than or equal to $`\nu/2`$ per option across those states. The remaining contribution needs a threshold occurrence, which cannot hit by (2). This variant tolerates errors exponentially small in $s$ against any quasipolynomial list.

With at most $l$ active states per cut, some set of size at least $g/(4l)$ must avoid $S$ whenever at least $g/4$ options in $G$ are missed. That happens on at least a third of the tests since the mean number missed is $`g(1-1/q)\ge g/2`$ and the maximum is $g$. Thus

```math
      M\ \ge\ (1/3-\delta)\exp(g/(4lq)).
```

Without an active count cap, the expected size covered by a single eligible set is at most $`|D_j|\exp(-|D_j|/q)\le q/\mathrm e`$. Summing instead over survivors gives $`M\ge \mathrm e\,g(1-1/q-\delta)/q`$. For binary cells this last estimate improves to $`M\ge g(1-2\delta)`$ since $`t2^{-t}\le1/2`$ for every nonnegative integer $t$. A group covering many options can still be handled by charging many small states on the same cut. It does not then provide the intended one-state compression.

**Near the original exposure weights.** There is a separate rank barrier for accurate weights, even at large $q$. Suppose for all tied tests and $`i\in G`$,

```math
      \left|\frac{R_i(S)}{h_i/s}-\mathbf1[i\notin S]\right|
                     \le \xi\lt1/(2g).
```

In each cell choose a baseline option outside $G$ if possible. Keep the columns in $G$ other than baseline options, writing $`d\ge g(1-1/q)`$ for the number kept. Use the row with all baselines and rows with one baseline switched to a kept column. Subtract each switch row from the baseline. After scaling the columns as above the resulting square matrix differs from the identity entrywise by at most $`2\xi`$. It is nonsingular by the largest-coordinate test on a putative null vector. Yet its rank is at most $M$ by the factorization in (2). Thus $`M\ge d`$. Only these particular rows have to survive. Even exact weights with one deleted coordinate per full cell already require nearly all the individual dimensions.

## Scope

The cases above allow arbitrary charge selection and sharing of a state across all histories at the tested level. They count distinct fixed states, with no assumption on how costly their signs are to certify. They give no bound for an implicit operation representing exponentially many means with fewer inequalities. They also leave open different singleton evaluations, discarding nearly all exposure, or direct screens removing the tested choices. The genuine input is itself simply generated. It is the insistence on sharing a visible conditional mean on split cuts that faces this obstruction.
