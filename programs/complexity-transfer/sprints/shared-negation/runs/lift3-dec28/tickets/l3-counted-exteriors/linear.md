# Simultaneous exterior counts on linearly many parts

**GUARD · reuse · candidate.** Keep the fixed [two laws and admissible matrix](slices.md). Write $`d=g-1`$, $`N=2M`$, $`c=2^{-16}`$. Choose any constants $`0\lt\eta\lt1`$ and $`H\gt0`$. There are fixed $`\delta_{\eta,H}\gt0`$ and $`a_\eta\gt0`$ with the following property at all sufficiently large orders. For any partition chosen after the laws into a raw set $A$ of at most $`cM/8`$ positions and at most $q$ cells each of size $`r_j\ge cM/(32q)`$, where $`1\le q\le\delta_{\eta,H}d`$, there is a coupling of the original sign-conditioned masks $`U,V`$ with

```math
 \begin{aligned}
       U\cap A &\subseteq V\cap A,\qquad
       X_j(V)-X_j(U)\ge (1-\eta)d r_j/N\quad\text{for every cell},\\[0pt]
       \Pr[\text{any failure}]&\le M^{-a_\eta d/q}\le M^{-H}.
 \end{aligned}                                                     \qquad (38)
```

Here $`X_j`$ counts ones in cell $j$. The guarantee holds with a separate coupling for each partition. The laws do not depend on the partition, the constants or the tests. This strengthens [the square-root result](scale.md). At linear scale the exponent is a fixed constant made as large as needed by reducing the fraction of cells. For every $`q=o(d)`$ the exponent diverges.

In particular every class in [the simultaneous comparison](joint.md#statement) has advantage at most the error in (38). Take arbitrary shared increasing processing of the raw bits of $A$ and of any number of clipped tests. A test forms a nonnegative linear combination of cell counts plus an increasing function of the raw pattern. Its free band may have width up to $`(1-\eta)d/N`$ times the sum of its cell coefficients weighted by their sizes. Every answer on the free band can depend arbitrarily on the entire input. The stated comparison follows because a one on $U$ forces a one on $V$ outside the exceptional event. For unit coefficients the width includes one for every nonempty union of cells by decreasing $\delta_{\eta,H}$. This gives all cutoffs on $`2^{\Omega_{\eta,H}(g)}`$ distinct exteriors at once, even with a linear number of additional raw bits available. By the membership partition, up to $`\lfloor\log_2(\delta_{\eta,H}d)\rfloor`$ arbitrary overlapping exteriors of size at least $`cM/2`$ also qualify, with a prescribed raw set of size at most $`cM/32`$ and the small cells absorbed there as in (17).

## Proof of (38)

Draw the raw patterns in $A$ as in [the quantile comparison](joint.md#coupling-counts-on-uniform-slices). Their true marginal distributions are coupled to nested patterns on uniform slices except with exponentially small error. In addition except with probability $`M^{-\Omega_\eta(d)}`$, the residual difference in weights divided by remaining length is at least $`(1-\eta/16)d/N`$. This includes the case of a very short raw set by the hypergeometric tail for the added ones. The starting difference lies in $`[0,d]`$ on success. It is enough to construct the rest conditional on each such pair of patterns. Every marginal completion uses its proper conditional law even on mismatches.

Refine cells to compare counts with [integer translations (31)](translations.md). Set $`w=\lceil32q/c\rceil`$. Split a cell of size $r$ into $`\lfloor rw/M\rfloor`$ pieces as equal as possible. This is positive and yields $s$ pieces in total with

```math
       0.9w\le s\le2w,\qquad
       M/w-1\le r'_i\le 2M/w+1,\qquad
       M/(3s)\le r'_i\le 6M/s .
```

Indeed $`\lfloor z\rfloor\ge z/2`$ for $`z\ge1`$ and the total is $`N-|A|`$. Let $`r_*=\min_i r'_i`$. Choose $\delta_{\eta,H}$ small enough that $`w\le d`$ and $`d/w`$ exceeds all fixed constants needed below. Thus $`s\le2\log_2 M`$.

For the two conditional **uniform** slices use a binary tree, splitting a list of pieces as evenly as possible by number of pieces. At each internal node of length $n$, given counts $k$ and $`k+e`$, draw counts in one child of size $r$ by common quantiles. The resulting difference is $`er/n+\theta`$, $`|\theta|\le2`$, except with probability $`\exp(-\Omega(M^{1/9}))`$ by the quantile estimate. The other child gets the remaining totals. Conditional on these counts continue independently in the two subtrees. This has the required uniform count marginals. Both children have sizes at least $`r_*\gt M^{1/3}`$. The density of the bottom slice in every node belongs to $`[0.4,0.6]`$ except with probability $`O(s)\exp(-\Omega(M/s))`$ by the uniform marginal on each prescribed union of pieces.

For either child the difference per position changes by at most two divided by its length. On a single path the sum of the reciprocals of child lengths is at most $`4/r_*`$. Starting at the leaf, the first parent has at least two pieces and each further ancestor has at least twice the previous number minus one. Hence after $`j\ge1`$ steps there are at least $`1+2^{j-1}`$ pieces. Thus the cumulative density change is at most $`8/r_*\le\eta d/(16N)`$ with the chosen constant. This argument applies up to the first exceptional step. Until then all current differences lie in $`[0,2d]`$, since the root density difference is at most $`d/(N-|A|)`$. A union over the nodes gives, outside the indicated errors,

```math
              X'_i(V_{\rm unif})-X'_i(U_{\rm unif})
                      \ge (1-\eta/8)d r'_i/N
```

for each refined count on the two conditional uniform draws. Balancing the tree by the number of pieces avoids accumulating $q$ errors on the last one.

Use (31) separately on each side, with $`b=\lfloor\eta d/(4096 w)\rfloor`$. It is at least $`b_*`$ by reducing $\delta_{\eta,H}$ further. This gives two couplings to the actual conditional sign count vectors, with deviation at most $`4b+1`$ in each coordinate except with probability $`M^{-\Omega(b)}`$. Glue them conditionally on the uniform vectors. The two deviations sum to at most $`8b+2\le(\eta/2)d r'_i/N`$ in every piece. Finally draw the actual full words from their own conditional laws given raw patterns and count vectors. Sum within each original cell. This gives (38) since $`b=\Omega_\eta(d/q)`$, with exponent at least $H$ by choosing a sufficiently small fixed fraction. All other errors are within this bound after decreasing $`a_\eta`$.

## Limit of the statement

The dependence on the **order** of the number of parts cannot improve for a comparison demanding a positive simultaneous increase on every part. Even with no raw set, $g$ disjoint nonempty parts would require at least $g$ more ones in total and the two weights differ by $`g-1`$. With perfect tied answers and all cutoffs on those parts, [the threshold in (29)](price.md#three-ways-of-using-a-completion) succeeds on every promised word. For a single tie its width must still satisfy the stated displacement condition to invoke (38). At $g$ equal parts that condition no longer holds for unit width. The order comparison is for single ties on all the parts and arbitrary positive combination. Neither the best constant nor affordable perfect completions at that boundary follow here.
