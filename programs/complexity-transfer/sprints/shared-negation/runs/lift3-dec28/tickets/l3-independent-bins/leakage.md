# The price of hiding individual errors

**GUARD · reuse · candidate.** The [overlap calculation](pooling.md#the-tradeoff) assumes a bound on the candidates' negative hits. Here the only object being scored is the **actual final OR pair**. Candidates may even veto one another's negative hits. The resulting dependence on the individual error budget is sharp.

Use the [fixed comparison](dimensions.md#fixed-experiment), the [equal-length independent law](crossings.md#putting-the-two-directions-in-the-reviewed-residual) with fixed-witness controls, both full closures and the same three lower premises. Put $`h=\Theta_a(P/\ell)`$, $`\epsilon=P^{-8}`$. Take at most $`N\le P^2`$ positive pairs $`B_t\le A_t`$ on the whole cube, and form $`A=\bigvee_t A_t`$, $`B=\bigvee_t B_t`$. Write $`D_t=A_t-B_t`$, $`D=A-B`$. Require both the final and individual positive circuits to have at most $`P^a`$ gates per test for any fixed $`a\ge8`$. The laws depend on the degree, and the tests are then arbitrary. Each candidate may use all raw inputs, joint counts and signed continuations under the same compilation rule as in [the two-substitution bound](crossings.md#why-both-drops-are-necessary).

On each positive grid require every individual $`B_t`$ to have at most **two** minimal zeros on the interior, with arbitrary products and choices after seeing the grid. This does **not** constrain the number of minimal zeros of the combined $B$. Let $`\eta=\sum_t\nu D_t`$, allowing multiple hits at one negative. Then

```math
       \Phi(D)\le 2\epsilon+\frac{2}{h^2}
                    +\frac4h\sqrt{\eta+N\epsilon}. \qquad (20)
```

For each $`0\le\lambda\le1`$ the optimal margin with $`\eta\le\lambda`$ allowing up to $`P^2`$ pairs is therefore

```math
         \Theta_a\left(\frac1{h^2}+\frac{\sqrt{\lambda}}h\right). \qquad (21)
```

The matching example uses $`O_a(P)`$ candidates and $`O_a(P^3)`$ joint positive gates, and has **no final hits anywhere on the negative closure**. A single candidate with one minimal zero already realizes the first term. If one minimal zero per candidate is imposed throughout, the combined zero set is itself a product and the first term suffices as upper bound by (6), independent of leakage. With three minimal zeros, (13)–(14) of [the pooling construction](pooling.md#constructions-and-the-third-minimal-cell) attain order $`1/h`$ with no candidate errors.

## A geometric charge to earlier hits

On a fixed grid let $K$ count final hits at simultaneous drops of the final veto. Write their positions as $`(i_p,j_p)`$, $`1\le p\le K`$, in increasing row and decreasing column order. This is possible since the positions form an antichain. Assign each one to a candidate with $`A_t=1`$ there. **Every** candidate has veto zero at all these positions.

Consider a position assigned to candidate $t$. If its veto has two minimal zeros, label by $u$ the one with smaller row, by $v$ the one with smaller column. In case of one generator take it for both. Its first generator has row at most $`i_1`$ and its second has column at most $`j_K`$, since both extreme positions are permitted. The assigned position lies above one of its generators in product order.

* If it lies above $u$, then all cells on column $`j_p`$ from row $`i_1`$ through $`i_p`$ have veto zero for that candidate. All are accepted by $`A_t`$ since they are earlier comparable cells. Excluding the first cell leaves at least $`p-1`$ hits at which the preceding row also has veto zero.
* Otherwise the same argument on row $`i_p`$ from column $`j_K`$ through $`j_p`$ supplies at least $`K-p`$ hits after the first with the preceding column free of veto.

These are candidate hits away from simultaneous drops of **their own** veto. The two directions use distinct columns within the first group and distinct rows within the second. A candidate-cell pair is charged at most twice. Thus writing $F$ for the total number of individual hits away from simultaneous drops, counted with multiplicity, we have

```math
      2F\ge\sum_{p=1}^K\min\{p-1,K-p\}
        =\left\lfloor\frac{(K-1)^2}4\right\rfloor
        \ge\frac{(\max\{K-2,0\})^2}{4}.
```

This also holds at $`K=0`$. For each candidate the two-substitution argument bounds its expected contribution to $F$ by $`2h^2(\nu D_t+\epsilon)`$. Consequently

```math
      (\mathbb E\max\{K,2\}-2)^2
       \le \mathbb E(\max\{K,2\}-2)^2
       \le 16h^2(\eta+N\epsilon).
```

Use (6) on the final pair to get (20). In particular, no candidate need be sound and no assumption about the number of vetoes firing at a negative enters the proof.

## Achieving the square root with genuine masking

Take any integer $`1\le k_0\le h`$. Use the [joint diagonal pair](crossings.md#diagonal-escape-on-exactly-these-laws) with $`i+j=k_0+1`$. Call its two tests $`A_*,B_*`$. Write $`W=W_1+W_2`$ for the separated scores with equal steps $`D_*`$, and $`b=W(x_{00})-D_*(k_0+1)`$. Thus $`B_*=[W\ge b+w]`$. The fixed-witness choice needs no other veto. The pair has margin $`k_0/h^2`$ and no negative hits.

Reimplement precisely this same pair. The first candidate uses $`A_*`$ and zero veto. For each integer $`0\le z\le b+w`$ use the veto

```math
              B_z=[W_1\ge z]\land[W_2\ge b+w-z].
```

Its zero set on the grid is a union of at most two products. Use $`A_z=B_z`$ or, to make **each** candidate hit on a positive, OR $`B_z`$ with the AND of all the one ports of a fixed positive word hit by the original pair. This AND implies $`A_*`$ by monotonicity, and any word satisfying it is positive by upward closure. Every $`B_z\le B_*\le A_*`$ and their OR is $`B_*`$. So the two final functions are unchanged on the **entire cube**. The new candidates use only $`O_a(P)`$ splits with common unary tables of quadratic cost. Even separate copies of a quadratic table per split fit the stated cubic bound.

The only individual error contribution is $`\nu A_*=\nu B_*`$. Replacing one current row by a failing column cannot exceed its previous full score. Thus the score on such a negative at step indices $`i,j`$ is at most $`W(x_{00})-D_*(i+j-1)`$. A veto there requires $`i+j\le k_0+1`$ since $`w\gt0`$. Hence

```math
                    \eta\le\frac{k_0(k_0+1)}{2h^2}.
```

Use $`k_0=\lfloor h\sqrt\lambda\rfloor`$ when it is at least two, otherwise use the unsplit single-cell diagonal near the origin with no individual errors. This proves (21) including small and varying budgets. Thus the earlier prohibition for two minimal zeros under the overlap and error hypotheses would fail if it charged errors only after pooling.

## Scaling for signed decisions

A target $`\Omega(g/P)`$ with $`1\le g\le\ell`$ requires $`\eta=\Omega_a(g^2/\ell^2)`$ and can be obtained for this order of individual error budget on the displayed laws. The upper midpoint requires order at least $`1/\ell`$ and the upper endpoint requires constant order. Even an unbounded gain requires $`\eta=\omega(1/\ell^2)`$.

For an exact $k$-NOT decision, let its $`2^k`$ [positive word comparisons](decisions.md#from-simultaneous-changes-to-a-strict-grid-of-actual-words) each admit an OR implementation as above, even a different one for each comparison. It suffices that the resulting hits cover $X$ and vanish on $Y$. Let $`\bar\eta`$ be the mean individual-error sum across these lists. Summing (20) and using concavity of the square root gives

```math
   2^{-k}\le 2\epsilon+2/h^2+4\sqrt{\bar\eta+P^2\epsilon}/h . \qquad (22)
```

In particular $`\bar\eta=O(1/\ell)`$ gives $`k\ge\ell-L/2-O_a(1)`$, and $`\bar\eta=O(1/\ell^2)`$ gives $`k\ge\ell-O_a(1)`$. More generally $`\bar\eta=O(1/g^2)`$ gives an improvement of $`\log_2 g-O_a(1)`$ over $`\ell-L`$ in this range. These are restrictions on representations of the comparisons at fixed polynomial price. Arbitrary comparisons need not admit the assumed two-generator descriptions with so little leakage. Even the exactly sound diagonal can be represented with substantial leakage at low cost. There is no deduction of an unrestricted gain.

[Leakage.lean](Leakage.lean) verifies the charge on an arm, the square-root arithmetic and the fresh-step bound. [leakage.py](leakage.py) tests 286,300 combinations of antichains, eligible vetoes and assigned subsets, and 122,472 score splits and fresh replacements. Counting multiplicities across arms, the probabilistic argument and the gate estimates are hand proofs.
