# What common subtraction can recover from a given lift

**Candidate for the slack obligation.** Even if all ordered ties coexist, a table can require an arbitrarily large mean remainder after optimizing every column on its actual rows. A second lift of **the same two projected polytopes**, with exactly the same inequality count, removes the entire added contribution. The counterexample at counting width is relative to the existence of any full table at that width.

## Statement

Use the [balanced fractional assignment family (1)–(2)](cone.md) at side $s$, fixed contrast $0\lt\delta\le1/128$, penalty $P\gt s^2(1+\delta)$ and $D=3s(3s+1)/2$. Start with any polynomial-width table, of width $r$ after discarding zero products, with addition $Q_0$ of lift size $b_0$. Fix $B$ at least $P$ and twice the supremum of the old entries. For **each** $K\ge8s$ the [construction](construction.md) gives an addition $Q_0+64KB H$, with $G=O(r+s^2)$ binary maxima defining the extra support.

* The addition costs at most $b_0+2G$ inequalities. The [two positive lifts (18)–(20)](lifts.md) each use exactly $2D+2r+2G$ inequalities in the direct model. Equations are free. Count both systems when both are charged. Each table pays for all losing translations and uses one column per visible sum. Neither the coefficient size nor the magnitude of an addition is capped.
* In the product lift a choice of optimal price multipliers allows simultaneous subtraction at one fixed translation, leaving at most $B/2$ on average, independent of $K$.
* In the coupled lift, choose **any** optimal price multipliers and any linear observation of the original price of rank at most $cs^2$ for sufficiently small fixed $c$. On the corresponding [single fiber (20)–(25)](../overlapping-columns/fiber.md), use the [law of (12)](obstruction.md) with block side $b=\Theta(s)$, $T\ge s/2$ tested selectors and $p=Tb$. For every finite label satisfying
```math
         \mathcal H(\Gamma\mid A)+\mathcal H(\Gamma\mid X)\le p/2048
```
in bits, the **minimum** mean common remainder is at least $Kb/4096$. Here $A$ denotes the independent subset symbols and $X$ the sign-indexed matrix. In particular this covers $\mathcal H(\Gamma\mid A)\le c_0 b^2$ for sufficiently small $c_0$ and $\mathcal H(\Gamma\mid X)=o(s/\log^4 s)$. It allows new simultaneous nonnegative columns, class-dependent translations, and even $\lfloor p/256\rfloor$ additional functions in each class. Equation [(14)](obstruction.md) also treats a separate signed shift for each selector and omission, testing any strict majority of the subsets and charging the positive part.

The order is important. The added support and lifts are fixed **before** the observation, and the experiment lies at one observation value. The conclusion concerns that experiment, without asserting a lower bound for every probability law on every fiber.

## Why the difference persists

[The cone dual (3)](cone.md) computes the precise optimization after [(27)](../minimizing-completions/means.md). Already on [four prices](segment.md) the optimum at every translation of a scaled segment is one quarter of its scale. The many-variable example pairs two rows whose difference recovers the old row. The common part is large whenever a specified [binary reading](readings.md) takes one value. Both complementary readings occur as terminal slacks. Within classes of substantial total probability, few readings are biased and many subset coordinates still vary with the matrix fixed. A signed functional detects a change in one such coordinate while vanishing on the exceptional functions. The large common parts keep both dual tests nonnegative on the other rows. [The proof of (14)](obstruction.md) thus works even if the subtracted payment itself need not have nonnegative coefficients. [Complementary slackness](lifts.md) forces the required terminal slacks through all degeneracies of the coupled lift.

The [spare selector variant](construction.md#coexistence-with-all-ordered-tied-completions) carries this through retained minimizing completions with plain embeddings. At larger side $n$ and $s=\lfloor n/2\rfloor$, first charge $5n^2+2$ reset products and two legal bounds. Use the resulting width, bound and ambient dimension in the comparison above. The support is constant on each legal segment. Every point minimizes, the retained part still has exact coverage and every ordered tie remains available. The estimate is uniform in the choice of retained minimizers. The two transfer products, if used, fit the allowance in (14).

## Consequence for width

There is an unconditional starting example with no addition and width at most $2s^3+3s^2+2$. Use [the two endpoint products per edge (22)](../minimizing-completions/redesign.md) for each sole selector, and [the remaining products (13)](../minimizing-completions/transfer.md) for every other selector count. Both references are at `9c39c51734b482e5356a60784e8af08e22c50a91`. This gives an actual cubic example. If a full table exists at $O(D\log D)$, the transformation preserves that order, including the addition whenever its lift is also in budget. Thus a universal $o(s/\log^7 s)$ estimate on the actual rows of **every** counting-cost table would itself exclude a full table at that cost.

[Equations (21)–(24)](changes.md) give a more precise restriction. Keeping the old rows, for $K/s\to\infty$ it takes $\Theta(s^2)$ additional functions to cap the remainder at $O(s^2)$ in the class optimization. The upper construction uses $4s^2+1$ functions. This cap is much larger than the requested small remainder. With fewer than the stated allowance, a successful change of rows must also escape the bound on relative signed coefficients in (21) on classes of nonvanishing mass.

**Decision.** An estimate based on ordered ties alone must allow replacement of the lift or impose an additional restriction on its rows. The product lift shows why optimizing over complete replacements is a different question. Its remaining $B/2$ need not be small. Existence at counting width and any gain beyond $D\log D$ toward $`D^{3/2}/\mathrm{polylog}\,D`$ under unrestricted redesign remain open.

[Dependencies and checks](evidence.md) distinguish the earlier numerical estimates (26) and (31), the separate rank review, prior art and the scope of the Lean and finite checks. Independent review of this candidate is pending.
