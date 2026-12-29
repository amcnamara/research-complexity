# How many veto levels can carry the hits?

**GUARD · reuse · candidate.** Use [one pair of residual laws on the fixed graph](installation.md) and the [adaptive estimate](probes.md). Keep both full closures, all three lower premises and the physical gate price. Let $`a\ge8`$ be fixed. Strengthen the two fresh-system errors to $`\varepsilon=P^{-4a-20}`$. This is only a change of the constant in their logarithmic size. In the [single-piece proof](../l3-independent-bins/crossings.md#why-both-drops-are-necessary), sampling and thresholding costs $`O(P^{a+1}/\varepsilon^2+P^2/\varepsilon^4)`$. Take the monotone exclusion above $`P^{20a+120}`$ by increasing that constant. The two lengths remain $`h=\Theta_a(P/\ell)`$.

## Statement

Choose the whole bank of positive pairs $`B_t\le A_t`$ **after both laws**. Write $`D_t=A_t-B_t`$ and $`G=\sum_t B_t`$. For any set $S$ of $`b\ge1`$ integers define

```math
 \alpha=\mu\{G\in S,\ \exists t\ D_t=1\},
 \qquad \eta=\sum_t\nu D_t.
```

Allow arbitrary common producers with total cost at most $`P^a`$. The upper estimates even allow any number of repeated outputs without charging the last aggregation. There are at most $`N=(P^a+P+2)^2`$ distinct ordered source pairs. For individual computations the proof only needs at most $N$ distinct pairs with each acceptance costing at most $`P^a`$. Errors count with repetitions before masking. At an actual selection the gates computing the threshold are charged.

Fix any integer stride $`\Delta\ge1`$. On the experiment with successful sweeps let $`u_p`$ be the full word with the first $p$ packets installed, with $`0\le p\le n`$. Define

```math
 H_t(p)={\bf1}_{p+\Delta\le n}\,
             A_t(u_p)(1-B_t(u_{p+\Delta})). \qquad (6)
```

This is exactly the event of an individual hit at **both** prefixes. Prefixes only add permissions. Use the [response condition](probes.md#response-condition) at budget $`c_dm`$ on (6), for each distinct pair. It suffices to describe the union in each part of a partition of the distinct pairs, or even only these events intersected with $`G(u_p)\in S`$. All parameters, including the partition, may depend on the laws. The condition is silent on the complexity of isolated hits that have disappeared by the later prefix. It places no bound on the number of minimal permitted cells of any veto, the largest veto count used, the number of candidates that see the same input or the precision of learned threshold weights.

Then for $`\eta\le\alpha/4`$ the sharp order is

```math
       \sup \frac{\alpha}{b}
       =\Theta_{a,\beta,\sigma,d}\left(\frac{\min(\Delta,\ell)}{P}\right).
       \qquad (7)
```

In the supremum a bank and its $S$ may be chosen anew for each $\Delta$. The law is the same for all strides. Matching banks have zero individual hit probability on **all** $V$ and cost below $`P^6`$ including selection. There are examples with $`\alpha=1`$ and examples with $`b=1`$ using just the highest possible count for a hit. Without the response hypothesis the answer on these same laws is $`\Theta_a(\ell/P)`$.

For any bank the level $`q\in S`$ with most union hits gives the positive pair $`[\sum_t A_t\ge q+1],[G\ge q+1]`$. Each union hit there gives a selected hit. Every selected hit anywhere requires an individual hit. The selected relative margin is at least $`\alpha/b-2\eta`$ by this reasoning alone. **To get the stronger $`\alpha/(2b)`$**, sum the margins over $`q\in S`$ first. At a negative word the number of levels hit is at most $`\sum_t D_t`$. Thus some margin is at least $`(\alpha-2\eta)/b`$. The maximizing level need not maximize positive coverage.

## Two different charges

Put $`\tau=P^{-a-12}`$. For large $P$ we have $`N\max(\varepsilon,P^{-3a-15})\le\tau`$. Both estimates allow the bank to select very high levels.

**Along the increasing packet sequence.** Let $M$ be the probability under $\mu$ of covered draws with no persistent witness certified by the allotted response budget, but with at least one persistent hit. Here a certificate means an affirmative execution computing the event correctly, with the computation allowed to run longer elsewhere. Use one description per part, stopped with zero if over budget. By (4) the mass of all certified positive draws is at most $`\sum_t\nu_R D_t+\tau\le2\eta+\tau`$. This uses only the initial hit at a negative draw and the partition property. It needs no fast description on negative inputs beyond the truncation.

Every remaining covered draw without a persistent hit is in the terminal strip $`p+\Delta\gt n`$ or has $`G(u_{p+\Delta})\gt G(u_p)`$. Indeed the acceptance of any hitting candidate stays on, so its veto must turn on. For a fixed sequence and a fixed level, take the first such position. A second one at distance at least $\Delta$ is impossible by monotonicity of $G$, including when the first is terminal. Thus there are at most $`b\Delta`$ such positions. The uniform prefix is independent of the route sign. This proves

```math
          \alpha\le 2\eta+\tau+M+\frac{b\Delta}{n+1}. \qquad (8)
```

In the stated class $`M=0`$. More generally any bank with $`\alpha/b\gg\Delta/P`$ in the sense of a diverging ratio, and with the stated error budget, requires expensive affirmative executions on at least $`(1/2-o(1))\alpha`$ mass. This also applies to one description of the entire persistent union.

**On the decreasing grid.** No response condition is used here. On each positive grid consider for each pair its hits with the veto zero on **both** preceding neighbors. Their mass is at most $`\nu_iD_t+\varepsilon`$ separately for $`i=1,2`$. Indeed discard the condition for the other neighbor. At a preceding non-veto the fresh substitution can never veto and the directed test bound applies to $`A_t`$ with the exterior fixed. Average the two bounds and sum over distinct pairs. The union costs at most $`2\eta+\tau`$ since $`\nu=(2\nu_R+\nu_1+\nu_2)/4`$. Every other covered hit has a strict drop of $G$ from at least one preceding neighbor. For a row or column there are at most $b$ drops ending in $S$. This proves

```math
                \alpha\le 2\eta+\tau+2b/h. \qquad (9)
```

Absorb $`2\eta\le\alpha/2`$ in the two bounds. This proves the upper estimates. It also explains why the factor of two on errors suffices even with three different failure laws. The estimates use the same error budget separately.

## Banks realizing the bounds

Use the [equalized scores and local successes](installation.md#a-physical-escape-from-hiding-the-routes). Choose the common step $`D_*=K w_0`$ for a fixed positive integer $K$ large enough, by repeating the markers as needed. Write $`W_1,W_2`$ for the scores of the two sweeps, $`W=W_1+W_2`$. Let $J$ count sites having **some** allowed tag pair $11$ at a factor transition. Compute the per-site OR over all corresponding ports. On the experiment $`J(u_p)=p`$. Use the unary cuts at multiples of $\Delta$ to count $`\lfloor J/\Delta\rfloor`$ positively. These definitions are also positive on the full cube.

**Cover every draw.** Use

```math
           W'=W+w_0\lfloor J/\Delta\rfloor.
```

For each possible nonnegative bin number $r$ set the veto to the overflow $`[W'\ge (r+1)w_0]`$. OR it with the conjunction of $`[W'\ge r w_0]`$, the pins, the shared positive path computation and the successes of the swept systems clipped to this bin. On arbitrary words with a hit, each clipped success is exact. For each local count omit its own raw contribution from the outside sum, keeping all markers and packet cuts. Thus there is a successful subinstallation below the word. The hit is sound against the full negative closure.

Exactly one bin hits at each positive draw, with $`G=\lfloor W'/w_0\rfloor`$. Increasing $p$ by $\Delta$ increases this number by exactly one on either sign, so (6) is identically zero. Taking all bin numbers gives $`\alpha=1`$ with $`b=O(P/\ell+P/\Delta)`$. The repeated count length is $`O(P\ell)`$. Each omitted table costs $`O(P^2\ell^2)`$. All local cuts and tests at one bin cost $`O_a(P^3\ell^2)`$ by the same local clipping bound. There are $`O_a(P)`$ bins. The positive count tables, state reachability across all routes, marker gates, the bins and any final threshold together cost $`O_a(P^4\ell^2)\lt P^6`$ eventually.

**Hit only at the top, or only at zero.** Put

```math
 U_1=\lfloor W_1/w_0\rfloor+\lfloor J/\Delta\rfloor,\qquad
 U_2=\lfloor W_2/w_0\rfloor .
```

Let $`u,v`$ be the two initial sweep bin numbers before packets, at grid index zero. Set $`q=\lfloor n/\Delta\rfloor`$, $`z=\lfloor q/2\rfloor`$. Use the $h$ distinct targets

```math
         (u-Ki+z,\ v-K(h+1-i)),\qquad 1\le i\le h. \qquad (10)
```

Each is reached when the indices sum to $`h+1`$ and the packet bin is $z$. They form an antichain in the componentwise order. For each target use the two lower cuts, the two overflows and the local tests as above, now clipping within each partial score. Take the OR of overflows for the veto. At any target exactly its own veto is off. Every hit requires its own exact target, and on a positive draw reaching that target the candidate hits. Consequently every union hit has $`G=h-1`$. This is a genuine AND selection at $h$, with **all** $h$ candidates contributing. At a fixed packet prefix each veto permits at most one quadrant of grid cells.

Alternatively AND each veto with both its lower cuts as in [the three-minimal-cell construction](../l3-independent-bins/pooling.md#constructions-and-the-third-minimal-cell). In the acceptance OR the modified veto with the same guarded success. Each individual hit event is unchanged. At any target all vetoes are now off. A permitted set is a quadrant together with at most two strips on every fixed-prefix grid. This gives the same union by OR at level zero. For both choices (6) is empty since $`U_1`$ increases by one with the stride. Both obey the same gate bound as the preceding construction.

For the mass, if $`q=0`$, the diagonal gives $`1/h`$. Otherwise $`z\le q-1`$. For $`s=0,\ldots,\min(\lfloor h/2\rfloor,\lfloor(q-1-z)/K\rfloor)`$, take index sum $`h+1+s`$ and packet bin $`z+Ks`$. Every such draw reaches one target by its second coordinate. Each sum has at least $`h/2`$ cells, and each indicated bin has $\Delta$ positions. The number of sums is $`\Omega_K(\min(h,q))`$. This gives $`\Omega_K(\min(1/h,\Delta/(n+1)))`$ mass for $`b=1`$. Together with (8) and (9) this proves (7) even with either extreme count prescribed as above.

**Removing the response condition.** The [unmodified witness](installation.md#a-physical-escape-from-hiding-the-routes) ignores $J$, persists on nearly the entire packet sequence at small strides and has $`\alpha/b=1/h`$. Its hit requires the hidden sign on the target cells. The [adaptive estimate](probes.md#estimate) therefore rules out the response condition for it at $`\Delta=o(n)`$. The same is true of the AND and OR versions using (10) with the packet term omitted and $`z=0`$. A bound merely on the number of cells, the aggregation rule, the use of shared signals or the amount of packet entropy cannot imply the new hypothesis. This proves the unrestricted order on these laws and exhibits the first failed premise in extending the argument.

## A single physical decision

Use the [word comparisons](../l3-independent-bins/decisions.md#from-simultaneous-changes-to-a-strict-grid-of-actual-words) at `c80a2355b02ae48f859d9c97c5b211158f274afb`. For an exact decision $C$ at price $`P^a`$ read its actual $k$ NOT inputs as a binary integer $T$ in topological order. For $`0\le t\lt 2^k`$ use

```math
            A_t=[2T+C\ge2t+1],\qquad B_t=[T\gt t].
```

Each comparison separately costs at most $`P^a`$ by the backward fold replacing NOTs. This implies monotonicity of $T$. Take $`k\le2\ell`$, since larger counts already exceed the target. With $`b=2^k`$ the bank has $`\alpha=1,\eta=0`$, and uses at most $`P^2`$ distinct pairs. Under the response condition, (8) and (9) give

```math
           k\ge\ell-\log_2\min(\Delta,\ell)-O_a(1). \qquad (11)
```

Here and below constants may also depend on the fixed route parameters. A single description for the union suffices. That union is acceptance with **unchanged actual word** over the stride. At $`\Delta=O(\sqrt\ell)`$ this reaches $`\ell-L/2-O(1)`$. A bounded stride reaches $`\ell-O(1)`$. More generally $`\Delta=o(\ell)`$ gives a diverging gain $`\log_2(\ell/\Delta)-O(1)`$ over the inherited lower comparison on this class, even along a subsequence where the hypothesis holds. This includes the literal $`P^8`$ degree. For any other fixed polynomial price take $a$ at least that degree and at least eight. The laws then stay fixed as the stride varies.

A version allows small changes of the actual word. For $`1\le r\le 2^k`$ impose the response condition instead on

```math
 {\bf1}_{p+\Delta\le n}\, C(u_p)
           [T(u_{p+\Delta})-T(u_p)\lt r].
```

Its probability is zero under $`\nu_R`$ and hence at most $`P^{-3a-15}`$ under $\mu$. On every positive line the sum of all stride increments is at most $`\Delta(2^k-1)`$ by telescoping separately in residue classes. Consequently

```math
       \Delta(2^k-1)\ge
        r(n+1-\Delta-(n+1)P^{-3a-15})
        \qquad (1\le\Delta\le n).
```

Thus for $`\Delta\le n/2`$ the lower estimate $`\ell+\log_2(r/\Delta)-O(1)`$ is available under this alternative condition. Neither argument assumes an observer boundary inside the circuit.

A full decision with $`\ell+O(1)`$ actual NOTs fits the first condition. Use the [raw-weight selector and two-rail elimination](../l3-independent-bins/decisions.md#what-escapes-the-restrictions) without any extra markers, of cost $`O(P^3)`$. Its actual word is the raw count and increases by eight per packet, so persistence is empty. Conversely selecting the bins of $`W'`$ in a single binary tree uses $`\ell-\log_2\min(\Delta,\ell)+O_a(1)`$ NOTs and the already priced positive gates. At each level OR the active right children, invert once and gate the left children with the result. The active leaf gives the bin, with that binary index as the actual word. Select its guarded test. This latter decision is exact on the two laws, and sound on $V$. It has no completeness guarantee for general $U$.

[Persistence.lean](Persistence.lean) checks the hit identity, strict count rise, all-level bound including the terminal strip, absorption of errors, bin shift, row doubling and a real Cauchy–Schwarz step. [persistence.py](persistence.py) tests 55,986 threshold choices, 28,017 monotone lines with strides, 247,884 target cells with both extreme selections, 4,096 adaptive truncations and 5,456 cube rows. The remaining arguments, including complex averaging, formula approximation, placements and circuit prices, are by hand.
