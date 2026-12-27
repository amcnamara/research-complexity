# Counting actual tables with two variables

**Claim.** Let $`\Phi`$ be a sentence with equality, two reusable names, fixed integer counting bounds, unary and binary predicates and $s$ designated independent directed successors. An intended successor is the immediate successor relation of a linear order on the whole nonempty domain. No order comparisons are visible. There is a deterministic algorithm computing the number of intended models on $`[n]`$ in binary, in polynomial time on unary $n$ for each fixed $`\Phi`$. The algorithm is effective in both arguments. It works unchanged in substance for symmetric rational weights on ground facts.

The count here keeps the **actual interpretations** of all symbols. In particular, a free binary predicate has $`2^{n^2}`$ possible tables, including the diagonal. We treat each successor as one binary table. Its order can be recovered uniquely by traversal.

## Records for partial tables

By Boolean operations, reduce the quantifiers to $`\exists^{\ge h}`$ with $`h\ge1`$. For instance use the thresholds $h$ and $`h+1`$ to test equality to a positive integer. Simplify trivial bounds. Introduce one unary truth bit $`P_q`$ per quantified occurrence $q$. A typical occurrence is $`q=\exists^{\ge h_q}y\,\alpha_q(x,y)`$. Exchange the roles of $`x,y`$ if the bound name is $x$. For a closed occurrence take the remaining name as a dummy argument. Replace quantified subformulas in each matrix and in the top formula by their truth bits, applied to their remaining argument. This is a syntactic recursion respecting shadowing. All resulting tests are quantifier free.

At each vertex record the following.

* Store all unary and diagonal facts, including the guessed truth bits. Set successor loops to false.
* For every $q$ store a counter in $`\{0,\ldots,h_q\}`$. Initialize it by testing the replaced matrix at the diagonal. For a new pair of distinct vertices add the matrix indicator in each argument order to the corresponding vertex's counter, saturating at $`h_q`$. Count the bound variable while fixing the other vertex, including for a dummy argument.
* For each successor store its incoming and outgoing occupancy, each with states absent, present unmarked and present marked. Reject a second arc using the same position.

Let $`\mathcal R`$ be this finite record alphabet in any computable total order. For $u$ ordinary unary predicates, $b$ ordinary binary predicates and $`q_0`$ truth bits one bound is

```math
 \lvert\mathcal R\rvert\le 2^{u+b+q_0}\,3^{2s}\prod_q (h_q+1).
```

The token set at a vertex follows from its marked occupancies, using the [endpoint convention](signs.md). No vertex identifier is part of a record.

When exposing a pair choose all ordinary facts in **both** directions, as well as the state of each possible successor arc. Opposite arcs of one relation may be allowed provisionally. Coinciding arcs of different relations are distinct facts. Apply the counter updates using the underlying truth of each arc, ignoring its mark. Each vertex's counters after exposure are determined by the exposed table and truth bits, independently of exposure order.

At completion require at each vertex

```math
 P_q(x)\ \longleftrightarrow\ \text{the counter for }q\text{ at }x\text{ equals }h_q .
```

Induction from innermost occurrences proves that **every underlying table has exactly one consistent truth assignment**. In particular closed occurrences are constant across dummy arguments. This also handles repeated or negated uses of a subformula. Check the replaced top formula, universally closing any dummy names. Require exactly one missing incoming arc per successor across the domain, and equal incoming and outgoing marked occupancy at each vertex for each symbol. The local path and marking argument in [signs.md](signs.md) now applies. After summing the signed markings, a satisfying intended table contributes exactly one, and every other table contributes zero.

No witness is selected. For a true lower bound the actual number of witnesses affects the count of tables only through the relation facts themselves. Capping stores precisely the statistic needed to evaluate the bound.

## Which coefficients to store

First build a table on $`[m]`$. Introduce $`v=m+1`$ with diagonal data. Expose $`\{1,v\},\ldots,\{m,v\}`$ successively. At stage $`(m,j)`$ the domain is $`[m+1]`$, all pairs within $`[m]`$ have been exposed and $v$ has been paired just with $`[j]`$, for $`0\le j\le m`$.

For a **specified** record word $z$ in label order let $`F_{m,j}(z)`$ be the sum of the weights $`w(W)`$ of partial tables producing that word, including all choices of truth bits and marks so far. Require the local degree bounds as we go. Defer the completion tests. Each partial table includes exactly the data already exposed. It has no unspecified choices counted in advance.

The exposed pairs are invariant under independent permutations of

```math
 A=[j],\qquad B=\{j+1,\ldots,m\}
```

fixing $v$. The logical data and counter updates commute with these relabellings. As [proved for partial signs](signs.md#partial-signs), exchanging two consecutive records inside either interval multiplies the coefficient by $`-1`$ precisely when both records have odd token count. Consequently store just the values at words sorted separately in $A$ and $B$, leaving $v$ fixed. For an arbitrary word, sort each interval stably. If $J$ counts inverted pairs of odd records within the two intervals, the lookup multiplier is $`(-1)^J`$. Repeated equal odd records in one interval force zero. This is why plain, unsigned exchangeability would not justify the compression.

Write $`G_m`$ for the completed exposure on $`[m]`$, **before** the terminal tests. Now all labels are interchangeable with the same sign rule, so store the values at globally sorted words. Each stored number is always for one word. It is never the sum over all permutations of that word.

## Recurrence in label order

Start with $`G_0`$ of the empty word equal to one. Use the following steps for $`m=0,\ldots,n-1`$.

1. At $`j=0`$, the first $m$ records are sorted. Use $`G_m`$ on them if the final record is a valid initialization of $v$, and zero otherwise. The new record includes all initial choices, so that initialization has multiplicity one. The new vertex contributes no token.
2. For $`j=1,\ldots,m`$, compute each stored value at a target word $z$. Designate the two **labels** $`j,v`$. Enumerate the two predecessor records at those labels and every possible diagram $d$ on that pair, including the individual marks. Retain exactly the choices updating those records to $`z_j,z_v`$ by the rules above. Let $y$ be $z$ with the two predecessor records restored. The update is

```math
 F_{m,j}(z)=\sum_{y,d} F_{m,j-1}(y)\,(-1)^{b+I(D)+\sum_{t\in T(y)}\sum_{\delta\in D}[t\gt\delta]} .
```

Here $D$ is the ordered token word of $d$, $b$ its number of marked arcs and $`T(y)`$ the full **labelled** token set read from the unsorted $y$. Evaluate $`F_{m,j-1}(y)`$ by signed sorting in the **previous** intervals $`[j-1]`$ and $`\{j,\ldots,m\}`$. Use the original labels of $y$ for appending. Sorting for lookup does not move the new pair.

3. At $`j=m`$ take $`G_{m+1}(z)=F_{m,m}(z)`$ on globally sorted words. Such a word already has a sorted prefix of length $m$. The full exposed table has the larger symmetry required for the next step.

To verify step 2, delete the newly exposed diagram from any history with target word $z$. This gives a unique predecessor table and hence one predecessor word, even when counters saturated. Conversely each predecessor table and compatible diagram give one extension. Its sign multiplier is the append formula and depends only on $`y,d`$. Cancellation inside a predecessor coefficient is therefore safe under every extension. This proves the recurrence by induction, without enumerating histories. There is **no** choice of which copy of an equal record to use at label $j$.

## Final sum and cost

Each accepted final record has an even number of tokens. Hence all words of the same histogram have identical coefficients, now with no sign changes. For histogram $`h=(h_r)_{r\in\mathcal R}`$ let $`z_h`$ be its sorted word. Return

```math
 \sum_{h\text{ passing the terminal tests}}
 \frac{n!}{\prod_{r\in\mathcal R} h_r!}\,G_n(z_h).
```

The multinomial counts distinct **labelled record words**. There is exactly one such word per expanded table. A satisfying tuple of actual successors and ordinary facts has a unique consistent truth assignment and only the empty marking. Tables with cycles cancel separately. This accounts for labellings even in the presence of automorphisms. No division by an automorphism count occurs.

Put $`r=\lvert\mathcal R\rvert`$. At each stage there are at most $`r(n+1)^{2r}`$ stored entries, using two histograms and one record. There are $`O((n+1)^2)`$ stages. For each entry the number of local predecessor choices is bounded in terms of $`\Phi`$ alone. Explicit word construction, sorting, inversion counting and token comparison take polynomial time. Even linear scans to retrieve coefficients from the previous table suffice. All alphabets and transition rules can be generated effectively from the sentence once. The preprocessing cost is a description-dependent constant.

The absolute number of partial histories is at most $`C_\Phi^{n^2+n}`$ for some effective constant $`C_\Phi\ge2`$, by counting the possible vertex decorations and pair diagrams. Thus signed coefficients and the intermediate sums have $`O_\Phi((n+1)^2)`$ bits. The factorials and their denominator products take $`O(n\log(n+1))`$ bits. Polynomially many signed additions, multiplications and exact integer divisions on these sizes give polynomial **bit** time per fixed sentence. For example, two nested scans of the histogram tables per stage, storing words explicitly, cost $`O_\Phi((n+1)^{4r+c})`$ bit operations overall for an absolute constant $c$ allowing the polynomial overhead of word scans, stages and elementary arithmetic. No bound with a common exponent as the sentence varies is asserted.

**Optional weights.** Assign true and false weights per original predicate, constant over tuples of the same predicate. Multiply once for each ground atom when it is exposed, including false facts, diagonal facts and forced loop absences. Use the vertex factor in step 1 and the pair factor in step 2. No truth bit or marking receives an atom weight. All relabellings preserve these products and the cycle sum is taken within each original table. For rational inputs of at most $L$ bits per weight, multiply both weights of each predicate by a common positive denominator for that predicate. Compute with these integer weights and divide once by the product of the denominators raised to the numbers of ground atoms, $n$ or $`n^2`$. Intermediate bit sizes are $`O_\Phi((n+1)^2(1+L))`$. This covers zeros and negative weights without any division by a model weight.
