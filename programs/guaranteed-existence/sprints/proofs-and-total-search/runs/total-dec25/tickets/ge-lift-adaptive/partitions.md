# A fractional description of the adaptive value

LIFT · candidate theorem for [the alternating tests](comparison.md)

This works on any finite word space with weighted point masses available. It uses the full class of wordwise subadditive scores, with no continuity requirement. It separates the arithmetic of splitting a word's probability from the geometry of allowed components.

## One common list with separate partitions

Fix a probability law $Q$. Let $I$ be its positive support and let $M$ be the number of words in the whole space. A fractional list consists of finitely many allowed weighted labels $`u_j=w_jq_j`$ and real multiplicities $`\lambda_j\gt0`$. Each $`w_j\in[0,1]`$. At each word $`z\in I`$ require

```math
 \sum_{j:u_j(z)\gt0}\lambda_j\,\delta_{u_j(z)}
   =\mathbb E\left[\sum_{t\in\mathcal P_z}\delta_t\right] .
 \qquad (11)
```

Here $`\delta_t`$ denotes one unit at a height $t$, and $`\mathcal P_z`$ is a finitely supported random choice of a finite multiset of positive numbers summing to $`Q_z`$. Equal parts are repeated. The distributions of partitions may differ by word. The left side uses **the same list** everywhere. These are finite convex combinations in the proof. No extra random variable is granted to a generator.

Record total cost $`k=\sum_j\lambda_j`$ and leakage $`l=\sum_j\lambda_j u_j(I^c)`$. Taking supports and first moments in (11) gives

```math
 u_j(z)\le Q_z\quad(z\in I),\qquad
 \sum_j\lambda_j u_j(z)=Q_z\quad(z\in I),\qquad
 \sum_j\lambda_j w_j=1+l . \qquad (12)
```

A genuine list gives (11) with all multiplicities one and zero leakage. Conversely (12) alone does not ensure (11) for a proposed list. For each of two words of probability $`1/2`$ use a weighted point of height $`3/10`$ and multiplicity $`5/3`$. Each height fits and the mass totals agree. A partition of $`1/2`$ can contain at most one such part.

**Theorem.** For each law individually,

```math
 V(Q)=\lim_{R\to\infty}\inf_{\text{lists satisfying (11)}}(k+Rl)
     =\lim_{\eta\downarrow0}\inf_{\text{lists satisfying (11)},\ l\le\eta} k .
 \qquad (13)
```

When every word is positive, this is simply the infimum of $k$ with exact partitions everywhere. For boundary laws the limiting convention is intentional. A negative constant at every strictly positive height fails subadditivity, whereas a negative linear penalty on leakage works. At no stage do the partitions on $I$ average over different approximating laws.

## Proof

All infima on the right are at most $M$ by using one weighted point for every positive word. Any feasible word score is bounded above by one on every height, by testing weighted points. It is bounded below linearly too. For $`0\lt t\le1`$, splitting one unit into $`j=\lfloor1/t\rfloor`$ copies of $t$ plus a remainder gives $`j f_z(t)\ge f_z(1)-1`$. Thus $`f_z(t)\ge-2(1-f_z(1))t`$. This slope can depend on the score.

Given a feasible score, pick $R$ dominating those slopes on $`I^c`$. By subadditivity at each partition, followed by the unit label bound,

```math
 F(Q)\le\sum_j\lambda_j\sum_{z\in I}f_z(u_j(z))
 \le\sum_j\lambda_j\big(1+R u_j(I^c)\big).
```

Hence $`V(Q)`$ is at most the first limit.

**Reverse bound at a fixed rate.** Fix $`R\ge0`$, a real $`s\gt V(Q)`$ and variables $`f_z(t)`$ for $`z\in I`$, $`0\lt t\le Q_z`$, with zero fixed at zero. Consider the following constraints.

1. Impose all scalar subadditivity inequalities on these intervals.
2. For each weighted label $u$ with $`u_z\le Q_z`$ on $I$ require $`\sum_{z\in I} f_z(u_z)\le1+R u(I^c)`$.
3. Require $`\sum_{z\in I} f_z(Q_z)\ge s`$.

There is no solution. Weighted points give $`f_z(t)\le1`$. The objective constraint and the other endpoint bounds imply $`f_z(Q_z)\ge s-(M-1)`$. Splitting at $t$ gives $`f_z(t)\ge-M`$. Repeating $`\lfloor Q_z/t\rfloor`$ copies gives $`f_z(t)\ge -2Mt/Q_z`$. Set $`L=2M/\min_{z\in I} Q_z`$. Extend at positive words by $`-Lt`$ above $`Q_z`$ and at all zero words by $`-Rt`$. If a sum crosses a positive-word endpoint, both parts dominate the same linear lower bound, so subadditivity persists. Any label violating a positive-word endpoint incurs a term at most $`-2M`$, while each other term is at most one. All other labels satisfy the original price by constraint 2. This would contradict $`s\gt V(Q)`$.

**Finite reduction.** In the compact product of intervals $`[-M,1]`$ over word-height pairs, these are closed constraints using finitely many coordinates each. By compactness a finite subsystem is inconsistent. Adjoin all endpoint variables and, for each appearing height $t$ at $z$, its complement $`Q_z-t`$ when positive. Include the corresponding endpoint splits and weighted point bounds at all these heights, as well as constraint 3. Each box constraint now follows from those finite inequalities under constraint 3. The enlarged system is inconsistent even with variables free in sign.

Remove constraint 3 and maximize its left side in this finite linear program. The zero vector is feasible. Its optimum is less than $s$ by boundedness and attainment. Finite linear programming duality gives nonnegative row multipliers with total right side less than $s$, adding the left sides exactly to the objective. Using formal unit vectors $`e_{z,t}`$ for the variables, with $`e_{z,0}=0`$, this says

```math
 \sum_{z\in I} e_{z,Q_z}
 =
 \sum_j\lambda_j\sum_{z\in I}e_{z,u_j(z)}
 +\sum_{z,x,y}\gamma_{z,x,y}\big(e_{z,x+y}-e_{z,x}-e_{z,y}\big).
 \qquad (14)
```

The second sum uses positive $x,y$ with $`x+y\le Q_z`$. All zero multipliers and vacuous splits can be dropped. Only label rows cost anything, giving $`k+Rl\lt s`$.

**From coefficients to actual partitions.** Work at one word. Begin with one part $`Q_z`$. Process heights in decreasing order. At height $t$, (14) says the expected available number of copies, counting incoming splits of larger parts, equals the required terminal count plus the sum of the outgoing split multipliers. If this number is positive, use those quantities divided by it as probabilities of stopping or using each split for every available copy. Otherwise no copy occurs with positive probability. Induction computes the prescribed expected counts. Heights decrease strictly at every split and only finitely many occur, so this produces a finite distribution on partitions with histogram (11). This establishes the first equality of (13), since $s$ was arbitrary.

For the second equality, any fixed rate permits $`k+Rl\le k+R\eta`$ when $`l\le\eta`$. Conversely a list within $`1/R`$ of the penalized infimum for $`R\ge1`$ has $`l\le(M+1)/R`$. These two comparisons squeeze the limits.

The compactness step concerns separately chosen score values on a product of closed intervals. No regularity of a function of height, no finite mesh of the label family and no interchange of the two optimization orders in (1) were used.
