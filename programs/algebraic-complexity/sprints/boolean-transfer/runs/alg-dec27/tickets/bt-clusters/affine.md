# One substitution can fail under unused-data symmetry

A linear combination of substituted copies of a single output gives the [permanent reduction](projection.md). Can those copies always be replaced by one affine substitution? We give a counterexample **conditional on eventual superpolynomial real arithmetic complexity of the permanent**. The implication to a small arithmetic circuit below is unconditional.

Fix either encoding, a sufficiently large graph from the family and any $`0\lt\epsilon\le1`$. There is a decomposition with $`2n`$ accessible nonnegative outputs satisfying singleton support, address independence on injections and unused-data symmetry on collisions. For these outputs, if one affine substitution of a single output gives a nonzero scalar multiple of $`\mathrm{per}_k`$, that permanent has an arithmetic circuit of size polynomial in $K$ and $k$. The polynomial is uniform in the chosen shares and in the substitution. Hence under the [external exact lower bound, characteristic zero](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Computability/VPVNP/Separation.lean#L31-L38), this is impossible for $`k=\Omega(\sqrt m)`$ on large members. This is a statement about the **designated outputs**. It says nothing against interpolation, or taking a different decomposition. The example has no small total size guarantee.

## Choosing the collision values

Take a vertex order and two copies of each singleton summand in [the partition construction](clusters.md#exact-degree-via-ordered-partitions). On injections give each copy half of that summand. For its vertex $v$ the result vanishes unless $`B_v=1`$ and is a linear combination of a constant and at most three edge characters.

On a fixed colliding raw tuple let $D$ be the set of addressed data locations. An orbit is specified by this tuple, a bit pattern on $D$ and the Hamming weight outside $D$. The count $C$ is constant on that orbit. Mark both copies at each vertex whose extended violation is one on that pattern. At least one vertex is violated since the product of all extended vertex signs is $`-1`$. If $`C=\epsilon`$ set all outputs to zero there. Otherwise split $`C-\epsilon`$ into strictly positive real shares among the marked copies, independently across orbits. Unmarked copies get zero. This even imposes singleton support on collisions. The resulting symmetric tables have exact nonnegative circuits by weighted expansion.

For each particular output, call the orbits where it receives positive shares active. Its vector of active shares varies over an open box, since the other copy can always absorb a variation on that orbit. We now select shares making a simultaneous rank bound hold for every output.

## A rank bound for any successful substitution

Substitute affine polynomials in $`k^2`$ matrix entries $W$ at all $`2K`$ input variables. Include the nonzero proportionality scalar in a list of
$`P=2K(k^2+1)+1`$
parameters. Only $`1\le k\le K`$ need be considered by total degree. An **orbit column** is the polynomial after substitution for the indicator of that orbit. A polynomial here is viewed as a vector over $\mathbb R$ in the ordinary monomial basis in $W$ of degrees up to $K$.

We can choose shares such that at every substitution giving the claimed multiple of the permanent, the active orbit columns span dimension at most $P$. To see this, fix an output and $k$, and let $L$ be the number of active shares. The equation for the image is linear in those shares, with known injection part and right hand side once the parameters are fixed. All coefficients are polynomial in the parameters over $`\mathbb Q(\epsilon)`$.

If the rank exceeds $P$, choose a nonzero minor of order $`P+1`$. Cramer's rule expresses the corresponding $`P+1`$ shares rationally in the $P$ parameters and the remaining $`L-P-1`$ shares. Thus the full vector of $L$ shares satisfies a nonzero polynomial relation over $`\mathbb Q(\epsilon)`$, depending on the chosen minor. Indeed $L$ rational functions of at most $`L-1`$ variables are algebraically dependent. To see this by counting, clear a common denominator to power $d$ in all products of at most $d$ functions with repetition. There are order $`d^L`$ such formal monomials, and the cleared polynomials have degree $`O(d)`$ in $`L-1`$ variables, a space of dimension $`O(d^{L-1})`$. The resulting relation holds wherever that minor is nonzero. Identically zero minors are irrelevant.

There are finitely many minors, outputs and possible orders at this length. Eliminate one share per positive orbit using the fixed total there. Each bad relation remains nonzero in these joint coordinates because its own output's active shares range over an open box. A finite union of proper polynomial zero sets misses a point of the open product of simplices. Choose such a point. Rational shares are possible at rational shifts by density. This argument allows substitution constants chosen **after** observing the shares.

Fix a successful substitution. Write $H$ for the real span of its active collision orbit columns. Since $`\dim H\le P`$, the entire collision part is a linear combination of at most $P$ of these columns. Each is cheap. It is the product of the raw word factors, the addressed data factors, and one coefficient of the product of affine data pairs on the unused positions with a marker for bit one. That coefficient is computable with $`O(N^2)`$ arithmetic operations after forming the affine inputs, by successively multiplying linear polynomials in the marker. It remains to bound the injection part.

## When two other roles can collide

Write $`R_e(w)`$ for the product of the substituted selector entries for role $e$ with word $w$. A word is compatible if this is a nonzero polynomial. Write $`L_p^0,L_p^1`$ for the two substituted data inputs at $p$. No data pair is identically zero in both entries, since the output image is nonzero. Put

```math
M_p=\begin{cases}
L_p^0+L_p^1 & \text{if this sum is a nonzero polynomial},\\[0pt]
L_p^1 & \text{otherwise}.
\end{cases}
```

For any set $J$ of unused positions, the product $`\prod_{p\in J} M_p`$ is a linear combination of the weight columns on $J$. Indeed, in $`\prod_{p\in J}(L_p^0+uL_p^1)`$ take the coefficient of $`(u-1)^a`$ in the expansion about one, where $a$ counts the vanishing sums on $J$. Exactly these $a$ positions must supply the increment. This avoids dividing by zero free sums.

Suppose two distinct roles $e,f$ **outside the incident star of the owner** $v$ have fixed compatible words $`w'_e,w'_f`$ selecting the same position. Consider an injection contribution with compatible raw tuple $w$, a fixed pattern $\sigma$ on its addressed locations, $`B_v=1`$, and free summation over all unaddressed data. If it vanishes, discard it. Denote the two original positions by $p,q$ and the other addressed locations by $D_0$. Change only the two words to the fixed colliding choices, obtaining $w'$. Then

```math
\left(\prod_g R_g(w'_g)\right)
\left(\prod_{i\in D_0} L_i^{\sigma_i}\right)
\left(\prod_{i\notin D_0} M_i\right)\in H .
\qquad (8)
```

Indeed, the incident words remain distinct and violating, so one original vertex term and at least one pair term hold. Thus $`C\ge2`$, including at shift one. If the new common position lies in $`D_0`$, keep its pattern. Otherwise take the appropriate linear combination of its two patterns to supply its $`M_i`$ factor. Both are active since the incident pattern is unchanged. Use the weight-column observation on all remaining positions to prove (8).

To recover the original injection column from (8) multiply by the fixed rational function for that pair of original words and values,

```math
\frac{R_e(w_e)R_f(w_f)L_p^{\sigma_p}L_q^{\sigma_q}}
     {R_e(w'_e)R_f(w'_f)M_p M_q}.
\qquad (9)
```

All original unaddressed sums were nonzero since we discarded zero columns. The denominator is nonzero as a polynomial. There are at most $`4\cdot 2^{2\ell}`$ ratios, polynomial in $K$. In the field of rational functions in $W$, multiplication by each fixed ratio is a real linear map, so all the injection columns span dimension at most $`4\cdot2^{2\ell}P`$. The injection contribution is therefore a linear combination of at most that many **original injection columns**. Each such column is a product of affine inputs and sums of pairs. No division is used in the resulting circuit. We only used the ratios to bound the dimension.

## When all other roles are private

Otherwise, the sets of locations available to distinct roles outside the owner's star through compatible words are pairwise disjoint. Enumerate the at most $`2^{\ell\Delta_G}`$ word tuples at the star. Discard incompatible choices or repetitions, and exclude those pinned locations from all remaining choices. For a surviving tuple, the injection condition is automatic on the remaining private domains.

Compute the injection contribution separately for each of the at most four characters of the owner's injection table. On a role's private domain sum over its compatible words with their raw products. For a chosen word use the data pair sum at the selected location, or the difference for a sign in the character, and the ordinary pair sums elsewhere in that domain. Multiply these tables across domains, with the corresponding pinned factors and pair sums for unused positions. The cost is polynomial in $K$ and $k$ since $`2^\ell`$ is polynomial and the degree bound of the graph is fixed. No zero-sum division arises here either.

In both cases the entire image has polynomial binary arithmetic size. Removing the nonzero output scalar finishes the claimed implication. The obstruction to one substitution is compatible with [the upper reduction using multiple evaluations](projection.md#unused-data-symmetry), since the rank argument fixes a single common substitution for all orbit columns.
