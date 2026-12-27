# A gate bound for the shifted Hamming matrix

**Candidate for the shift obligation.** Let $f$ be a nonconstant Boolean function on $N$ bits. The circuit is a finite DAG with unrestricted reuse and $G$ noninput gates. A gate tests a real affine form against zero, with either convention on ties. Let $W$ count incoming wires over all gates with multiplicity. Depth $d$ counts gates on a longest path.

Write $H$ for ordinary Hamming distance on **all** accepting rows and rejecting columns, $J$ for the all-ones matrix and $R(f)$ for the minimum of the exact real nonnegative rank of $H-\epsilon J$ over $`\epsilon\gt0`$. Admissible shifts end at one by a changing cube edge. The circuit supplies a number $`T\ge1`$ such that

```math
 \mathrm{rank}_+(H-\epsilon J)\le 4(N+G)-2
 \qquad (0\lt\epsilon\le1/T). \qquad (1)
```

Consequently $`R(f)=O(N+G)`$, hence also $`O(N+W)`$ after pruning. Even minimizing $G$ over all such circuits gives $`G\ge (R(f)+2)/4-N`$. The estimate allows arbitrary depth, fan-in and real precision. The interval of shifts can be very short. There is no explicit hard predicate here.

The supervisor suggested paying for each gate's output disagreement from weighted input disagreements, with backward weights across the DAG. This argument collects the reverse contributions at their common parent **before** splitting them into nonnegative products. The sign cancellation occurs in a proof of equality. Every factor in the answer is nonnegative.

## Budgets along the circuit

Remove constants by substitution and delete unused gates. Combine parallel uses by adding coefficients, absorbing complements into the bias and signs. Each surviving gate uses at least one wire. If the output is a primary bit, the shifted distance is the sum of the other bit disagreements and $`(1-\epsilon)J`$, costing at most $`2(N-1)+1`$ for $`T=1`$. Complementing the output transposes the matrix. Hence assume a gate output $o$.

Let $`z_i(x)`$ be the bit at node $i$, including inputs. Use the score without bias $`\ell_g=\sum_i w_{gi}z_i`$ at gate $g$, with missing weights zero. Choose endpoints

```math
 \ell_g\le a_g\ \text{on bit zero},\qquad
 \ell_g\ge b_g\ \text{on bit one},\qquad
 \delta_g=b_g-a_g\gt0.
```

Take the maximum zero score and minimum one score on the finite set of reachable inputs. Identical scores give identical decisions even on ties. Alternatively take the endpoints on the full local Boolean cube. For an input use $`\ell_i=z_i=x_i`$, $`a_i=0`$, $`b_i=1`$.

Put $`r_i=\mathbf 1[i=o]`$. In reverse topological order set

```math
 B_i=\sum_g\lambda_g |w_{gi}|,\qquad
 \lambda_g=(B_g+r_g)/\delta_g,\qquad
 T=\max(1,\max_{i\ \mathrm{input}} B_i),\qquad
 \lambda_i=T\quad(i\ \mathrm{input}). \qquad (2)
```

The sums range over gate destinations. All multipliers are nonnegative. Define one signed score per node on a complete trace $z$ by

```math
 F_i(z)=\lambda_i\ell_i(z)-\sum_g\lambda_g w_{gi}z_g,\qquad
 c_i=\lambda_i a_i+\sum_g\lambda_g\max(-w_{gi},0).
```

If $`z_i=0`$, then $`F_i\le c_i`$. If $`z_i=1`$, then $`F_i\ge c_i+\lambda_i\delta_i-B_i\ge c_i+r_i`$. The reverse sum can change by at most its entire signed range $`B_i`$ as the children vary. Thus the following margin is nonnegative.

```math
 s_i(z)=
 \begin{cases}
 c_i-F_i(z) & z_i=0,\\[0pt]
 F_i(z)-c_i-r_i & z_i=1.
 \end{cases}
```

## Cancellation and factors

For any two traces let $\Delta$ denote first value minus second. In the sum below the forward term on wire $`i\to g`$ is $`\lambda_g w_{gi}\Delta z_g\Delta z_i`$. Its negative occurs at $i$. Hence

```math
 \sum_i \Delta z_i\,\Delta F_i
 = T\sum_{i\ \mathrm{input}}(\Delta z_i)^2
 = T h(x,y), \qquad (3)
```

where $h$ is Hamming distance. This uses the **same** trace in every occurrence of a shared parent. Write $`d_i=(\Delta z_i)^2`$. If the bits agree the node contributes zero. In either order of disagreement its contribution is the sum of the two margins plus $`r_i`$. On the required rectangle $`d_o=1`$, so

```math
 T H-J=\sum_i d_i\,\big(s_i(z(x))+s_i(z(y))\big). \qquad (4)
```

For bit $`u\in\{0,1\}`$ let $`I_u(x)=\mathbf1[z_i(x)=u]`$ at the current node. On that orientation use the products

```math
 (I_u(x)s_i(z(x))) I_{1-u}(y)
 \quad\text{and}\quad
 I_u(x)(I_{1-u}(y)s_i(z(y))).
```

This costs four per node and two at the output, where only $`u=1`$ occurs. Increase the first output row factor by $`1-T\epsilon`$ and divide every row factor by $T$. This proves (1). Both sides use only their own word with the fixed circuit and budgets. There is no promise, distribution, shared advice depending on the pair, approximation or randomness.

## Shift, depth and precision

In (2) each input budget is the sum over paths from it to the output of products of $`|w_{gi}|/\delta_g`$. This follows by expansion at the first wire. With $`L_0=\max(1,\max_g\sum_i |w_{gi}|/\delta_g)`$ we obtain $`T\le L_0^d`$. Indeed the total weight of paths into any node from all inputs is at most $`L_0`$ times the largest such weight at a parent, starting with one. No depth multiplier enters (1). There is no claim of a shallow implementation of the factors.

For example, repeat the gate $`[u+(1-2^{-k})v\ge1]`$ with first parent the previous output, starting at an independent input $u$, and second parent always the same input $v$. The gate copies the first parent. The actual gaps are $`2^{-k}`$, so after $d$ copies $`T=2^{kd}`$ by (2). The budget on $v$ telescopes to $`2^{kd}-1`$. As a projection this function also admits shift one. Thus this price is sufficient and can depend strongly on representation.

For a precision guarantee independent of the real description, represent each gate anew on its entire local cube. Here is the standard small integer weight argument with a loose factorial bound. For arity $m$ require $`(2z_g-1)(w\cdot u+\beta)\ge1`$ on every Boolean parent pattern $u$ with prescribed local answer $`z_g`$. The midpoint of the two score classes followed by rescaling gives feasibility. The signed rows span dimension $`m+1`$ by the patterns zero and the coordinate vectors. A feasible point with fewer than $`m+1`$ independent tight rows can be moved along a nonzero common null direction of the tight rows, choosing its sign to decrease some slack. The first new tight row raises the rank. At full rank, Cramer's rule and the determinant expansion give integer coefficients including bias of magnitude at most $`(m+1)!`$ after multiplication by the absolute denominator. They still have signed margin at least one.

Let $M$ be maximum arity and $`U=\max(1,M(M+1)!)`$. Take $`a_g=-\beta_g`$, $`b_g=1-\beta_g`$ in this new circuit. The budgets are integers, $`T\le U^d`$, and each gate multiplier is at most $`U^d`$ as well, by summing paths from that gate to the output. For the latter bound give that gate initial weight one, other sources zero and apply the same depth induction. Scores, centers and margins have magnitude $`O(U^{d+1})`$. At shift $`1/T`$ the rational entries thus cost $`O((d+1)(M+1)\log(M+2))`$ bits each. A smaller specified rational shift may add its own bit cost. This is an existence argument. It does not give a uniform conversion from arbitrary real data. Weight descriptions, the number of factor entries and the effort to evaluate them are separate from width.

## Checks and limits

[Threshold.lean](Threshold.lean) proves finite cancellation, the budget implication, nonnegativity of the margins, the oriented identity and their sum given the routing and output hypotheses. The Lean proof takes the scores, traces and inequalities as inputs. The DAG induction producing them, dyad count, precision reduction and applications are hand arguments. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` all five `#print axioms` reports contain just `propext`, `Classical.choice` and `Quot.sound`. From this directory with the sibling mathlib checkout set in `LEAN_PATH`, run

```sh
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Threshold.lean
python3 -B gates.py
```

[gates.py](gates.py) uses exact rationals. Both endpoint and smaller shifts pass on 400 yes/no pairs across 120 signed two-input tests with ties, 16 pairs in a shared DAG with parallel and cancelling edges, 1,024 pairs in a dense DAG, four pairs in the projection chain with $`\log_2 T=630`$, and four sampled pairs attaining both endpoints of a 4,096-input gate. These tests check the displayed construction. They do not optimize rank.

[Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/%7Ehrubes/PDFs/Epsilon.pdf#page=6) give the Boolean circuit and separator comparisons. The integer reduction is classical, see [Goldmann and Karpinski, Theorem 1 in the author copy](https://theory.cs.uni-bonn.de/marek/publications/STCbMC.pdf#page=3) citing Muroga. Scope and attribution of the general threshold comparison require separate assessment. No priority or independent verification is claimed.
