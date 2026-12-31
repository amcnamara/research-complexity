# Why a fixed layout costs an energy test one unit per payload step

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author proof.** For the [brief](../../../../SPRINT.md) fix the physical layout, including which bits form each register and their weights. Allow **all** ordinary cumulative prices at once with all masks, orders, histories, legal scales and choices of bit complements fixed within each experiment. Keep all words, even losers, all negative columns, all translations and all crosses. There is one common segment addition of cost $`O(tn)`$ chosen before $Q$ with the following property. Write $J$ for the resulting joined table and $`S^0`$ for the negative table on the old $Q$ at those same prices on all its vertices. In the notation of [the trace result](trace.md) at `b1427444fb9277f06d021c32022bab57fef52a52` and [the weighted estimate](joined.md) at `185dcf8adf9a6f0bfcd20efc9ff771c25b8981f3`,

```math
 E(J)\le E(S^0)+O(tm),\qquad
 \tau_+(J)\le\tau_+(S^0)+O(tm).                                     \qquad (15)
```

The additions for (15) work for every finite list simultaneously. Even the best probability law on all entries cannot improve on the old negative score by more than $`O(tm)`$. Conversely on a full tree including ordinary masks, $`E(J)\ge tm`$ on **every** pair of bodies. Thus for a point as old $Q$ the order in (15) is sharp on the full family. This concerns weighted lower certificates. It gives no such upper bound for exact nonnegative rank or physical cost.

## A lower control on the whole table

Choose a path with nonempty masks and no complements. Fix the same terminal optimizer of the negative body throughout. At payload step $p$ of stage $h$, choose a data word with one hit on the current mask. Set all earlier registers to their counts and the current register to zero. Put the first $`p-1`$ payload bits in this stage's order to one and the current bit to zero. Later bits and later registers can be zero. This word wins every earlier target reading, including every earlier close. Indeed at a matched count both values of any payload win. At the current count difference one, the earlier ones win and the current zero loses exactly one. Therefore the actual translated column has a strictly positive diagonal and wins all earlier cumulative prices. This is a triangular list of length $tm$, giving reciprocal energy $tm$ by uniform mass.

After fixing a preimage of each column, choose any retained multiplier payment of at least $`1/(2b')`$ on each unit diagonal for positive width $`b'`$. The zero crosses prevent the same physical row from paying twice. This uses direct positive readings. No switch or interval theorem is needed.

## The active pair directions

Let $`B=2^{r-1}\ge2`$. Use the pair coordinate units of the original Boolean display. In each stage use its highest bit $k$ and second highest bit $j$. Add to both bodies the sum $Z$ of the segments $`[0,Mg]`$ with these directions for each stage,

```math
 g=E_{ki}\pm E_{kj}/B\quad(i\text{ a data bit}),\qquad
 g=E_{ki}\quad(i\text{ another bit of this register}).
```

There are $`L=t(2d+r-1)`$ segments. The final two physical lists cost at most $`a+b+4L`$ by product lifts, and all-price correctness is preserved. Arbitrary real coefficients, free equations, unbounded fibers and replacements are allowed. Work first on endpoint columns. On an elementary reading write the signed data count minus the register as $z$. For a payload use the affine form $`f=z-\widetilde y`$ and gap $`f(f+1)/2`$, where the tilde allows a complement. For a close use $`f=z`$ and gap $`f^2`$. Let $`v_i`$ be the signed coefficient of bit $i$ in $f$, and $`\rho=1`$ for a payload and $`\rho=2`$ for a close. The pair coefficient at $`ki`$ is $`\rho v_k v_i`$. Thus

* data directions have prices $`\rho v_k(v_i\pm v_j/B)`$ with $`v_i\in\{-1,0,1\}`$ and $`|v_j|=B/2`$,
* register directions have prices $`\rho v_k v_i`$ with $`|v_i|\ge1`$.

The signs at this stage are fixed throughout its payloads and close. Every other stage vanishes on these directions. This verifies additivity of the elementary gaps on $Z$, as well as their common minima on the target obtained by matching the registers. It would be wrong to use the same paired thresholds on payload bits. The term $`v_i`$ there can change from zero to a signed unit at a later payload, reversing one of the two signs. This is why we keep the payload label.

Record one row label consisting of the stage, the sign of $`v_k`$ and either the close or the payload bit with its complement flag. At a column, infer a price sign from each endpoint, negative for endpoint one and positive for zero. If these are all the minimizing choices of the row, dividing the signs by the pivot sign recovers all other register signs. For each data bit the two adjusted signs agree exactly for an included bit, with common sign its coefficient. This determines the mask, its complements where used and the entire integer affine form $f$, including its constant. For instance a register bit with positive coefficient is complemented and contributes minus its weight to the constant. Unused data complements have no effect. Inconsistent endpoint codes may be interpreted as zero predicted loss. Hence the word and the fixed column code determine the elementary target loss for each label at **every minimizing endpoint**. On a negative tag return zero. Any mistake requires a wrong endpoint and costs at least $`MB/2`$ in the segment loss.

## Both upper bounds

Use $`W=(4B+1)^2`$ as an upper bound for elementary target losses since $`d\lt2B`$ and the register is below $`2B`$. There are $`N=2^L(1+2^n)`$ generating columns for the new part, including the negative tag. Take

```math
 \delta=1/(2N),\qquad M\ge 2W/(B\delta).
```

One such real scale suffices before choosing $Q$. Let $S$ be the new segment loss, $H$ the true target loss, and $`\widehat H`$ the predicted target loss clipped to $`[0,W]`$ per elementary reading and combined with the true cumulative coefficients. The pointwise estimate just proved sums to $`|H-\widehat H|\le\delta S`$ even for cumulative prices chosen after seeing the scale. The exact table $S$ is a sum of at most $`2L`$ nonnegative products. The prediction uses at most $`2t(2m+1)`$ products, one per row label, with total cumulative weight of that label as row factor. These factors share the same column data across all prices.

Apply [the small residual argument (8)](joined.md) to $`S+\widehat H`$ on this generating list, before taking any product with old columns. This gives

```math
               E(S+H)\le\tau_+(S+H)\le 2L+2t(2m+1)+1.
```

For each actual column fix one decomposition into the old negative point and the new part, and use convex combinations of the generators independently of the row. Both tests are monotone under these column maps. The old negative loss has score at most its own vertex score for each test. Subadditivity separately for the two tests proves (15). In particular this proof preserves all original witnesses and permits any replacement lifts, since no choice of original positive payments was needed in the upper bounds. Additional prior pin prices preserving every active assignment vanish on the displayed pair directions by alternating differences. Their target losses require a separate score as in [the pooled estimate](joined.md), with the exception for (2) and (3) when each eligible diagonal wins its own pin.

A fixed layout still permits all paths together. Compare [JOINT's path estimate](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`, which gives a low **exact** rank for a smaller selection of rows, and [the all-layout estimate](joined.md), which pays for ranking unknown register positions. Here the residual may require one additional product per generating column with tiny weight. Nothing in (15) counts those products as one physical inequality.

[Exact checks](layout.py) test 55,296 combinations of signed data and register coefficients with endpoints on a three-bit register, and a 28-step triangular control. The [formal residual and energy checks](Atoms.lean) cover the general scalar and product inequalities already used in the pooled estimate. The geometry, signs, additivity and application are hand proofs. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/layout.py"
node graph/github_math.cjs "$d/layout.md"
```
