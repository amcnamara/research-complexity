# The added coefficients can be rational

**Strengthening of the [pruning barrier](proof.md).** All its conclusions hold simultaneously with *positive integer* parameters $`a_z,s_z,t_i,d_i`$ larger than one, still allowing all **real** projections. The normalizations in (9) and the final average use rational constants. Each new constant needs only $`\mathrm{poly}(W+m)`$ bits, in addition to whatever coefficients were already present in the supplied graph. This is nonuniform existence. No efficient choice procedure is asserted.

The proof replaces algebraic independence in its two separate uses. Work over the old coefficient field. Write $l$ for the number of parameters, $`l=2NT+2N=O(W)`$. When counting lists below, “exponential” means at most $`2^{\mathrm{poly}(W+m)}`$.

## The rank test uses finitely many minors

Allow every child length, parent word and formal slot word, including infeasible resolutions. Each potential column in the rank argument of [the proof](proof.md#isolating-a-slot-without-fixing-the-projection-in-advance) is determined by a parent word and a slot word. There are at most $`2^{m+W}`$ such pairs. The old coefficients in an arm are fixed. Stage coefficients have polynomial degree at most $`2T`$ in the parameters by (9), before the normalization. A common denominator for a column is $`(\sum_z a_z)\prod_z(R_z-1)`$. Clearing it leaves degree $`O(W+1)`$.

List the numerator polynomials of all minors needed there, omitting zero polynomials. Each uses at most $`D_m+1`$ columns and as many rows, so both the number and degrees are within the exponential bound. Avoid their zeros. A vanishing minor at the chosen tuple must then be identically zero. The two formal specializations are valid just as before.

## A failure to obtain a new wall gives a rational equation

Use the order in [the wall argument](proof.md#a-fresh-change-of-slope). Fix one child length and write $`p=D_mD_{m-k}`$ for the number of entries available to $P$. For every stage of a good center that does not introduce a change of slope inside a previous chamber, that argument gives one of the following equations. Here $X,Y$ denote the linear forms on a chamber for $`X_{i-1},Y`$, and the denominators in the equations are nonzero.

* If $`X+d_iY`$ vanishes throughout a chamber in the open winning cone of $`p_C`$, take $`d_i=-X_j/Y_j`$ at some nonzero coefficient of $Y$.
* Otherwise it vanishes on a separating wall with normal $h$ given by an earlier resolved gap. On the negative side, $Y$ cannot vanish identically on the wall. That would give the triple equality excluded by (5). Thus for some two coordinates

```math
d_i=-\frac{X_jh_r-X_rh_j}{Y_jh_r-Y_rh_j}.
```

Before this step none of the geometric arguments needs transcendence once the minor test holds. Each right side is one of at most exponentially many rational expressions in $P$, the nontilt parameters and **earlier** tilts. Indeed finitely many binary slot words and indices specify the earlier forms, even if $P$ annihilates other gaps or the pruning depends on all tilts. Their coefficients are polynomial in the earlier parameters and the entries of $P$, with degree $`O(W+1)`$, since the terminals come later.

## Eliminate the projection from a bad list

Choose any $`p+1`$ different stages and one expression per stage, in order. If there are fewer stages there is nothing to exclude. Keeping all unselected parameters and the entries of $P$ gives $`l-(p+1)+p=l-1`$ variables. Substitute successively to express all $l$ parameters as rational functions of these variables. Discard a list if a required denominator becomes identically zero. An actual solution with nonzero denominators could not have followed that list.

A common denominator and all numerators have degrees at most $`D=(h_0+1)^{p+1}`$, with $`h_0=O(W+1)`$ an upper bound on the degrees before substitution. Indeed if the current common degree bound is $d$, substitute and clear the old denominator to power $`h_0`$. The new quotient has degrees at most $`h_0d`$. Multiplying its denominator into the old common denominator gives the next bound $`(h_0+1)d`$.

These $l$ functions satisfy a nonzero polynomial relation of at most exponential degree. For completeness, take an integer $`r\gt l(2D)^{l-1}`$ just above the bound. There are $`\binom{r+l}{l}`$ monomials of degree at most $r$ in $l$ variables. Substitute the functions and clear the common denominator to power $r$. The resulting polynomial space has dimension at most $`\binom{Dr+l-1}{l-1}`$. The former number is larger, by comparing $`r^l/l!`$ with $`(2Dr)^{l-1}/(l-1)!`$. A linear dependence gives the promised relation at every actual solution of this list. For the standard polynomial case see [Beecken, Mittmann and Saxena, Theorem 4 on Perron's polynomial bound](https://arxiv.org/pdf/1102.2789#page=5). We use the displayed direct calculation for rational functions.

There are at most exponentially many lists across all child lengths including zero deletions, as $`p\le m^4`$. Add one such nonzero relation per surviving list to the minor tests. Their product is nonzero and has at most exponential total degree $`d_*`$. A nonzero polynomial of that degree cannot vanish on the entire grid $`\{2,\ldots,d_*+2\}^l`$, by the univariate root bound and induction on the variables. At a nonvanishing tuple no real projection can cause more than $p$ failures in the wall argument. This recovers the same reading count. The entries have polynomial bit length, as do the required sums, products and inverses in the two normalizations.

All arguments in this note are by hand. The grid is used only for existence. It gives no bound on the time needed to choose the tuple.
