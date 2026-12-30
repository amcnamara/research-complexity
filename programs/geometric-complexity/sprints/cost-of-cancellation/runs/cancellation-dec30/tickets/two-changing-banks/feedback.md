# Changing compensation on a fixed comparison class

**TENSOR · signed · author theorem.** In the [price derivative](crossed.md) the input includes the compensating prices $`-M_u X`$. Hence fixing some signs does not in general fix even the linear forms being switched. The following bound pays for a span of compensation directions, allows arbitrary changes of coefficients in that span and requires no inverse at any setting. The estimates are per class, with no charge for the same label in different classes.

## Statement

Use $`d=tq`$, $`e=m^2`$, $`r=tm`$, $`s=qm`$ as in [the table](crossed.md). Let $`\mathcal S`$ be any nonempty set of bank pairs, $`b=r+s-\log_2|\mathcal S|`$. Suppose that **on this set** one has

```math
     M_u=B_u+Z_u Y M_u,\qquad
     B_u\in\mathcal B\subseteq\mathbb R^{d\times e},\qquad
     Y\in\mathbb R^{w\times d}.                                            \qquad (20)
```

Here $`\mathcal B`$ is a fixed linear subspace, $Y$ has independent rows, and $`Z_u`$ is any $d$ by $w$ matrix. Both $Y$ and $`\mathcal B`$ may depend on the entire set. There is no size bound on any real coefficient. Write $`k=w+1\le\min(d,m)`$ and

```math
  c_k=-\log_2(1-4^{-k}),\qquad
  \rho=\left(1-\frac{b}{\lfloor m/k\rfloor c_k}\right)_+ .
```

Then

```math
   \boxed{\displaystyle
     \dim\mathcal B \ \binom{e}{w}\ \ge
            \rho(d-w)\binom{m}{k}^{\!2}.}                                 \qquad (21)
```

In particular at balanced sizes and bounded $w$ the price in fixed directions is $`\Omega(n^4)`$ for $`b=o(n)`$. It suffices to have one such class. For example a joint record on uniform bank pairs with entropy $`o(n)`$ has one by the mean of the negative log probabilities. The [walk test](cells.md) allows much larger deficits for the different cost it measures.

## Proof

Regard each row of $`M_u`$ as a vector in the input dual $V$. Put $`\omega_u`$ equal to the exterior product of the $w$ rows of $`Y M_u`$, with the empty product equal to one. Wedge **each row** of (20) on the left by $`\omega_u`$. Every correction row disappears, including at settings where $`\omega_u=0`$. Thus the matrices of alternating products have span at most $`\dim\mathcal B\binom{e}{w}`$ by bilinearity. No coordinate of $`\omega_u`$ is divided out.

For the lower bound choose $w$ pivot columns of $Y$ indexed by distinct destinations $`p_1,\ldots,p_w`$. For each further destination $p$ append the corresponding coordinate row to $Y$. For data index sets $`I,J\subseteq[m]`$ of size $k$, match them in increasing order. Take the determinant of the product of the appended matrix with $`M_u`$ restricted to those $k$ matched input coordinates. This is a scalar coordinate of the wedged table. There are

```math
              L=(d-w)\binom{m}{k}^2
```

such scalar functions. Each is a squarefree polynomial with one bit from each left column in $I$ and one bit from each right column in $J$ in every monomial. In fact each matched input column of $`M_u`$ is the vector of pairwise products of the two corresponding bank columns.

These polynomials are independent on the full cube. Set every column outside $`I,J`$ to zero. In the matched columns put pairs of binary unit vectors giving the destination units $`p_1,\ldots,p_w,p`$ in order. Only the chosen polynomial is nonzero, with value the pivot determinant up to sign. In particular we are using that **both** banks may vary with their original allocation to the input columns.

Let $a$ be the dimension lost by restricting this function list to $`\mathcal S`$. Take a basis of the vanishing combinations with distinct leading monomials for a fixed graded monomial order. This is ordinary row elimination in a polynomial basis. For a given pair $`I,J`$ there are at most $`d-w`$ such pivots, since projecting the polynomial space onto the monomials in that group has rank $`d-w`$. Thus at least an $a/L$ fraction of the pairs have a pivot. Independently permute the left and right data columns and take consecutive disjoint blocks of size $k$, pairing blocks in order. Each block pair is uniform. Some choice hits at least $`\lfloor m/k\rfloor a/L`$ occupied pairs. Take one pivot per hit. Their bit supports are disjoint.

For completeness, any squarefree monomial divisible by a selected pivot reduces on $`\mathcal S`$ to earlier squarefree monomials. Multiply the corresponding vanishing relation by the missing factors and use $`x^2=x`$. The order is multiplicative and replacing powers by first powers decreases degree. The surviving monomials therefore span all functions there, since the point indicators are polynomials. This is the cube case of the footprint bound, compare [Beelen and Datta, equation (4), page 3](https://arxiv.org/pdf/1706.02114#page=3). A uniform squarefree monomial contains a given pivot with probability $`2^{-2k}`$, independently across the selected disjoint supports. Hence

```math
        2^{-b}\le(1-4^{-k})^{\lfloor m/k\rfloor a/L},
        \qquad L-a\ge \rho L .
```

Row rank equals column rank on the finite evaluation table. This gives the required lower bound on the span of the wedged matrices.

## Application to one physical graph

Let $`I_*`$ be an antichain of maximum labels, meaning no directed path visits two of them. Suppose all signs **outside** $`I_*`$ are fixed on $`\mathcal S`$ in the chosen ternary records on the price subboxes. Choose a reference $`o\in\mathcal S`$. Resolve strict predecessors of any $`g\in I_*`$ by their common signs. On persistent ties their hinge derivatives on the subboxes are zero. Every predecessor is outside the antichain, so by substitution the gap derivative at $g$ has the form

```math
                    p_g^\top-y_g^\top M_u
```

with fixed rows on the data and selector-flag prices respectively. The other prices have zero derivative in $X$. Only the slopes need be fixed as functions of the two raw input blocks. The subboxes and the ambient continuations may all differ.

In [the first pairing with a fixed backward reference, (4)](crossed.md), labels outside $`I_*`$ contribute zero by equality of signs. At $`g\in I_*`$ the first forward slot is the displayed row times the positive-sign indicator. The second slot is its negative times the negative-sign indicator. For the two reference backward vectors $`v_{g,+},v_{g,-}`$ this gives

```math
 M_u=M_o+\sum_{g\in I_*}
 \left(\mathbf1_{\{\sigma_g(u)=+\}}v_{g,+}
       -\mathbf1_{\{\sigma_g(u)=-\}}v_{g,-}\right)
                   (p_g^\top-y_g^\top M_u).                                \qquad (22)
```

At a reference tie keep **both** possible vectors. At a strict reference at most one is nonzero. Use for $Y$ any row basis of the participating $`y_g^\top`$. For $`\mathcal B`$ take the span of $`M_o`$ and the fixed outer products $`v_{g,\pm}p_g^\top`$. If $`a_o`$ labels of the antichain tie at the reference, (21) implies

```math
     1+|I_*|+a_o\ \ge
          \rho(d-w)\binom m{w+1}^{\!2}\big/\binom{m^2}{w}.                  \qquad (23)
```

This counts a physical maximum once with at most two fixed directions. It is also valid with the left side replaced by one plus the sum, over the antichain, of the actual span dimensions of the two displayed outer products at each gate. More generally, (21) tolerates extra terms on the right of (22) lying in fixed subspaces per additional gate, at the cost of adding their dimensions on the left. That extension requires the same fixed input rows on the antichain or a separate proof of (20).

At $`w=1`$ the full-cube right side is $`(d-1)(m-1)^2/4`$. For $`w=o(\sqrt m)`$ the ratio of binomials on the right is asymptotic to $`m^2/((w+1)^2 w!)`$ by expanding the falling products. For example at balanced sizes, $`w\le (1-\epsilon)\log n/\log\log n`$ for fixed $`0\lt\epsilon\lt1`$ and $`b=o(\lfloor m/k\rfloor c_k)`$ still force at least $`n^{3+\epsilon-o(1)}`$ maxima.

The loss in this particular test is real. For $Y$ selecting one destination, fixing its whole left row to zero costs $m$ bits and annihilates $`\omega_u`$ throughout the class. One should then discard that direction. The bound does not assert such a loss for every other test. In the [two-stage product](control.md) the two switching stages lie on common paths, and holding the marker signs fixed already costs $s$ bits. A general graph need have neither a useful antichain with cheap outside record nor a small compensation rank on it.
