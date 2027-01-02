# A common payment by counts and its failure on the full grid

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. A fixed partition of the cut labels gives an exact Hamming payment for every column detected by taking the largest possible pair sum in each class pair. The cost is polynomial for a bounded number of classes. This allows arbitrary signed data and a different violating choice for every column. The second calculation rules out extending this method by combining even **arbitrary** partitions while preserving the total nonnegative excess. It applies on the original labels and on a fixed section with distinct loss polynomials.

## The partial payment

Use the [original grid](../../../../MODEL.md#the-registered-test). Put $`C=\binom r2`$, $w=dJ$, $N=2dw$ and use $H$ for the actual bit distance. Multiply every homogeneous reading by $2C$. For selected bits $u_i$ on the original $k$ labels and a word $x$ with signed decoded array $Z(x)$, the reading is
```math
            \sum_{i\lt j}Z_{ij}(x)(2-r(u_i+u_j)+2Cu_i u_j).
```
Use all original labels, or fix a section by substituting a constant zero or one, a bit or its complement for each $u_i$. Multilinearize in the resulting $m\le k$ axes $t$. Write the reading as
```math
      P_x(t)=A_x(t)+\sum_{f=\{i,j\}} q_f(x)t_it_j,\qquad
                  A_x(t)=a(x)+\sum_i l_i(x)t_i.
```
Each coefficient is integral and linear in the physical bits. Each field contributes to at most one quadratic coefficient. The value is nonnegative for every genuine input, including every encoding of zero.

Fix a partition $`\mathcal B`$ of the axes into blocks. Group the unordered pairs of axes by their unordered pair of blocks, allowing the same block twice. Omit empty groups. Let $`c_B`$ be the selected count in block $B$. For group $E$ let $`m_E`$ be the number of pairs in $E$ with both endpoints selected. It is the product of the two counts or the binomial coefficient of the single count over two. Replace the selected sum by the sum of the largest $`m_E`$ coefficients, with either sign allowed.
```math
                U_x(t)=A_x(t)+\sum_E \mathrm{Top}_{m_E}(q_E(x))
                         \ \ge\ P_x(t).
```

For every column $y$ with a choice of $t$ giving $`U_y(t)\lt0`$, fix one such choice and put $`d_y=-U_y(t)\ge1`$. This handles in particular a negative reading in the section when all pair coefficients of $y$ within each group coincide, including affine polynomials. Singleton blocks make every section reading exact. For each $E$ use $`I_E`$ for the top set of the **row** $x$ at count $`m_E`$, with ties settled by a fixed order. Define
```math
 \begin{aligned}
 V(x,y)&=A_x(t)-A_y(t)+\sum_E\sum_{f\in I_E}(q_f(x)-q_f(y)),\\[0pt]
 R(x,y)&=\sum_E\left(\mathrm{Top}_{m_E}(q_E(y))
                                      -\sum_{f\in I_E}q_f(y)\right)\ge0,\\[0pt]
 V(x,y)&=d_y+U_x(t)+R(x,y).
 \end{aligned}
```
It suffices to pay
```math
      H-e=\left(H-e\,\frac V{d_y}\right)
                     +e\,\frac{U_x(t)+R(x,y)}{d_y}.                  \qquad (16)
```

### Thresholds and width

For $v$ a nonempty real list, $I$ any subset of size $j$, and $\tau$ the $j$-th largest value (use the maximum for zero), one has
```math
      \mathrm{Top}_j(v)-\sum_{i\in I}v_i
             =\sum_{i\notin I}(v_i-\tau)_+
                          +\sum_{i\in I}(\tau-v_i)_+ .
```
Subtract $\tau$ on both equal-size sets and split by sign. See also [Ogryczak and Tamir, Lemma 1](https://www.ia.pw.edu.pl/~wogrycza/publikacje/artykuly/myipl03.pdf#page=2) for the threshold formula for the top sum.

For fixed counts, $`U_x`$ is affine in the selected bits. Its minimum over the layer equals its constant plus the top sums of the pair groups minus the top sums of $`-l_i(x)`$ at the block counts. This minimum is nonnegative on genuine rows. Pay one row function times the column indicator per count vector. For the excess above the minimum apply the threshold identity to the negated unary coefficients in each block, using the selected subset. This needs two products per index per possible count. The row factors are threshold differences, the column factors test the count and selection. For $R$ use the identity on $`q_E(y)`$ with $`I=I_E`$. Now the column supplies the threshold differences and the count test, and the row supplies membership at that count. Total width for the last term in (16), incorporating the scale on the right, is at most
```math
             \prod_{B\in\mathcal B}(|B|+1)
             +2\sum_{B\in\mathcal B}|B|(|B|+1)
             +2\sum_E |E|(|E|+1).
```

For the first term in (16), allocate one unit of $H$ on each directed mismatch rectangle of each raw digit. Write $`V/d_y`$ there as a sum of signed products, summing the allocations over all rectangles. Indeed each digit difference contributes its fixed sign on that orientation. Its affine coefficient at $t$ is supplied by the column. Its possible quadratic contribution uses one product per possible count of its group, testing the count at the column and top membership at the row. Thus at most $`k^2+2`$ such products per rectangle suffice. Each has absolute row bound one and column bound $`10(k+1)^2 2^w`$ by direct expansion of a single field and $`d_y\ge1`$. Use [directed absorption](compression.md#from-ordinary-rank-to-one-nonnegative-list) to get a constant and two nonnegative products per signed term on that rectangle. The common decrease and total width may be taken as
```math
      e=\frac1{100(k+1)^6 2^w},\qquad
      \prod_{B\in\mathcal B}(|B|+1) + O(Nk^2+k^4).
```

### Coverage and resources

Handle **every** negative-coordinate column separately by choosing a negative edge $j$ and using $`V=Z_j(x)-Z_j(y)`$, $`d_y=-Z_j(y)`$ and excess $`Z_j(x)`$ in (16). Use one nonnegative product per chosen edge and the directed digit rectangles. This adds $O(N+d)$ and the same $e$ works. Zero, cancelled digits and arbitrary second fields on genuine inputs obey the same identity. A column with a negative reading cannot be in the free gap. No claim is made about how to handle the nonnegative forbidden columns missed by the assigned sections and partitions.

For any family, assign each covered column to one successful choice and extend right factors by zero. This adds the displayed widths. A prescribed family of polynomial size and bounded block count thus gives a polynomial bound on its union, and quasipolynomial size and polylogarithmic block count give a quasipolynomial bound. The decrease may always be made smaller by paying one additional constant. The formulas yield rational factors with bit length $`O(w+\log(k+1))`$. Indeed all order statistics and linear sums are integers bounded by $`2^w`$ times a polynomial in $k$, and the only divisions use the displayed scale, the column magnitude and two. For fixed section and partition, instructions per product are generated by enumerating indices and count vectors in polynomial work per instruction. Given a witness and assignment, evaluating a factor takes polynomial bit work by direct sums and sorting. The witness and assignment are **nonuniform** column choices. No uniform generation bound for them or for a complete separator is assumed.

## Arbitrary regrouping at the same total

Take the [ordered words](interval.md#building-the-interval) of `191f94ab1c396f8f639c3a6ec9dc0f45cb5574a8`. Recall the two key features. For every row $`X_A`$ and every column $`Y_B`$, every changed edge is incident to one of the two unused fillers. Moreover the row is below the column bitwise, hence also entrywise in the decoded array. Every violating cut selects neither filler.

Suppose (16) is used at such a column on the **original labels**. Even allow arbitrary new groups of pairs and let their counts be determined directly by the selected cut. Since $`U_y(t)\lt0`$, the true cut violates. For the common rows write the **total** excess as
```math
           U_x(t)+R(x,y)=P_x(t)+h(x).
```
Here $`h(x)\ge0`$ by the upper bound and nonnegativity of $R$. Evaluating the same formula at $x=y$ gives $`h(y)=U_y(t)-P_y(t)`$. Subtract the two formulas to get
```math
      h(x)-h(y)=
        \sum_E\sum_{f\in I_E}(q_f(x)-q_f(y))
             -\sum_{f=\{i,j\}} t_i t_j(q_f(x)-q_f(y))\le0 .
```
Indeed the first sum uses only nonpositive differences since the original pair coefficients are $`2CZ_f`$. The second sum is zero since **all selected pairs agree**. The same calculation applies on the prescribed transversal section since there all quadratic coefficients agree, even if signs change upon substitution.

For the original labels there is even equality $h(x)=0$ throughout. At a successful choice the true reading at the column is $-2$ and $`0\le h(y)\lt2`$. Top regrouping gives a multiple of $2C$ since all original pair coefficients are such multiples. It follows that $h(y)=0$. On the stated transversal section the same divisibility holds.

More generally use any upper reading with the affine part retained and a nondecreasing substitute for the selected pair sum, so long as it majorizes the true sum. Its excess over the true reading already satisfies the same bounds on these rows. For a correction arising from differencing, the preceding proof works with any nonnegative weights on the pair differences in place of top membership, provided the corrected total still dominates the true reading and its value at $y$ equals $`U_y(t)\lt0`$. These are statements about the total payment. They impose no sorting or partition structure on its factorization.

Apply [(13)](interval.md#two-conclusions) with decoded affine part $P_x(t)$ and this correction. The positive multiplier $`e/d_y`$ can be included in both parts. Even nonnegative mixtures of successful choices on the same column satisfy the same argument for any positive total weight. With $`s\le2^{q/100}`$ products one can pay this total on at most a $`2^{-q/20}`$ fraction of the designated columns. The statement concerns columns where this total is required, whether the others are handled by another rule or omitted. In particular one cannot obtain a polynomial or quasipolynomial complete payment this way. Take $`q=\Theta(\sqrt r)`$. The cost is forced on the sum even if every term is shared among all partitions, columns and cuts and even if one spends unlimited width on the first term of (16).

The obstruction depends on retaining that nonnegative excess as a sum of products. Merging it numerically into the first term and **changing the total that must appear in a sublist** escapes the proof. In fact the [cubic control](interval.md#limit-and-evidence) covers all these columns at linear width against every required signed word at a sufficiently small decrease. It changes the selected cut with the row. The unrestricted Hamming table remains open.

## Checks and provenance

[Groups.lean](Groups.lean) checks the threshold identity per entry, cancellation at equal counts and the payment identity. [groups.py](groups.py) tests 9,330 exact threshold cases, 4,096 readings with 102 negative upper readings on signed data, and 756 comparisons with common interactions. The [interval checks](interval.md#limit-and-evidence) test the physical ordering and the changes of support. The asymptotics, full cost count and application to the original labels are by hand. Use the [pinned commands](parity.md#provenance-and-checks) with `Groups.lean` and `groups.py`.

I checked the [published threshold formula](https://doi.org/10.1016/S0020-0190(02)00370-8) in the authors' copy, page 118, searched program and cumulative indexes for counts and largest sums, and checked the offline paper graph by title and publication identifier. The local title and citation search resolved the published work but no separate preprint. The [snapshot and coverage limitations](parity.md#provenance-and-checks) apply. The contribution here is the simultaneous directed factorization, its resource accounting and the obstruction to arbitrary regrouping with this excess. Priority and independent verification are open.
