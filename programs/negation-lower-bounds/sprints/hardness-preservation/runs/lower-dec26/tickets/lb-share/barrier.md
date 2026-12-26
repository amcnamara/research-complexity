# Why large signed certificates cannot by themselves raise the K3 budget

**Decision on transfer.** Even if the conversion may use a linear number of shared gates in each term, a lower bound using only increasing thresholds on the resulting costs cannot prove superlinear size for K3 in the regimes below. The control and K3 have the same input length and **exactly the same number of accepting words**. One comparison also matches the entire set of essential coordinates.

Start with the [two colors and two versions of the costs](projection.md#two-prices-with-and-without-semantic-certificates). Allow a term to conjoin any input literals with specified Boolean values on wires of a DAG. For each term take the union of the gates producing those wires and all their ancestors. Allow at most $p$ distinct binary AND and OR gates in that union. Unary negations may occur freely in this certificate model. The circuits being lower-bounded still pay for every gate, including input NOTs. Equality is on the full input cube with actual wire values substituted. Merge equal predicates, even across labels or different realizations. Either allow different auxiliary circuits per term, or require a common circuit with any additional size or NOT cap that still permits plain cubes. Denote the corresponding minima by adding the index $p$ to each cost, so $`p=0`$ recovers (1).

## Two exclusions

Use the same NOT cap $q$ for K3 and the control, including $`q=0`$. Let $r$ count essential bits of K3. Each assertion is eventual for any fixed positive slack $`\delta`$ with the indicated range nonempty.

| Matched data | Allowed shared gates per term | Costs simultaneously dominated on both colors | Control size |
|---|---|---|---|
| $`n,q`$ and exact accepting count | $`0\le p\le(5/16-\delta)n`$ | Support and mass, with or without soundness | At most $`2n`$ positive gates |
| Also the exact essential set | $`0\le p\le(1/12-\delta)r`$ | Sound support, sound mass and unrestricted mass | $`O_\delta(n)`$ positive gates |

“Dominated” means that the cheap control has **larger** minima than K3. For each row one control works for the entire stated range of $p$. Even one pointwise-valid lower bound on size that is nondecreasing in all the listed costs, at fixed matched data, must therefore be at most the displayed control size on K3. Indeed apply the rule first to K3, compare its numerical value with the value on the control, and use the actual circuit there. The same argument applies to a claim that every small circuit admits a list within given upper budgets. The K3 upper bounds below hold for the two costs together in one list per color. Equivalently, any budgets that work for the control in the indicated comparison already accommodate those K3 lists.

These are universal rules for increasing Boolean outputs. A special additional hypothesis about K3 could exclude the control. In particular the second row leaves open a test of **unrestricted support alone** at fixed essential coordinates. Neither control is a circuit for K3.

## How much can one term save?

Every permitted term is a disjoint union of at most $`2^p`$ input cubes. Process the distinct gates in reverse topological order, once per gate. Within one current conjunction merge repeated requirements on a wire, discarding contradictory requirements. An unrequested gate costs nothing. A required NOT flips the requested bit. To require an AND to be true require both children. To require it false use the disjoint alternatives “left false” and “left true, right false.” The OR rule exchanges false and true. All uses of an earlier signal get processed together after its consumers. At each branch only two alternatives arise, even if a child feeds many other gates. The resulting cubes are subsets of the term, so local soundness survives. Constants give trivial or impossible tests. [Sharing.lean](Sharing.lean) checks the disjoint expansion with arbitrary reuse.

Consequently, for any one cost $C$ under discussion, including after full cancellation,

```math
C_0(f)\le 2^p C_p(f),\qquad C_p(f)\le C_0(f). \qquad (5)
```

Each expanded cube gets its term's coefficient. Expanding a list of distinct predicates can multiply both support and mass by at most the displayed factor. Merging across terms cannot increase either. No bound on the magnitude of a single coefficient is used.

The factor is sharp. For the zero indicator of $`G_d`$ in the [pair calculation](projection.md#exact-support-and-mass-separately), fix the first $p$ pair-AND outputs to zero, using the same $p$ positive gates in every term. Partition the remaining $`d-p`$ missed pairs by the two literal cases each. At $`0\le p\le d`$ this gives sound cost $`2^{d-p}`$ for both measures. Equation (5) and the unrestricted lower bounds give equality for all four costs when this common menu is allowed. Counting just the number of named wires would fail. For example one test on the final output with its computation free would suffice.

## Upper bounds at the actual K3 lengths

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with the [fixed conventions](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/negation-bounds.md). Let $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`k=\lceil w/2\rceil`$, $m$ the specified prime and $`j=\lfloor\log_2(Q/m)\rfloor`$. Thus

```math
r=2m(2^j-1)+Q\le3Q\le3n/16,
\qquad \ell=2jm=o(r). \qquad (6)
```

Both branches have $`2^j-1`$ disjoint seeds. All seed coordinates are essential because adding a constant to the defining polynomial translates the coordinates transitively and the seed is nonconstant. Every HC edge is essential by taking just a clique of size $k$ containing the edge, then removing it. Each majority can expose any child by setting the other two to opposite constants on disjoint inputs. These facts justify counting the exact essential set. Finally $`\ell/Q\le2j/2^j`$ and $`j\to\infty`$.

Each color occurs on at least a $`2^{-\ell}`$ fraction of all words. Force that value in both recursive branches. In each branch choose a single root-to-leaf path of the recursion, fixing the local seed at every visited level, including the leaf, by all zeros or all ones. The chosen child and local seed suffice for every internal majority. This costs $`jm`$ fixed bits per branch, independently of the HC root and every off-path value.

A point table on the $r$ bits gives every cost at most $`2^r`$. For the second row use the sparser HC acceptance event. Among its $Q$ input bits at most $`B=\binom wk 2^{Q-\binom k2}`$ words are positive by the clique union bound. Read the edge bits in a fixed order and stop at any prefix with no positive completion, or upon reaching full length. At each depth every internal node has a distinct positive descendant. Hence there are at most $`QB`$ internal nodes and at most $`1+QB`$ leaves, **both colors combined**. Cross this partition with all settings of the other essential bits. Each cell fixes K3's value and is an input cube. Taking just the cells of one color gives a sound unit-coefficient list. Its two costs satisfy

```math
T,M\le 2^{r-Q}(1+QB)
\le 2^{r-Q/4+O(w+\log Q)}
\le 2^{(11/12+o(1))r}. \qquad (7)
```

Here $`\binom k2=Q/4+O(w)`$. The tree constructs an upper bound on a representation. No circuit lower bound is obtained by charging a tree unfolding.

## Embedding an easy predicate at an exact count

Use $N$ coordinates, either all $n$ or exactly the $r$ essential ones. Let $A$ be the required number of positives on these coordinates. Ignored bits lift the latter count by $`2^{n-r}`$. By (6) and the forcing paths,

```math
2^{N-\ell}\le A\le 2^N-2^{N-\ell}.
```

Reserve two disjoint sets of $`\ell`$ coordinates. Let $P$ be the AND on the first and $R$ the OR on the second. On the remaining $`D=N-2\ell`$ bits take any nonconstant increasing predicate $H$ depending on all of them. Compare the binary integer of the **whole** $N$-bit input to a fixed threshold using $L$. Define

```math
E=(P\land(R\lor H))\lor(R\land L). \qquad (8)
```

On the slice $`P=1,R=0`$, the output is exactly $H$. On $`P=R=1`$ it is one, and on $`P=R=0`$ it is zero. On $`P=0,R=1`$ it equals $L$. The fixed positive contribution is at most the number of inputs with $`P=1`$, namely $`2^{N-\ell}`$. Taking the entire adjustable region adds enough to cover every input with $`R=1`$. This gives at least $`2^N-2^{N-\ell}`$. All intermediate counts occur by thresholding the distinct integers of the adjustable region. [Density.lean](Density.lean) verifies this selection argument, exact recovery and monotonicity.

For a nontrivial cutoff start at its least significant one-bit and use the corresponding input. At each higher position use OR for a zero cutoff bit and AND for a one cutoff bit, always combining the corresponding input with the previous comparison. This takes at most $`N-1`$ gates. Extreme cutoffs use constants. Only existence of the cutoff is needed in this nonuniform model. The number $A$ never enters as an input. Extra cost beyond $H$ is at most $`2(\ell-1)+(N-1)+4`$ distinct gates with $R$ shared. Every reserved bit matters. At the recovered slice flip just that bit to move to a constant slice and choose $H$ opposite to that constant. The remaining bits matter by recovery.

## First control, all costs

Set $`N=n`$, $`d=\lfloor D/2\rfloor`$. Use $`H=G_d`$, conjoining the last input if $D$ is odd. It costs $`D-1`$ gates, so (8) costs at most $`2n`$. Restrict back to $`G_d`$, setting any last bit to one. For every listed cost in the first row, (5) and the pair bounds give

```math
C_p(E)\ge 2^{-p} (2^d-1)
   \ge 2^{(3/16+\delta-o(1))n}
   \gt 2^r
```

for large $n$. This control uses even the otherwise ignored coordinates. The next one leaves them untouched.

## Second control, the identical essential set

Set $`N=r`$. Reserve two switches inside the $D$ bits. On the other $`D-2`$ inputs form $J$, the AND of middle thresholds $`[|x|\ge t/2]`$ on disjoint blocks of a fixed even size $t$, and AND in any leftover inputs. Let $`J^*(x)=1-J(\bar x)`$ and use

```math
H=(u\land(v\lor J))\lor(v\land J^*).
```

This has positive linear size for fixed $t$. For example implement each block by the OR of all conjunctions of size $`t/2`$ and dualize by swapping AND and OR. Both switches are essential, and setting them oppositely recovers $J$ or $`J^*`$. Each data bit is essential in $J$.

Write $`s=\lfloor(D-2)/t\rfloor`$. At color one of $J$ each sound cube covers at most one minimal positive word. The coordinatewise meet of two distinct minimal positives is negative and belongs to every cube containing both. Thus at least $`\binom{t}{t/2}^s`$ terms are needed. For **unrestricted mass**, pair with $`(-1)^{|x|}`$ and sum over the entire data cube. The sum on each literal cube is zero or a signed unit. On a single block the magnitude is

```math
\left|\sum_{i=t/2}^t (-1)^i\binom ti\right|
=\binom{t-1}{t/2-1}
\ge 2^{t-1}/(t+1)
```

by Pascal cancellation and the largest binomial coefficient. Products multiply these sums, and an AND of leftover inputs contributes unit magnitude. Therefore even unrestricted mass is at least $`\binom{t-1}{t/2-1}^s`$. The zero color of $`J^*`$ has the same lower bounds by flipping coordinates. Restricting (8) and then its switches gives both colors on the same output.

Choose $t$ independent of $n$ with $`(1+\log_2(t+1))/t\lt\delta/2`$. Since $`st=r-o(r)`$, the second row costs after (5) are at least $`2^{(11/12+\delta/2-o(1))r}`$. This strictly beats (7). The threshold constant can depend on the fixed slack, as can the linear gate coefficient. Nothing is asserted at zero slack.

The second row also covers support of arbitrary cubes or wire tests if each **merged** coefficient has magnitude at most $`2^{o(r)}`$, with unit coefficients allowed. Indeed $`M\le T\max_C |c_C|`$, and the fixed exponential slack absorbs that factor. The argument does not control unrestricted support when exponentially large coefficients are permitted.

**Scope.** The large costs are genuine properties of K3 and survive arbitrary circuit redesign. The exclusion concerns converting those costs back into size by the stated monotone comparisons. A translation using relationships between terms, a property of the complete K3 wiring problem, or a different proof model would need its own argument. The numerical lower budget and the class question are unchanged.
