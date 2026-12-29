# A full decision avoiding the extraction on many sweeps

**Countertest to the new lower argument.** The [pin inequality](pins.md) is useful only with a source of cheaply ordered links. Here is one circuit where no recutting at small side price can supply them on any of a whole catalogue of compensated sweeps. It also shows why (7) must count what enters the actual decision. The circuit makes no promise to reproduce another implementation's histories.

At each size take $`m=O(P/\ell)`$ installations of the [three large controls and small tasks](../l3-active-fraction/spread.md#a-hard-product-inside-the-controls). They can be different and overlap arbitrarily. Allow small tasks of size at most $`C_*\ell`$ permissions with $`C_*`$ fixed, including the chosen constants used in the lower test. Fix this catalogue before building the decision. An installation supplies a test of the following region of raw words.

* Require the fixed lists of the installation on its active part, leaving **all** task permissions free. Outside allow arbitrary padding retaining the all-zero stars. These requirements use prescribed ones and forbidden ones in the physical word. The source, unused active boundary incidences and all fixed relations are included. By [the core calculation](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means), positive or negative status there is exactly
```math
                  C_R\lor(C_L\land Q\land\bigwedge_i D_i).
```
* Require a positive carrier witness implying $Q$. One prescribed coherent row suffices. One can use the [linear matching witness](../l3-active-fraction/tiles.md#a-paid-predicate-on-each-cell) with independent changes along a fixed matching. Allow all supersets within the permissions. In particular the order and choices of the compensating prefix can change after the circuit. Exterior compensation for the simultaneous rank variant is also included.
* Require $`C_L`$ and $`C_R`$ at one specified permission weight each, or a constant number of choices by repeating the template. Test left success and right failure at those weights. Top and bottom are allowed, as are the modal weights of the two hard control laws. Choosing a modal weight loses at most a factor $`P+1`$ in each exceptional probability in [the filter argument](../l3-weak-guards/law.md#control-laws). This still permits choosing controls after seeing a polynomial slate of filters. It does not cover every possible weight.

The decision in this region is exactly the small-task conjunction. Allow **every** order of replacement, choice of fresh task, history and alternative failure there. The catalogue need not give tags or any identification to the circuit. The installation tests below identify covered inputs at their physical cost. This does not assert that the supplied catalogue contains all possible placements on Lift2.

## Computing the guards at one coarse rank

Each region has the form $`L_j=1,U_j=0`$ for positive signals of cost $`O(P^3)`$ per template. Put the lower requirements into a conjunction of the required bits and the violations at the top into an OR of the forbidden bits. Include the carrier witness in the conjunction. At each specified control weight require the lower threshold and include excess in the upper violations. Omission of one raw summand at the known weight gives the complementary rail on equality. Hence the positive two-rail simulation of the ordinary cubic [linear feasibility computation](../l3-projected-budget/budget.md#physical-circuit-cost) can require either control outcome in the conjunction. All omitted-bit tables taken separately fit the same price. Behavior of those rails at other weights is immaterial.

Let $W$ be total raw weight, $`w=\lfloor c\ell\rfloor`$ with a sufficiently small fixed $`c\gt0`$. Use, precisely as in [the lag match](../l3-active-fraction/bypasses.md#what-the-matching-decisions-have-to-do), all positive cuts of $`W+wD_i`$ for each small task. Indeed the local shift on $`O(C_*\ell)`$ permissions needs at most $`P^{1/2}`$ cleared subsets by taking $c$ sufficiently small. Append all other raw bits by counting. At $`\lfloor W/w\rfloor=r`$ the cut at $`(r+1)w`$ gives exactly $`D_i`$. With $`O(P^2)`$ per task including its raw counter and the positive clearance computation, the joint cost is $`O(P^3)`$ per installation. The exponent does not depend on the target saving.

Take all thresholds of the integer

```math
       Y=\lfloor W/w\rfloor+\sum_j (L_j+U_j)+R_0,\qquad
                         0\le Y\lt M=O(P/\ell).                         \qquad (10)
```

Use $`R_0=0`$ for a full source. For a residual source take the [reviewed regional index](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared), including all its positive threshold and response tables. The sum uses only positive counts. From exact flags for $Y$ get exact flags for all three summands by ANDing their lower cuts at all triples with the indicated sum. Each such triple passing must equal the three true values. From the middle count get the opposite of every individual guard bit by omitting it from the count, again with positive gates. This costs $`O(P^3)`$ in addition to the tables. Hence the flags for coverage $H$ and its complement, and a bit $J$ correct on covered inputs, require no further NOT. OR the successful small conjunctions gated by their own region flags. Every region that applies gives the actual physical answer there, even on overlaps. There is no promise excluding multiple active installations. Including all templates, regional computations and flags the price is $`O(P^4)`$.

## Suppress the late NOTs of an arbitrary fallback

Take a full source or residual source $G$ with $k$ NOTs, $`k\le\lceil\ell\rceil`$, and $s$ physical gates. Put $`a=\lceil\log_2 M\rceil`$. Feed just the first $`\min(k,a)`$ NOTs and their physical ancestor cones to the [interval simulation](../l3-residual-cost/interval.md) with the positive rank $Y$. This is the mechanism checked in [the residual review](../l3-review-residual/review.md). We use its permanent complements at the end of the prescribed rounds. Explicitly the padded word has $a$ digits. Each comparison reuses each already permanent gate and needs no more than one temporary copy of any later gate. The [copy count](../l3-residual-cost/price.md#gate-dependencies) is at most $`2\lceil\log_2(a+1)\rceil+2`$ temporary copies per binary gate. The proof uses only the unary comparisons of the supplied rank, and gives its exact flags as well as the true complements of the early NOTs. Retain the permanent wires for every later use.

Complete the remaining DAG once. At each remaining NOT of input $b$ replace the operation by $`\neg(\neg H\land b)`$, using the already recovered complement of $H$. On uncovered inputs the original evaluation is exact. On covered inputs every one of these actual NOT inputs is zero, regardless of what the inactive circuit would have done. Use $J$ under $H$, and the original output under its complement, with the usual $`F_-\lor(F_+\land G)`$ on the uncovered branch for a residual source. Thus both **full** closures are decided at

```math
  \max(a,k)+3\ \text{NOTs at most},\qquad
  (2\lceil\log_2(a+1)\rceil+3)s+O(P^4)\ \text{gates at most}.         \qquad (11)
```

The additive term includes the new masks, permanent lookups, guards and final combination. The same upper bound follows by counting only the binary gates through the retained prefix at the repeated price and the other gates once. There is no charge of one simulation per template. This preserves **every** prospective growing saving through the rival upper endpoint when $`s=o(P^8/L)`$, including from a residual source. It does not remove the price at saturation.

Here is a simpler alternative at a **single** installation with a full source. Compute the two polarities of $H$ from the two guard bits at two NOTs. In this case use only the total **small-task** permission count for the clipped computation, appending just the remaining small-task bits to each local shift. The resulting rank has $`O(P/\ell)`$ levels. List that selector's NOTs and the full source's NOTs separately in topological order, padding the shorter list with zero-input NOTs. At position $i$ take one physical NOT of the OR of the two candidate inputs gated by $H$ for the selector and by its complement for the original. Supply its output to both programs. All the original binary gates can still be used once. By induction the selected program receives its correct signs, whatever the other one's internal values. Select the output similarly. The number is at most $`\max(k,\ell-L+O(1))+2`$ NOTs at size $`s+O(P^3)`$. Now the **entire** NOT-input word is identical along every covered positive horizontal line since the small data are unchanged. This alternative does not require the interval simulation.

## Test the cheapest all-order decision at its actual price

Even the three extra NOTs in (11) are unnecessary for the [reviewed width-seven decision](../l3-review-windows/review.md#application-with-the-graph-fixed). Its monotone index $u$ has at most $`N_*=\lceil v/8400\rceil`$ levels, where $`P=16v`$. Given the exact index the remaining gates are positive. Use [coarse and fine selection](../l3-opposite-cuts/branches.md#one-physical-search-and-a-full-fallback). For a power of two $`t=\Theta(\ell)`$ with small enough fixed multiplier search first for $`Y+\lfloor u/t\rfloor`$. Recover both summands. For the second search use the positive thresholds given the first flags

```math
    (\neg H)\land\bigvee_j
       ([\lfloor u/t\rfloor=j]\land [u\ge jt+i])
                  \quad (1\le i\lt t).
```

The complement here is an available flag. On covered words this search always sees remainder zero. Otherwise it sees the true remainder. Use $J$ on coverage, and recover the original answer from the actual index elsewhere. In each search the exact selection flags need one shared NOT per level by binary bisection. The number of combined slots satisfies

```math
 t(M+\lceil N_*/t\rceil)\le N_*+t(M+1)
                \le v/8192\le 2^{\lceil\ell\rceil-17}
```

eventually by choosing the multiplier small enough. Rounding $t$ down to a power of two is harmless because its log is integral. This gives at most $`\lceil\ell\rceil-17`$ NOTs and $`O(P^6)`$ gates for both closures at every sufficiently large order. This is a control at the known price.

## Why the missing premise cannot be read off the grid

In (11) the actual first $`a+3`$ NOT inputs form an increasing **integer** on raw chains, with at most $`8\cdot 2^a=O(P/\ell)`$ possible values. Under coverage all remaining inputs to NOTs are zero. In the width-seven case the first search also has $`O(P/\ell)`$ levels and the second is frozen on coverage. Consequently in either circuit, along **any** nested sequence of covered words, the actual NOT-input word changes at most $`O(P/\ell)`$ times. This is simultaneous over templates, even when different ones apply at different times.

On the positive horizontal lines in [the pin test](pins.md#counting-all-surviving-centers) the number of centers with $`p(z)\gt p(x)`$ is therefore $`O(\lambda P/\ell)`$ per step. Each change spoils at most $`2\lambda`$ centers. Substitute this instead of $`2\lambda(2^k-1)`$ in (7), leaving the same two corner losses and any exceptional steps. Thus at $`\lambda=o(\ell)`$, including the midpoint lag, **no** choice of groups of total side budget $`o(P/\ell)`$ gives the desired certificates on a positive fraction of center-step pairs with nonvanishing probability. This includes choosing the groups after the draws by [the simultaneous version](pins.md#choosing-the-side-wires-after-the-successful-path). The exceptional bound there is exponential for each fixed fraction, so a polynomial union over these templates and polynomially many fixed sweep orders also works. The bound on horizontal changes itself needs no probabilistic qualification or fixed order. The stochastic conclusion still uses the sequential fresh laws.

The catalogue is part of the design. Moving to an installation outside every tested region, for example through a carrier without the stipulated witness, is a genuine remaining option. This calculation obstructs extraction from all arrangements and histories **inside the named regions**, including at the cheapest reviewed full price. It does not claim that a successful unrestricted extraction must have a canonical exposed guard, or that the hard product cannot be redesigned again.
