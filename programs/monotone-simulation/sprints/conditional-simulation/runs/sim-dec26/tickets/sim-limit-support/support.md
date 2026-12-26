# What support costs in the common source comparison

**LIMIT · candidate for [obstruction](../../../../../../OBLIGATIONS.md).** Fix [the law and both placements](../sim-limit-averages/bands.md#the-test) and [the common test (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. The duplicated opening words in the latter file do not affect (11). Here $`H`$ always means the score in that display.

At order $`a`$, native HC asks for a clique of size $`\lceil a/2\rceil`$. There are $`b=\lfloor\delta V^\alpha\rfloor`$ source vertices with small fixed $`\delta\gt0`$ and fixed $`0\lt\alpha\le1`$. Within $`V`$ data vertices join a clique of size $`f=\lceil V/2\rceil-\lceil b/2\rceil`$ to the source. For each middle data edge count $`r`$ from one third to two thirds of $`Q=\binom V2`$, fill to $`r`$ by a prefix of a uniform order of all edges meeting the remaining vertices. Condition on no threshold clique meeting these vertices at the largest prefix even on completing the joined core. The same order works for all $`r`$. Use an independent uniform permutation of the $`V`$ data vertices. Direct comparison has $`t=V,w=r`$. Neutral exterior padding has $`t=128V`$ and every middle total weight $`w`$ on $`N=\binom t2`$ bits.

Fix one finite input-independent law of binary AND, OR and unary NOT circuits with at most $`\lfloor\log_2 N\rfloor`$ NOTs per draw, including input negations. Wires, constants, fan-out and sharing are free. Require polynomial mean size and polynomial mean total size of positive unbounded-fan-in depth-at-most-two descriptions of every NOT input after each prefix of earlier outputs, including unreachable prefixes. The positive continuation can have arbitrary depth.

A column $`j=(r,w,\xi)`$ uses a uniform tested weight pair and allowed pre-input information $`\xi`$ from the draw and exterior choices. It may hide all or part of this information. It excludes source-dependent data, the inner ordering and the uniform data relabelling. The response $`P_j(Z)\in[0,1]`$ is the conditional mean output on source graph $`Z`$ after all remaining randomness. It is constant on isomorphism classes. For yes and no laws $`\mu,\nu`$ on $`b`$-graphs write

```math
F(\mu,\nu)=\mathbb E_j\big(\mathbb E_\mu P_j-\mathbb E_\nu P_j\big)_+,\quad H=\min_{\mu,\nu}F(\mu,\nu),\quad H_m=\min_{|\mathrm{supp}\,\mu|,|\mathrm{supp}\,\nu|\le m} F(\mu,\nu).
```

The populations precede the column. They may have arbitrary unequal atom weights. Write $`U_m`$ for the minimum using uniform multisets of $`m`$ graphs per side, allowing repetitions. Isomorphic copies may be merged in $`H_m`$. The value of a single selector of columns against all source pairs is $`H`$ by finite minimax. Even when testing pairs individually, that common-selector value remains $`H`$ because the fixed-selector payoff is linear in each population.

## Sharp finite sampling cost

For every $`m\ge1`$,

```math
H\le H_m\le U_m\le H+\Delta_m,\qquad \Delta_m=\frac{\binom{2m}{m}}{2\cdot 4^m}
  \sim\frac{1}{2\sqrt{\pi m}} . \qquad (1)
```

Take independent samples of size $`m`$ from the two minimizing populations for $`H`$. Fix one column with means $`p,q`$. Replacing each score separately by a bit of that conditional mean only increases the expected positive part, by convexity in the replaced entry. Thus compare independent binomials $`X,Y`$ of parameters $`(m,p),(m,q)`$. If $`p\ge q`$, the excess over $`p-q`$ is $`\mathbb E(Y-X)_+/m`$. Increasing $`q`$ to $`p`$ can only raise this. If $`p\lt q`$, interchange the roles and use the same argument.

At equal bias $`p`$, each paired difference is zero except for probabilities $`p(1-p)`$ each of plus and minus one. For any fixed offset from the other differences, increasing both probabilities to $`1/4`$ increases or preserves the expected positive part by midpoint convexity. Hence the worst excess is at $`p=q=1/2`$. The sum then has law $`\mathrm{Bin}(2m,1/2)-m`$. Sum its positive part using

```math
(i-m)\binom{2m}i=m\left(\binom{2m-1}{i-1}-\binom{2m-1}i\right).
```

This gives (1) by telescoping, dividing by $`m4^m`$, then averaging columns and fixing one pair of multisets. Stirling gives the asymptotic. No logarithm of the column count enters.

**Sharpness for bounded tables, including arbitrary weights.** Use $`L`$ rows in each class with $`L`$ even, $`L\ge2m`$. Each column independently in each class marks a uniformly random half of its rows one, the rest zero. Use the uniform law of all such columns. Uniform full populations give $`H=0`$. Holding the other side fixed, any law supported on at most $`m`$ rows can be permuted within a containing $`m`$-set and averaged. By symmetry and convexity this cannot increase the score. Thus both minimizers may be uniform on $`m`$ distinct rows. In each class their bits are sampled without replacement from a balanced list. Coupling to sampling with replacement costs at most $`m(m-1)/L`$ over the two classes by the chance of a repeated index. Hence $`H_m\ge\Delta_m-m(m-1)/L`$. Arbitrarily large $`L`$ establish the supremum. This calculation concerns tables. Native realizability needs a separate argument.

**Finite column improvement.** If the affine dimensions of the two response sets as vectors in the columns are $`d_+,d_-`$, then $`H_m=H`$ already for $`m\ge1+\max(d_+,d_-)`$. To see this, any larger support on one side admits a nontrivial affine dependence. Perturb masses along it until a mass vanishes without changing the mean response vector. Iterate on both sides. In particular for direct comparison with $`\xi`$ hidden, $`1+|I_Q|`$ suffices, where $`I_Q`$ is the middle interval. This is $`O(b^2)`$ at $`\alpha=1`$. This argument uses arbitrary atom weights. Neither the exterior grid nor revealed draw information is free in the dimension bound.

## Actual band scale

Use $`R=(\log_2 N)^{3/2}`$. A certified support-$`m`$ gain $`h`$ in either test yields $`H\ge h-\Delta_m`$. By [the preceding candidate (16)](../sim-limit-averages/result.md#decision-rule), for constants $`C,c\gt0`$ and a positive reciprocal integer $`\beta`$ depending only on the fixed placement parameters and cost bounds, put $`s=\lfloor b^\beta/128\rfloor,n=\binom s2`$. For

```math
h-\Delta_m\ge C/b^2,\qquad 1\le d\le n+1,\qquad (d-1)R\le c b^2(h-\Delta_m), \qquad (2)
```

every start of a $`d`$-weight band on $`\mathrm{HC}_s`$ has an exact positive circuit of size polynomial in $`n`$, at one degree. At a specified gain $`h`$, support order $`1/h^2`$ with a sufficiently large coefficient retains half the margin. With no growth rate specified, the choice

```math
m=\Omega(b^4/R^2)
\quad\Longrightarrow\quad \frac{b^2H_m}R\to\infty\ \Longleftrightarrow\space
\frac{b^2H}R\to\infty \qquad (3)
```

also works for $`U_m`$. The loss in these normalized units is bounded. This sharpens the $`b^6`$ sufficient multiset size used to get smaller additive error in the earlier note. It does not show that any diverging supply exists.

Compare [Mirrokni et al., Theorem 3.5](https://arxiv.org/pdf/1512.08602#page=11) on approximate Carathéodory with $`p=2`$, using scores weighted by square roots of column masses. That result already gives support of order inverse squared error. [Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035#page=3) control all pure responses with a log count term. Equation (1) uses the positive part averaged over columns to specify the sharp additive constant for this test.

[Support.lean](Support.lean) checks the endpoint lottery, fair-bias comparison, reverse-difference identity and column averaging. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal reported only propext, Classical.choice and Quot.sound. [support.py](support.py) checks 24,480 pairs of binomial parameters with 96 tight cases, 120 balanced finite games and 351 nonuniform weight comparisons. The sampling, coupling, dimension argument and use of the earlier transfer are hand proofs.
