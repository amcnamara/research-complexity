# Selecting one subset of columns against two large populations

**LIMIT · finite lemma.** Think of rows as graph orbits and columns as weights, possibly accompanied by an independent random choice made before the graph is presented. Let $`A,B`$ be finite sets of yes and no rows, each of cardinality at least $`K\ge1`$. For every column $`j`$ let $`P_j`$ score each row in $`[0,1]`$, and take nonnegative column weights $`c_j`$ summing to $`L\gt0`$. For probability laws $`\mu,\nu`$ on the two row sets put

```math
\begin{aligned}
D_j(\mu,\nu)&=\mathbb E_\mu P_j-\mathbb E_\nu P_j,\\[0pt]
T(\mu,\nu)&=\sum_j c_j (D_j(\mu,\nu))_+ .
\end{aligned}
```

Define $`T_K`$ as the minimum over uniform laws on **sets of exactly** $`K`$ distinct rows in each class. In particular the sets stay fixed across all columns. Let $`V_K`$ be the minimum of $`T`$ over all laws on the two classes with each atom at most $`1/K`$.

For these latter laws the value of a **single common selector** is

```math
T_K-\frac{L}{\sqrt K}\ \le\space
V_K=\max_{0\le e_j\le1}\ \min_{\mu,\nu}
        \sum_j c_j e_j D_j(\mu,\nu)\ \le\ T_K . \qquad (1)
```

The selector may be randomized independently of the row. For fixed selector, both inner laws can be taken uniform on sets of size $`K`$. If the hypothesis uses all capped laws already, there is no rounding loss.

## Quantifiers and rounding

Scaled by $`K`$, a capped law lies in the unit cube with sum $`K`$. If fractional it has at least two fractional entries. Moving these in opposite directions to both ends of the feasible segment expresses it as a mixture of vectors with fewer fractional entries. Thus the extreme laws are uniform on sets of size $`K`$. At a fixed pair of laws the optimal selector takes the positive columns. The identity in (1) now follows by finite minimax, for example [Lipton and Young, Theorem 1](https://arxiv.org/pdf/cs/0205035#page=3). The two marginals of a mixture of pairs suffice since the payoff is a difference. The left inequality requires additional work. The maximizing set of columns can change when the row sets change.

For a given pair of capped laws concatenate their scaled vectors into $`u`$. Write $`a_j`$ for the row scores in column $`j`$ with the no entries negated. Start at $`x=u`$ and preserve the two class sums separately. Use the potential

```math
\Phi(x)=\sum_j c_j\langle a_j,x-u\rangle^2+
         \frac L2\sum_i x_i(1-x_i). \qquad (2)
```

The initial value is at most $`LK`$. Exchange two fractional entries **in the same class** by adding $`t`$ to one and subtracting it from the other. The coefficient of $`t^2`$ in the first term is at most $`L`$ since the difference of the two scores has absolute value at most one. The coefficient in the second term is $`-L`$. By concavity one endpoint does not increase (2). Iterate until both classes are integral. This is a special use of [Ageev and Sviridenko, pipage rounding, Section 2](https://www.cs.toronto.edu/tss/files/papers/Ageev-Sviridenko2004_Article_PipageRoundingANewMethodOfCons.pdf#page=4).

Divide the final discrepancies by $`K`$. Their weighted mean square with weights $`c_j/L`$ is at most $`1/K`$. Since positive part is 1-Lipschitz, the total absolute change of the weighted positive parts is at most $`L/\sqrt K`$ by Cauchy–Schwarz. Apply this to a minimizing pair to prove (1). This bound uses the sum of the column weights, independent of the number of columns.

## The loss can be necessary

Take $`2K`$ yes rows and at least $`K`$ no rows. Each column scores one on a uniform subset of $`K`$ yes rows and zero on the others. Give every no row score $`1/2`$ in every column. Use all such columns with equal weights summing to $`L`$. Uniform on all $`2K`$ yes rows achieves zero against every selector. Yet on every fixed set of $`K`$ yes rows the overlap $`J`$ with a random column gives

```math
T_K=L\,\mathbb E(J/K-1/2)_+\ \ge\ \frac{L}{8\sqrt{3K}}. \qquad (3)
```

Generate a uniform perfect matching of the $`2K`$ indices and choose one endpoint independently from each pair, which gives a uniform column by symmetry. Let $`b`$ count pairs crossing the fixed set. Then $`\mathbb E b=K^2/(2K-1)\ge K/2`$. Conditional on this matching, $`2J-K`$ is a sum $`Z`$ of $`b`$ independent fair signs. Its second moment is $`b`$ and its fourth moment is $`3b^2-2b`$. Hölder gives $`\mathbb E |Z|\ge\sqrt{b/3}`$, including $`b=0`$. Use $`\sqrt b\ge b/\sqrt K`$ and symmetry to conclude. This is an obstruction to moving a minimum past the positive part. It does not address the cost of exact simulation by a different circuit.

## Verification

[Flat.lean](Flat.lean) checks the curvature expansion, endpoint choice, initial potential inequality and weighted passage from square discrepancy to loss in the positive parts. On Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings fatal, the five declarations use only propext, Classical.choice and Quot.sound. [flat.py](flat.py) checks 2,592 integer rounding cases with 18,320 exchanges and 1,610 increases of the positive sum, (3) at 256 sizes with 350 explicit small sets, and 15,625 two-column games. In 2,124 games allowing the selector to see the pure row choice gave a strictly higher guarantee. General minimax, termination and the moment argument are hand proofs.

Compare [the earlier diffuse edge law (8)](../sim-table-diffuse/mixed.md#the-order-that-works) at `13c7a0ff4b7d4700d18ae803679ac5654916a523`. It uses the capped polytope and finite minimax for a linear game. Here a separate rounding estimate is needed for tests using only uniform populations with the positive part taken after averaging.
