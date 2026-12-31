# It suffices to test almost invisible singleton projections

**FOURIER · reduction for both balanced lower targets.** A counterexample at either sign threshold could be taken to have all its columns sparse and nearly perpendicular to the singleton space. The same would hold for **every** sufficiently sparse linear combination, even allowing a polynomial number of translations. The whole singleton space would still lie in the span. This reduces the range of cases needed for a lower bound. It does not establish one.

## Quantifiers

Write $`\mathcal H`$ for all vector linear functions on $u$ uniform signs with $u$ outputs. The lists have length at most $`u^3`$, span containing $`\mathcal H`$ and mean vector activity $s$. Let $`P_1`$ denote singleton projection and $`p_f`$ the probability of a nonzero vector as in [the first proof](proof.md). Use either target

```math
             F(u)=u^2/\log_2 u \quad\text{or}\quad F(u)=u^{3/2}.
```

Fix any constants $`a,b\gt0`$, $`0\lt\delta\lt1/2`$, and any function $`\epsilon(u)\gt0`$. The uniform estimate $`s=\Omega(F(u))`$ on **all** such lists is equivalent to the same estimate restricted to the following lists.

1. The columns are independent, odd and each has activity at most $`\delta`$.
2. In each component of $f$ allow arbitrary linear combinations of all scalar components of all listed functions at up to $`k=\lceil u^a\rceil`$ fixed sign translations, independently per component. Require for every such $f$

```math
 \begin{aligned}
 \|P_1 f\|^2 &\le 2p_f\|f\|^2,\\[0pt]
 \|P_1 f\|^2 &\le \epsilon(u)p_f\|f\|^2
                  \qquad \text{if }p_f\le 1/2-u^{-b}.
 \end{aligned} \qquad (13)
```

These inequalities concern the resulting function regardless of the size of any synthesis coefficients. A dense change of basis can change the activity of the generating list, but cannot change the permitted spaces of combinations. Condition 1 asks only for the exhibited sparse basis. Exact zero in place of $`\epsilon(u)`$ is impossible for large $u$ since then every exhibited column would have zero singleton projection.

## Construction

Start at side $n$ with an arbitrary full list of mean $`s_0`$. Fix an integer $h$ so large that

```math
        K=2^h,\qquad (1+h+\tbinom h2)/K\le\delta .
```

Let $`t=2K`$, $`m=tn`$, $`q=\lceil C\log_2(2m)\rceil`$ and $`u=m+q`$, with a sufficiently large constant $C$ depending only on $a,b$. Replicate the old list on each of the $`t^2`$ blocks of $n$ input signs and $n$ output positions, padding the outputs with zeros. The result contains all $`m^2`$ products of one input sign and one output basis vector. Replace each function by its odd part, costing at most twice the mean and preserving all these products. Add the $`mq`$ coordinate products for the extra outputs on the old signs.

As before take representatives with first sign positive, using a base word on the old chart to index the other $`m-1`$ signs by subsets $S$. Let $`y\in\{-1,1\}^q`$ be the extra signs. A scalar table has the form

```math
                  z_0(S)+\sum_{l=1}^q y_l z_l(S).
```

Each list column so far uses only position zero. Add $`qu`$ extra sign-coordinate products, each using one of the other positions with constant coefficient. Extend every table oddly on all signs. From now on split **every** column into its $K$ pieces according to the first $h$ membership bits of $S$, setting the table zero off its piece. This preserves sums of whole columns and does not increase activity.

At each $S$ of size at least two choose two distinct elements $i,j$ by a fixed rule. Replace the discrepancy in (3) by the local mixed difference

```math
  (D_0 z)(S)=z(S)-z(S\setminus\{i\})-z(S\setminus\{j\})
                              +z(S\setminus\{i,j\}) .
```

Use zero below size two. For each $`l\ge1`$ use $`(D_l z)(S)=z(S)-z(S\setminus\{i\})`$ on each nonempty set, taking one fixed member $i$, and zero at the empty set. The choices depend on the subset alone. By induction on size the first kernel consists of exactly the affine tables, the others of constant tables. For instance subtract the affine interpolant on the empty set and singletons and use the equation at each larger set. Thus these kernels jointly describe precisely the restrictions of the singleton functions in all $u$ signs.

Use the same scalar transformation in every output, adding

```math
                 M\sum_{l=0}^q r_{S,l}(y)(D_l z_l)(S)                 \qquad (14)
```

to each table before odd extension. The added terms cancel identically on every singleton, since the transformation is linear and the split pieces sum to the old table. All columns are odd. A split column can be active only where the prefix differs from its specified pattern in at most two bits. This proves the individual support bound independently of $M$.

Length is at most $`K(t^2n^3+mq+qu)\le u^3`$ eventually since $`K/t=1/2`$. At each request the old part after splitting and (14) can use only the pieces seen at the four locations in $`D_0`$, including $S$ itself. The extra sign columns use at most two locations each. Averaging the base word uniformly, each location at fixed $S$ gives a uniform chart word. Some fixed base therefore gives

```math
                  s\le4(2t^2 s_0+mq)+2qu .                        \qquad (15)
```

For a worst budget take the old worst cost in place of $`s_0`$, with no base averaging. This counts each active vector once. No observation is free. Delete dependent columns, which can only improve these bounds.

## Uniform choice for all sparse combinations

Use the [independence argument for the extra signs](proof.md#functions-of-the-extra-signs) indexed now by $`(S,l)`$. Put

```math
            k'=(q+1)k,\qquad \rho=\min(1/16,u^{-b}/2).
```

Require independence modulo affine functions on every subset of the extra cube of density at least $`\rho`$ for every set of up to $`k'`$ distinct translated tags. The proof there needs only $`\rho 2^q\gt(q+1+k')(k')^2`$. For example $`C=10+4a+2b`$ suffices eventually, since $`u\le2m`$ and the right side is $`O(u^{3a}\log^3 u)`$.

For clarity take a scalar combination of shifts and merge equal translations, replacing negative first signs by oddness. Each translated summand has a table as above plus (14), now evaluated at $`(S_g,b_g\cdot y)`$. Translation of the chart is symmetric difference with a fixed set. At fixed $S$ the pairs of tag index and tag translation $`((S_g,l),b_g)`$ are distinct over $g,l$. The term without tags is affine in $y$ on each row. The translated tags are orthogonal to all such functions, since the space of affine functions on $y$ is invariant under sign translations.

For any unit sequence at a fixed size with $`M\to\infty`$, pass to a subsequence with fixed translations and support $T$. As in [the limit argument](proof.md#taking-the-limit-without-assuming-bounded-coefficients), the tag part is bounded and converges along a subsequence. Independence forces all its coefficients bounded. Hence every $`D_l z_{g,l}`$ tends to zero. The distances of the old tables to their respective kernels tend to zero, by finite dimensionality at this size. The untagged part is bounded by orthogonality and limits along a subsequence to a linear function $`h_*`$ of all signs. We now have just the situation of that argument. It gives the first bound of (13) for sufficiently large finite $M$.

### A finite estimate for the second bound

Fix the tags, and let $`R`$ bound the norm from the maximum absolute entry of a row to the maximum absolute **tag coefficient** when decomposing that row as an affine function plus at most $`k'`$ of the translated tags. Such an inverse bound exists by independence on the whole extra cube and finiteness. It depends on the chosen tags and size, never on the original list or on $M$.

For a scalar $f$ as above let $T$ be its support in the chart times the extra cube. For each row with complement density at least $`\rho`$ all the tag coefficients vanish by independence on that complement. Consequently the untagged part $W$ vanishes on at least

```math
              1-\Pr[T]-\rho\ \ge\ 1/2+u^{-b}-\rho\ \gt\ 1/2
```

of all sign words when $`p_f\le1/2-u^{-b}`$. Odd extension preserves this density. Everywhere, each translated table has discrepancies bounded by $`R\|f\|_\infty/M`$ because its discrepancy times $M$ is the corresponding tag coefficient. Subtract from each zero-position table its affine interpolant on the empty set and singletons, and from each other table its value at the empty set. By induction the remaining entries on sets of size $l$ have magnitude at most $`4^l R\|f\|_\infty/M`$. Indeed each recurrence adds one error and at most three earlier magnitudes. The removed parts give a linear function $H$ on the full cube after translating and summing. Thus

```math
        \|W-H\|_\infty\le E= k' 4^m R\|f\|_\infty/M .
```

Every coordinate has an edge with $W$ zero at both ends by the strict majority just shown. Taking differences bounds each coefficient of $H$ by $E$. Every singleton coefficient of $f$ equals that of $W$ by tag orthogonality, hence is at most $`2E`$ in magnitude. For nonzero $f$ use $`\|f\|_\infty\le2^{u/2}\|f\|`$ and $`p_f\ge2^{-u}`$. A sufficient choice for the second bound alone is

```math
           M\ge 2\sqrt u\, k' 4^m R 2^u / \sqrt{\epsilon(u)} .
```

Increase $M$ further if necessary for the first bound. Sum over scalar components, using the vector support probability as the upper bound on each component's probability. The proof does not assume a conditioning bound on the supplied list. No uniform restriction on $M$ across sizes is needed.

## Consequences and exact loss

If there were an unbounded sequence with $`s_0=o(F(n))`$, then $`u=\Theta(n)`$ and (15) would give $`s=o(F(u))`$ on an unbounded sequence satisfying both restrictions, since $`n\log n=o(F(n))`$. The opposite implication is immediate by inclusion. The base construction applies equally to the sign blocks and to the sign list from the checked grid, preserving their $`O(n^2/\log n)`$ rate. For an actual grid lower bound only the implication from sign lower bounds is used, by [complementary subtraction](../../../../TRANSFER.md#b-the-direct-implication-for-the-original-grid). No converse grid construction is needed here.

Equivalently fix $`0\lt\alpha\le1`$. For each full list consider the infimum of $`\sum_f p_f\|f\|^2`$ over finite families of the allowed translated combinations having lower frame bound one on some subspace of dimension at least $`\alpha u^2`$ in the singleton space. Then

```math
 \begin{aligned}
 &\text{a uniform upper bound on this infimum of order }s\,u^2/F(u)\\[0pt]
 &\hspace{30pt}\Longleftrightarrow\quad s=\Omega(F(u))
                  \text{ uniformly for all balanced full lists.}
 \end{aligned} \qquad (16)
```

Indeed the pair frame always costs $`u^2/2`$. In the other direction, on the restricted examples alone (13) forces the infimum to be at least $`\alpha u^2/2`$. Apply the reduction just proved. No polynomial total energy bound or conditioning premise is needed for (16). The allowed price factor for matching is therefore logarithmic, and for the milestone it is $`\sqrt u`$. The argument identifies the missing upper bound. It gives no proof of that bound by selecting a family.

In particular normalized basis vectors with arbitrarily tiny total singleton mass can still have exact full survival. One cannot pass to the limit in that basis and assume that the rank of its span survives. The challenge is to price the nearly dependent combinations that carry the entire exact kernel.
