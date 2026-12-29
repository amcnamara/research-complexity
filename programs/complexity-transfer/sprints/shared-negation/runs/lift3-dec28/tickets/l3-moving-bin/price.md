# The three-test loss from size information alone

In [the isolation calculation](activation.md#what-each-price-buys) the extra level can be removed. The price question is different. On the original host there are three simultaneous inputs, since a full decision must accept a successful right branch or a successful pair on the left, with the other left factors checked too. One physical copy of each isolated decision costs their sum before cross-task sharing. One can substitute their true **joint** gate count if cheaper. A single-task guarantee just above $`(S-CP^3)/3`$, with $`S=P^8`$, cannot by this arithmetic be promoted to above $S$.

Here is a separate obstruction to improving the factor **from individual positive size bounds, the Boolean combining rule and free prefix padding alone**. It permits arbitrary sharing and reimplementation, even when every necessary restriction uses the very same rank. It is a statement about the information in those hypotheses. The following example does not have the geometry or known cheap signed implementation of the Lift2 tasks.

## Independent predicates with one common rank

For every fixed $`\gamma\gt 1/3`$ and all sufficiently large $P$ there are three increasing predicates $`f_1,f_2,f_3`$, each on $`n=O(\ell)`$ bits, each costing at most $`\gamma S`$ binary positive gates **on its entire cube**. Nevertheless the two tails for

```math
                 f_1(x)\lor(f_2(y)\land f_3(z))                    \qquad (15)
```

cost more than $S$ even with the requirement confined to a single rank. Here the rank is $`|x|+|y|+|z|+j`$ with a prefix of $3n$ independent positions supplying $`j\in[0,3n]`$. Use the one rank $3n$, allowing all the other positions up to $P$ to be fixed. Thus any two-tail comparison whose bin contains this rank costs more than $S$. The activated inputs to each test could include their own copy of every raw port. The same construction works at $`S=P^a`$ for every fixed $`a\gt 1`$.

Write $`s=\log_2 S`$, $`n=\lceil s+2\log_2 s\rceil`$, $`k=\lfloor n/2\rfloor`$ and choose $`1/3\lt c\lt\min(\gamma,1)`$. There are at least $`2^n/(n+1)`$ middle words, enough for $`m=\lfloor cSs\rfloor`$. Order the middle words as described next and let the first $m$ have arbitrary independent values. Set the predicate to the OR of the monomials of those with value one. On the middle words this realizes the assigned bits exactly. Restrict to choices with one common bit fixed one, so bottom and top are constant failure and success.

## Upper price with a tunable number of table bits

Split a word into a short part of length $`b=\lceil 5\log_2 n\rceil`$ and the remaining long part. Form all monomials of the two parts separately at cost at most

```math
                     n(2^b+2^{n-b})=o(S).
```

Order the middle words by long part. For each short weight partition the short monomials in order into batches of length $`t=\lfloor s-12\log_2 s\rfloor`$, except possibly the last. Use this ordering for the compatible short parts in each row. Precompute all ORs of subsets of each batch by adding one member at a time. Even $`O(2^b t 2^t)`$ gates are $o(S)$. This is the local coding principle with an explicit positive basis.

For each long row, form the OR of one precomputed result per batch used in that row among the first $m$ positions. At most $`m/t+2^{n-b}`$ results occur over all rows. AND with the row monomial and OR over rows, costing another $`O(2^{n-b})`$ gates. The total is at most $(c+o(1))S$. The sharing across rows is essential. This calculation concerns actual gate count, including all table preparation.

## Why arbitrary shared circuits cannot always fit

The restriction to rank $3n$ determines all three middle tables. To see the first set the second to bottom. To see either of the others set the first to bottom and its partner to top. In each case vary the selected middle word and take the fixed compensating prefix. Thus there are at least $`2^{3(m-1)}`$ different required restrictions.

A minimal positive circuit for a given restriction has no two gates computing the same total function on the input cube. Otherwise keep the earlier one and redirect all uses. In particular the directed graph with named raw inputs has no nontrivial automorphism on its gates, since an automorphism must preserve their computed functions. With $t'$ gates, give them arbitrary distinct labels, permitting both input orders for counting. The number of possible functions of the circuit on the restriction is at most

```math
      \frac{(P+t'+2)\,[2(P+t'+2)^2]^{t'}}{t'!}.
```

Indeed the numerator allows even cyclic port choices. Each realizable minimal circuit contributes at least $t'!$ labelings. Sum this bound for $`0\le t'\le S`$. Replacing $P+t'+2$ by $P+S+2$ makes the summands increasing, and $`\log_2(S!)\ge S\log_2 S-O(S)`$ by integration (use the integer part throughout if needed). The log of the sum is at most $`(1+o(1))S\log_2 S`$, less than $3(m-1)$. This proves the assertion. In fact the best possible uniform fraction from these hypotheses alone approaches one third from the two sides.

For historical context see [Korshunov, pp. 949–950, (2.6) and Theorem 2.3](https://www.mathnet.ru/links/c92409033c6252f6614292002c8c4edc/rm667_eng.pdf#page=22) on Shannon estimates, Lupanov coding and synthesis in monotone bases. [Pippenger's 1977 comparison](https://research.ibm.com/publications/the-complexity-of-monotone-boolean-functions) treats the complexity of realizing monotone functions. The estimate here has been given directly to specify the adjustable table length, the basis, and the single common rank. This is no priority claim about synthesis.

On the fixed Lift2 family, recovering the literal price still calls for **additional structure**, for example a common paid evaluation of the three factors below $S$ with room for the masks, or an initial hard isolated comparison directly at $S$. This model calculation leaves those possibilities open.
