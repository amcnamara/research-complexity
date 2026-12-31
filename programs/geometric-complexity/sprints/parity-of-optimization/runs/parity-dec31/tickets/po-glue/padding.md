# An even summand can force all the local grid splits

**Failure test for [the necessary grid condition](slices.md#3-a-grid-of-simultaneous-price-tests) at `a3a5a482db943b07882616ae3289764caa3d4c33`.** One polynomial-size even term can force a split inside every word cone at every sufficiently small tested perturbation, for an entire bounded grid of square centers simultaneously. The term uses no word labels, has even output on every signed integer price, and on its own has zero residue everywhere. It cannot serve as a parity answer. This retires a charge for the mere presence of even changes on these tests.

## Exact scope

Fix $`n,B,t\ge1`$, with $`n\ge2(t+1)^2`$. For $t=1$ and positive coefficients just $`n\ge4`$ suffice. Take **all** integer $`t\times n`$ matrices $A$ with entries of magnitude at most $B$, and all $b$ with a nonempty binary level $`Az=b`$. Use the prices given by

```math
          -\|Az-b\|_2^2 + (Az-b)^\top H(z)                         \qquad (7)
```

after reducing squared bits and discarding constants. Here $H$ ranges over affine maps to $`\mathbb R^t`$ in a sufficiently small neighborhood of zero. The unperturbed integer price is called the center. There are finitely many centers for fixed parameters.

There is **one** doubled lattice support $`2h_K`$, using $`\mathrm{poly}(n,t,\log(2B))`$ physical binary additions and maxima on the raw prices and zero, with the following property. For every test (7) in that neighborhood and every $x$ on its level, the exposed face of $`C_n+2K`$ contains an edge internal at $x$. This also holds after any further lattice summand $2Q$. In particular every word on the level is split there, even at generic perturbations. The neighborhood may be small. No radius independent of the parameters, or coverage of the full exposing cone, is asserted.

## Four coordinates explain the obstruction

For one positive row take the two by two block of pair prices with rows $1,2$ and columns $3,4$. Its center $X$ is a nonzero rank-one integer matrix $`u v^\top`$. In (7) it changes only by $`u r^\top+s v^\top`$, absorbing fixed factors in the vectors. The nonzero linear functional

```math
 D_X(Y)=X_{22}Y_{11}-X_{21}Y_{12}-X_{12}Y_{21}+X_{11}Y_{22}
```

annihilates $X$ and all those changes, by expansion. The same holds after dividing $X$ by the common divisor of its entries. We will force a bend normal to that linear functional near each such center. Only four pair coordinates are needed for this case. The price inputs contain no supplied row of $A$.

## Why the cost is polynomial with arbitrary fan-out

The following elementary fact is useful only as an adverse control here. At any nonzero bounded integer price $p$ in dimension $d$, let $`p_*`$ be $p$ divided by the positive greatest common divisor of its coordinates. Suppose a fixed Boolean circuit of size $s$ specifies bounded integer coefficients $`c(p_*)`$ from these normalized bits, each with at most $k$ bits including sign. There is a signed homogeneous piecewise linear expression of size $`\mathrm{poly}(d,\log(2M),s,k)`$ equal locally near **each** such $p$ with $`\|p\|_\infty\le M`$ to

```math
                   w\longmapsto\max(0,c(p_*)\cdot w).                \qquad (8)
```

Only addition, subtraction, maximum, zero and price inputs are needed. This statement concerns local germs at integer samples, with no assertion of a discrete output off those samples.

**Margin and normalization.** Write $`T=\max_i|w_i|`$. The two local bit values are zero and $T$. For any continuous intermediate $f$ integral at $p$,

```math
                 \min(T,\max(0,4M f-T))
```

equals $T$ locally if $`f(p)\gt0`$, and equals zero locally otherwise. Both cases have strict margins, including $`f(p)=0`$. For a bit $e$ the expression $`\min(Ke,\max(-Ke,v))`$ passes $v$ locally for the high bit and zero for the low bit whenever $`|v(p)|\lt KT(p)`$. Here $K$ in the clipping formula is a positive integer multiplier. All known integer multiples use binary doubling and addition. Minima and negatives are signed operations at this stage. Conjunction, disjunction and complement on the bits use minimum, maximum and subtraction from $T$.

For clarity, normalization uses only a polynomial number of these comparisons. At the samples take absolute values and start with the common scale $T$. Combine it with each magnitude by ordinary Euclidean remainders. Write $`l=\lceil\log_2(M+1)\rceil`$. In a division of $u$ by positive $v$, both bounded by $M$, consider $`2^jv`$ for $j$ descending from $l-1$ to zero. Subtract this term exactly when it is no larger than the running remainder, using the complement of the strict excess bit. These bits give the quotient and the residual at the sample. The greedy identity follows since the initial dividend is below $`2^l v`$ and after position $j$ the remainder is below $`2^jv`$. At divisor zero keep the Euclidean pair unchanged. Every two nontrivial remainders at least halve the larger entry once ordered, since a divisor above half leaves a remainder below half. Use $2l+2$ steps per magnitude, allowing one initial swap. The division subtractands are below $`2M^2`$, so multiplier $`2M^2+1`$ suffices on those selections. The final scale at the sample is the common divisor. The quotient bits of the original magnitudes by this scale and the original strict sign bits encode $`p_*`$. The scalar intermediates need only be continuous and have the indicated integer values at the sample. Each resulting bit stays correct, as zero or the current $T$, on a neighborhood by the strict margins.

The Boolean coefficient bits therefore hold locally. Pass or suppress each raw coordinate by clipping with each indicated bit, then use the fixed powers of two and signs to obtain (8). A multiplier larger than $M$ suffices when selecting raw coordinates. Fan-out does not replicate the computation of a bit. This proves the cost bound and avoids any nonzero constant input.

**Returning to the positive model.** In the signed expression write each wire as the difference of two positive wires. Add pairs componentwise, exchange components to negate, and use

```math
 \max(U-V,W-Z)=\max(U+Z,W+V)-(V+Z).
```

This is the [published pair identity](../../../../TRANSFER.md) with constant overhead per physical gate. Keep the positive first component as a summand. Locally it is (8) **plus** the convex second component. The segment bend in (8) cannot cancel. Double the retained term. It is even on all integer inputs including ties. Neither the Boolean description nor $A,b$ are auxiliary inputs. In the four-coordinate case the coefficient rule simply permutes and signs the normalized price entries.

## Several simultaneous squares

Denote the columns of $A$ by $`a_i`$. At the center the distinct pair prices are $`-2a_i^\top a_j`$. The singles are $`2b^\top a_i-\|a_i\|^2`$. Thus $`M=(2n+1)tB^2`$ suffices. A zero center with a nonempty level means $A=0$, since then all words have zero squared discrepancy. Include the doubled unit box on pair coordinates to handle this case at zero. A nontrivial pair price can be varied through zero inside any word cone by using dominant signed singles.

Take $t+1$ disjoint blocks, each split into two sets $I,J$ of $t+1$ columns each. In at least one block the outside columns span all columns of $A$. Indeed if removing a block lowers rank, choose one column there outside the span of its complement. The choices from all such blocks are independent, so at most $t$ blocks fail.

For **each** block with outside set $O$, take the two rectangular matrices of center prices, rows in $O$ and columns in $I$ and $J$ respectively. Their ranks are at most $t$. Choose nonzero integral null vectors $u,v$ respectively, using only the primitive price bits. On a block satisfying the span property this entails

```math
              \sum_{i\in I}u_i a_i=0,\qquad \sum_{j\in J}v_j a_j=0.
```

Each sum is orthogonal to all the outside columns and belongs to their span. No recognition of a good block is needed.

For the bit bound one may take independent columns, select an invertible minor on them and use the determinants replacing one column by a remaining column, clearing the denominator. For rank zero take a coordinate unit. At unrelated inputs where no dependency exists take zero. Pivots can be selected by ordinary elimination. All minors of size $r$ have magnitude at most $`r! M^r`$ by expansion. The reduced entries after each elimination step are ratios of minors by the bordered determinant identity, obtained by subtracting the pivot rows from the border to clear the pivot columns. Thus arithmetic and reductions of fractions take polynomially many bit operations by ordinary integer arithmetic, with polynomially many elimination steps. Fix the loops at these bounds with binary choices for pivots and inactive steps. This gives the polynomial Boolean size required for (8), also for products $`u_i v_j`$.

For that block the required linear functional, on disjoint pair coordinates, is

```math
                        \sum_{i\in I,\ j\in J} u_i v_j w_{ij}.         \qquad (9)
```

It is nonzero and annihilates the center. In (7) the change of a pair price is $`a_i^\top h_j+h_i^\top a_j`$ where $`h_i`$ is the column of the linear part of $H$. Hence (9) annihilates every such change on a good block. Apply the positive padding from (8) to every block and add. For any specified $B$ one can also sum the controls over all allowed $t$ for the length at polynomial overhead.

## Why this gives an actual internal edge

At a sufficiently small test perturbation the chosen nonzero functional vanishes and the hinge identity holds throughout a neighborhood. Within its hyperplane move slightly in single prices so the specified $x$ wins strictly. This is possible since $x$ is on the exposed level and the functional has no single coordinates. Keep the strict inequalities and avoid all further nonforced equalities within the hyperplane. The positive summand has a nonzero jump there by (8), and all other summands have zero or parallel convex changes of the same orientation. This gives an actual edge internal at $x$. It lies in the face exposed at the original perturbed price, since a small enough motion leaves every strict loser out. This also proves persistence under added summands. The zero-center case uses the same argument with a box generator.

**Boundary of the failure.** A lower bound on the size of every graph having these incidences would exclude this polynomial padding, already for $`B=2^n`$. The argument does not refute a lower bound for valid graphs, a statement about minimal representations after removing common additions, or a test requiring much larger parameter neighborhoods. It provides no way of selecting a winning word. It shows why comparing all infinitesimal square tests still leaves a cost to be justified.

## Checks and provenance

[Zhang, Naitzat and Lim, Proposition 5.1 and Theorem 5.2](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) ([preprint](https://arxiv.org/abs/1805.07091)) give the tropical rational description for integer weights. [The sprint note](../../../../TRANSFER.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0` supplies the pair identity for the particular operations here. For a related warning about exact agreement near a list of prices see [consistent-lengths, item 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/consistent-lengths/result.md) at the same pin. The bounded integer normalization, tangent tests and scope of their failure are argued above. Priority open. No external compiler is used.

[padding.py](padding.py) checks the clipping and remainder identities at 2,196 bounded integer triples, 2,304 cofactor cases and 4,096 arrays of 18 columns with two rows, including rank loss and a case with just one successful block. [Padding.lean](Padding.lean) checks the strict margin, the pass and zero identities, the two by two tangent identity, and the vanishing of a vector orthogonal to columns that span it after clearing denominators. All four axiom reports are subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph size, generic perturbation and geometric arguments remain hand proofs. No independent verification claimed.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue
python3 -B "$d/padding.py"
node graph/github_math.cjs "$d/padding.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Padding.lean"
)
```
