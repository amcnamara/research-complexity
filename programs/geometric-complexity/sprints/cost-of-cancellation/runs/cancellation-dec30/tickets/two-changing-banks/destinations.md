# Which data changes reach which destination?

**TENSOR · signed · author theorem.** The [walk calculation](cells.md) is unchanged under any invertible rearrangement of the entries of the measured matrices. The [two-stage control](control.md) exploits this freedom. Here we keep the actual allocations of input and destination coordinates. The result tests the cost of simultaneously changing matched left and right rows. There is no magnitude restriction, and the test pays explicitly for interference when different continuations of the same winner are used.

## A simultaneous test on positive prices

Fix the entire [physical table](crossed.md) on all bank pairs, with arbitrary actual continuations. Write $`e=m^2,d=tq`$ as there. Choose **any** reference $`o=(A_0,C_0)`$, with the positive weights at its own chosen subbox. Also fix any matching of size $`l=\min(t,q)`$ between selector rows and flag rows. A destination $ij$ in this matching uses its own two rows. No change of tie basis or common linear processing across settings is required.

For each comparison $g$ strict at $o$, let $`u_g`$ be its nontrivially allowed forward slot row in $`U_o`$. This is the first slot for positive sign and the second for negative. Write $`v_g(A,C)`$ for the row in the **same slot** of $`V_{A,C}`$ across all $d$ destinations. In particular $`v_g(o)=0`$. Set both rows zero on tied gates at $o$. View both rows as transposed to column vectors. From [the crossed identity (4)](crossed.md),

```math
 \begin{aligned}
 R_g(A,C)&=v_g(A,C)-v_g(A,C_0)-v_g(A_0,C)+v_g(A_0,C_0),\\[0pt]
 -\sum_g R_g(A,C)u_g^\top&=\big[X\mapsto (A-A_0)X(C-C_0)^\top\big].       \qquad (12)
 \end{aligned}
```

The right side is read in the original coordinates. Costs can concern $`v_g`$ directly or any translate by separate vector functions of $A$ and $C$, since they disappear in $`R_g`$.

For **each** destination $ij$ consider all $e$ ways to flip only bit $a$ in left row $i$ and bit $b$ in right row $j$. Stack the $ij$ entries of $`R_g`$ into an $e$ by $G$ matrix, one column per physical maximum. By (12) the product with the matrix of rows $`u_g^\top`$ is diagonal with entries of magnitude one, because on this destination each double change tests just $`X_{ab}`$ with a sign. Cauchy–Binet gives $e$ distinct labels with an invertible submatrix on each side. Expanding the first determinant assigns these labels bijectively to the $e$ bit pairs so that each assigned scalar response is nonzero. They are strict at the reference. This is true simultaneously for all destinations, with the **same** chosen table and reference gradients.

Apply this selection on the matching. In all there are

```math
                 L=e\,l=\sum_g L_g                                                    \qquad (13)
```

assignments, with $`L_g`$ the number of matched destinations assigned gate $g$. Each gate occurs at most once per destination. A gate may occur at every destination of the matching. Formula (13) alone is an incidence count.

## Measure what happens when the assigned bits change together

At gate $g$, vary a subset of its $`L_g`$ assigned pairs, simultaneously flipping the designated two bits at each chosen destination. These are legal settings for every subset since the matching has no repeated rows on either side. Denote the anchored response (12) there by $`R_g(S)`$. Each evaluation still uses the one table fixed in advance, including all continuations on the corners. The choice of which settings to inspect may depend on the gate.

For assigned destination $p$ write $`z_{gp}=R_g(\{p\})_p\ne0`$. Read a bit from the joint response by testing

```math
                          R_g(S)_p/z_{gp}\gt1/2 .                              \qquad (14)
```

The intended bit is whether $`p\in S`$. Let $`\epsilon`$ be the sum over gates of the expected number of wrong bits for a uniform random subset at that gate, divided by $L$. This is a deterministic statistic of the table. A mismatch from any source counts, including a changed path at an unchanged vertex. The threshold may also be reversed separately on any coordinate, for instance to minimize errors, in which case use the corresponding error rate.

For each gate allow a union of $`K_g\ge1`$ affine spaces of dimension at most $`d_g`$ covering all vectors $`v_g(A,C)`$ after subtraction of arbitrary functions of either whole bank separately. One can take the trivial cover $`K_g=1,d_g=d`$. For unused gates use one point if the row is discarded from the test. For every $`0\lt x\le1`$, with $`H_2`$ here denoting binary entropy,

```math
 \boxed{\displaystyle
 L\big(1-H_2(\epsilon)-\log_2(1+x)\big)
 \ \le\ 4\sum_{g:L_g\gt0}\big(\log_2 K_g+d_g\log_2(1/x)\big).}               \qquad (15)
```

In particular if $`\epsilon\le1/2-\gamma`$ for fixed $`\gamma\gt0`$, choose $x$ a sufficiently small positive constant. Then

```math
               \sum_{g:L_g\gt0}(\log_2 K_g+d_g)=\Omega_\gamma(m^2\min(t,q)).
```

At balanced sizes this gives $`\Omega(n^3/\log n)`$ physical gates for polynomially many lines per gate. Average cost $`o(n/\log n)`$ forces a gain over $`D\log D`$. Conversely, for a graph with $`O(D\log D)`$ gates and even polylogarithmic average cost, **every** reference, matching and assignment as above has error $`1/2-o(1)`$ after optimal reversal. This is a quantitative alternative, without an assumption that perturbations add gate by gate.

### Counting proof

Four choices of pieces cover $`R_g`$ by at most $`K_g^4`$ pieces each of dimension at most $`4d_g`$. Each piece has at most $`\sum_{j\le 4d_g}\binom{L_g}{j}`$ threshold patterns. Indeed each of $`L_g`$ affine hyperplanes splits only regions which also meet the new hyperplane, giving the binomial recurrence by induction on the count and dimension. Constant tests add nothing. Move each threshold a sufficiently small amount to the strict side to realize the same decisions with no ties on the finite list of points. Compare [Stanley, Proposition 2.4](https://sites.math.duke.edu/~ezra/PCMI2004/stanley.jcp.pdf#page=23) for the general-position count. Weighting by $`x^j`$ bounds the number of patterns by $`K_g^4 x^{-4d_g}(1+x)^{L_g}`$.

A uniform subset has $`L_g`$ bits of entropy. The predicted bits together with the vector of errors determine it. Thus its entropy is at most the log count of patterns plus the sum of the binary entropies of individual error probabilities. Sum over gates and use concavity to bound the latter terms by $`L H_2(\epsilon)`$. This proves (15). It is the finite converse for a binary source and Hamming loss, compare [Cover and Thomas, Theorem 13.3.1](https://static.ias.edu/pitp/archive/2012files/Cover_and_Thomas_Chptr13.pdf#page=7). There is no independence hypothesis on the decoded coordinates, errors, coefficients or settings used at different gates.

## Exact cases and paid changes of continuation

If $`R_g(A,C)_{ij}`$ depends only on the new rows $`a_i,c_j`$ for each assigned triple $`g,i,j`$, the normalized readings in (14) are exactly the desired bits. This holds, for example, if the adjoints on every winner depend only on that vertex, even allowing extra additive responses from the two banks separately. Only the mixed part is being tested. The projection of the four-corner cover then contains an entire binary cube after diagonal scaling. Projection to independent coordinates gives at most $`2^{4d_g}`$ cube vertices per piece, hence

```math
                    L_g\le4(\log_2 K_g+d_g).                              \qquad (16)
```

There is a bounded dependence extension. For each assigned coordinate at a gate suppose it can additionally depend on at most $w$ **other assigned bits** of its joint test, with all unassigned rows held at the reference. Draw an arc from the coordinate to each of these other bits. In every induced subgraph the average undirected degree is at most $`2w`$. Greedily deleting a minimum-degree vertex and its neighbors retains an independent set of size at least $`L_g/(2w+1)`$. Freeze the remaining bits at zero. Apply (16) on this set, losing at most the factor $`2w+1`$. Alternatively an error budget in (15) can handle arbitrary dependencies.

To price continuation changes directly, fix one genuine continuation **somewhere** for each binary vertex appearing in the tests. This gives auxiliary coefficient rows $`\tilde v_g`$ using that one choice for every occurrence of the same vertex. They need not be compatible with the price of every occurrence. Apply $`Q^\top L_E=M`$ from [equation (3)](crossed.md) to these gradients alone. For each destination the same diagonal-minor argument now applies with the fixed raw rows of $`L_E`$ and the auxiliary $`\Delta\delta`$ rows of $`\tilde Q`$ in place of the two-slot rows. One may also eliminate the $`D-e`$ pivots by (5). The new assignments need not be the strict reference assignments. Each auxiliary entry is local in the two rows by construction. For covers of the actual rows of $Q$ and their changes $`\tilde Q-Q`$ by $`(K_g,d_g)`$ and $`(K_g',d_g')`$ respectively, still modulo separate functions, (16) on these auxiliary assignments gives

```math
           4\sum_{g\in T}(\log_2 K_g+d_g+\log_2 K_g'+d_g')\ge L .            \qquad (17)
```

Here $T$ is the set of nonpivot rows, or all gates without elimination. Indeed the two menus add by multiplying counts and adding dimensions. Changes satisfy $`L^\top(\tilde Q-Q)=0`$ at every setting. This is an alternative charge valid for arbitrary changes, without treating auxiliary coefficients as actual reverse witnesses at the tested ties. The [square example](https://github.com/amcnamara/research-complexity/blob/9087907f83b202199f596ee833d80ce5690688dc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/order-span/controls.md#a-change-of-continuation-with-identical-winning-vertices) shows why one cannot assert zero cost for such changes. In (15) there are no auxiliary continuations at all.

The open problem is to limit the simultaneous losses and the sizes of the response covers on a competitive redesign. In particular (15) allows failures on half the assignments. The [control](control.md) shows why converting the mixed dimension of the table by itself to a gate lower bound would miss the allocation in (12).
