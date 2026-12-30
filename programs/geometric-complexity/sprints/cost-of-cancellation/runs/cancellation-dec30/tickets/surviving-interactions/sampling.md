# Recovering positions from local equations

The equations in [the reduction (8)](transfer.md) can depend on the order in a complicated way inside each small space. Counting all their possible coefficient words would lose an exponential in block length. Instead sample **left labels** to find equations that usually remain true, then sample **right thresholds** to pay for the few errors. The same equations may be dense on both sides.

## Statement

Use (1) with $`t,p,q`$ proportional to $`n`$, $`a=tp`$, $`d=t(q-1)`$. Write $`\mathcal H`$ for any finite deterministic information on the uniform order $`u`$. It fixes a list of real linear spaces $`R_I`$ of triples $`f=(x,b,c)`$ from the reduction. For each order suppose

```math
 \sum_I \dim R_I \le G,\quad
 \dim R_I\le k,\quad
 \dim\sum_I J\{f\in R_I:fW_u=0\}\ge d-e_u.                                \qquad (9)
```

Here $`J_j f=c_{:j}-c_{:,j+1}`$ for $`1\le j\lt q`$, with $`J`$ stacking those columns. The list can vary with the information and $`e_u\ge0`$ can vary arbitrarily. No graph structure is needed in this statement. Write $`\bar e=\mathbb E e_u`$, $`L=\lceil\log_2 n\rceil`$. For any integer $`L^3\le b_*\le q`$ and all sufficiently large $`n`$,

```math
 a\log_2(q+1)
 \le H(\mathcal H)+a\log_2(b_*+1)
       +O\left(a+\bar e L+\frac{kG L}{b_*}\right).                      \qquad (10)
```

The constants depend only on the balance bounds. In fact $`kG`$ can be replaced by $`\mathbb E\sum_I(\dim R_I)^2`$. All probabilities in the proof are for counting. The information need not be computable by the graph. No real-valued coefficients are transmitted.

## Left labels in doubling batches

Give both sides of the count an independent uniform permutation of the $`p`$ left labels. Use nested prefixes ending with all $`p`$ labels, obtained in reverse by replacing the current size by its floor half until first reaching size at most $`p/L`$. Thus the first size is $`\Theta(p/L)`$ and each subsequent batch has size $`m`$ equal to the previous prefix size $`s`$ or $`s+1`$. Supply all $`t`$ positions at each left label in the first prefix. This costs $`O(a)`$ bits.

At the start of each subsequent batch, all the positions on the prefix $`S`$ are known. For each block form the space

```math
 K_I(S)=\{f\in R_I:(fW_u)_{lj}=0\text{ for all }l\in S,\ 1\le j\le q\}.
```

Each condition depends only on the positions of its own $`l`$. This space is determined by what is known, and contains the full kernel in (9). Call $`l`$ in the next batch bad for $`I`$ if $`K_I(S\cup\{l\})`$ is strictly smaller. No update is made until the entire batch has been described.

Fix $`u`$ and $`I`$. Let $`v_s`$ be the expected drop in dimension when going from a uniform prefix of length $`s`$ to one of length $`s+1`$. The drops are nonincreasing. Indeed for a prescribed next label, the drop is the rank of its linear tests on the previous kernel. Enlarging the prefix only shrinks that kernel. In the random permutation, moving the label at position $`s+2`$ just ahead of the one at $`s+1`$ compares the two expectations. Also $`\sum_{s=0}^{p-1}v_s\le\dim R_I`$. The expected number of bad labels in the batch is at most $`m v_s`$, by exchangeability and the unit drop on a strict decrease. Charge it to the indices $`\lfloor s/2\rfloor,\ldots,s-1`$. Their number is $`\lceil s/2\rceil`$, each with drop at least $`v_s`$ in expectation. Since $`m\le s+1`$ and $`s\ge1`$, a factor three suffices. These index intervals are disjoint across batches by construction. Hence

```math
 \mathbb E\sum_{\rm batches}\sum_I
     (\dim R_I)\#\{l\text{ bad for }I\}
 \le 3\sum_I(\dim R_I)^2.                                                \qquad (11)
```

This expectation conditions on the order point and its information. Hence even spaces chosen after seeing the entire order are allowed, provided the information fixes them before the independent permutation.

## Assigning equations to thresholds

For a batch take a basis of each $`K_I(S)`$ and stack the rows $`J f`$ of all these basis elements. Use any fixed deterministic conventions throughout. By (9) the rank $`h`$ is at least $`d-e_u`$. Pick a nonsingular minor of size $`h`$. Its columns fall into $`q-1`$ groups according to $`j`$, of sizes $`h_j`$. Expand the determinant in these column groups. The expansion partitions the chosen rows into sets of sizes $`h_j`$, with one term per partition up to its sign, each the product of the corresponding determinants. Some term is nonzero. Thus **each chosen row is used exactly once**, and the rows assigned to $`j`$ have $`h_j`$ independent $`J_j f`$ vectors. This includes the empty minor convention. Put $`\delta_j=t-h_j`$, so $`\sum_j\delta_j=d-h\le e_u`$ in each batch. The chosen rows, allocation and deficits are all determined by the prefix and $`\mathcal H`$.

Define $`\xi_{il}^j=\mathbf1\{u_{il}=j\}`$ and $`a_l^j=A^j_{:l}`$. If the assigned row $`f`$ for $`j`$ comes from a block for which $`l`$ is good, subtract the two zero coefficients of $`fW_u`$ at $`(l,j)`$ and $`(l,j+1)`$. This gives

```math
 (J_j f)^\top a_l^j
   = x_{l,j+1}-x_{lj}+\sum_i(c_{i,j+1}-b_{il})\xi_{il}^j.                \qquad (12)
```

This is the role of adjacent right inputs. A direct selector-left skip contributes only at the exact threshold. Replacing it by zero without the last correction can give a wrong equation.

Choose a further independent uniform residue modulo $`b_*`$. Retain just the internal thresholds $`j\in\{1,\ldots,q-1\}`$ in that residue. Supply a list of all triples $`i,l,j`$ at retained thresholds where $`\xi_{il}^j=1`$. Its expected length is at most $`a/b_*`$. For each retained $`j`$ supply the pairs consisting of an assigned row index and a batch label $`l`$ bad for that row's block. The row can be numbered within its $`h_j\le t`$ choices. Call these pairs errors, even if (12) happens to be true. By disjoint assignment and (11) the expected total number over retained thresholds is at most $`3kG/b_*`$. All these lists, including their locations, cost $`O((1+(a+kG)/b_*)L)`$ bits in expectation. For instance give the list lengths and the entries in fixed-size fields. Equivalently use a continuation bit per entry. Only polynomially many possible addresses are needed, independently of $`G`$.

## Repair of missing equations

At each retained threshold $`j`$, let $`V_j`$ be the kernel of the $`h_j`$ assigned rows of (12) on the selector space $`\mathbb R^t`$. Thus $`\dim V_j=\delta_j`$. For the label $`l`$ omit all its error rows, giving $`V_{jl}\supseteq V_j`$ of dimension at most $`\delta_j+\eta_{jl}`$ where $`\eta_{jl}`$ counts these errors. The right sides in (12) are known. Hence the possible $`a_l^j`$ differ by elements of $`V_{jl}`$.

Append endpoints zero and $`q+1`$, where the threshold vectors are respectively all zeros and all ones, with kernels, errors and deficits zero. Between two successive retained endpoints $`j\lt j'`$ the difference $`a_l^{j'}-a_l^j`$ is the indicator vector of positions in $`[j,j')`$. These bins have length at most $`b_*+1`$. For the difference use

```math
 V=V_j+V_{j'},\qquad V_l=V_{jl}+V_{j'l},\qquad
 \dim V\le\delta_j+\delta_{j'},\quad
 \dim V_l-\dim V\le\eta_{jl}+\eta_{j'l}.                               \qquad (13)
```

Select $`\dim V`$ coordinate indices injective on $`V`$, using a nonzero full minor of a basis. They are common to the batch. On $`V_l`$ their remaining kernel has dimension at most $`\eta_{jl}+\eta_{j'l}`$ by rank-nullity, so that many additional coordinates, chosen for this $`l`$, give injection on $`V_l`$. Send the extra binary entries of the difference literally. This costs at most twice the total number of errors. The **common** coordinates are sent as sparse rows as follows.

With probability $`1-o(1/L^2)`$ for uniform $`u`$, simultaneously for every batch of size $`m`$, selector and interval of at most $`b_*+1`$ positions, at most $`C m b_*/q`$ of its left labels occupy that interval, for an absolute constant $`C`$. Indeed conditional on the permutation each count is a binomial with mean at most $`2m b_*/q`$. For $`z=\lceil C_0 m b_*/q\rceil`$ the probability of at least $`z`$ is at most $`\binom mz(2 b_*/q)^z\le(2\mathrm e/C_0)^z`$ when $`z\le m`$, and zero otherwise. Take $`C_0\gt 4\mathrm e`$ and increase $`C`$ for rounding. Since $`m b_*/q=\Omega(L^2)`$, a union bound over polynomially many tests suffices. Pay one bit for a failure flag and on failure send the entire order at cost $`O(aL)`$, negligible in expectation. This argument uses the **unconditional** grid distribution. It does not assume a uniform distribution given $`\mathcal H`$.

On success each selected common coordinate is specified by listing its occupied labels in the batch, at cost $`O((m b_*/q)L)`$ bits. For a fixed order and permutation, the expected sum of retained deficits in the batch over the independent residue is at most $`e_u/b_*`$. Each deficit is used at most twice. Summing the costs for the common coordinates over the batches, of total size at most $`p`$, gives expected cost

```math
 O\left(\sum_{\rm batches}\frac{m b_*}{q}L\frac{\bar e}{b_*}\right)
     = O(\bar e L).                                                       \qquad (14)
```

The known equations and sent coordinates determine each difference uniquely by (13). There is always an actual solution. Consequently the entire list of bins is known for every position. An offset within that bin uses at most $`\lceil\log_2(b_*+1)\rceil`$ more bits per position. Only then proceed to the next batch.

Given the information and the independent permutation and residue, these discrete messages are unambiguous and can be read in prefix form. Their mean length bounds the conditional entropy from above. Adding $`H(\mathcal H)`$ gives (10), since the two independent choices leave the entropy of the grid unchanged. This is a counting argument even with arbitrary fixed real coefficients. It makes no computational claim about recovering unknown inputs.

## Consequences for one graph

Take $`\mathcal H=(T,T')`$ from (7). For $`k\le G`$, set $`h=H(T,T')`$. By (10),

```math
 h+\bar e L=O(a)
 \quad\Longrightarrow\quad
 G=\Omega\left(\frac{aq}{k L}\right).                                    \qquad (15)
```

To see this, round $`\max\{L^3,kGL/a\}`$ up to $`b_*`$. If this exceeds $`q`$, the conclusion follows immediately for large sizes. Otherwise (10) gives $`\log_2(q+1)\le\log_2(b_*+1)+O(1)`$. Thus $`b_*=\Omega(q)`$, which cannot come from $`L^3`$. For $`G`$ polynomial, (7) gives the sufficient condition

```math
 H(T)=O(a),\qquad \mathbb E r=O(a/(k+L)).
```

For larger than polynomial budgets the lower bound is automatic once $`G\ge aq`$. The actual pivot space can be much smaller than the interaction rank. For polylogarithmic $`k`$ this gives the stretch scale. In particular for $`k=\Theta(\log n)`$ the rank allowance is still $`O(D/\log n)`$. The exponential local word count in the earlier [equal-weight bound (29)](../interval-entropy/condition.md) would lose a polynomial at this length. The hypotheses here involve the generic test and retain the tied equations.

More generally, if $`h\le(1-\epsilon)a\log_2(q+1)`$ for fixed $`\epsilon\gt0`$ and $`\bar e=o(a)`$, the same choice gives $`kG\ge(a/L)q^{\epsilon-o(1)}`$. Thus at $`G=O(D\log D)`$ for polylogarithmic $`k`$, any record $`T`$ saving a fixed fraction of the bits requires $`\mathbb E r=\Omega_\epsilon(D\log n/(k+\log n))`$, by (7) and (10). This condition concerns the graph surviving substitution, even if the original graph has dense skips that disappear upon substitution.

[Sample.lean](Sample.lean) checks the nonsingular row assignment `assignRows` by multilinearity, the raw correction `hitCorrection` and the local bound `halfCharge` in (11). The reduction from actual gradients, conditioning, sampling expectations and the overall encoding argument are hand proofs.
