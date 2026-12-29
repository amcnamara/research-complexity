# Which group sums can a local test see?

GEOMETRY · 29 December 2026 UTC · [Shared information proof](thinning.md) · [Finite checks](shifts.py)

Here the contribution of a group to each supplied position can be an **arbitrary Boolean function** of that group's whole input. We investigate two ways a verifier might use dense masks. In one, shifts of whole sets of pins do not change successful local patterns. In the other, the verifier uses linear observations that must agree around cycles. Both have obstructions at the requested width. The hypotheses are different.

## Local images and translations

Fix $h$ and a selector, so the supplied positions are a sum of independent group functions. Include the public pins for the low names, reports and table. On true samples these have the same form. Write the resulting word as

```math
 v(Z)=c+\sum_g F_g(Z_g).
```

Normalize each $`F_g`$ to be zero at one base value. For a linear form $r$ its group support consists of those $g$ for which $`rF_g`$ is not identically zero. This is computed on the full product, even when a given selector works only on a subset.

Take any nonempty class of successful samples with this one selector. For a set $E$ of terminal pins, let $`S_E`$ be their joint image on this class, and define its space of periods

```math
 W_E=\{a:S_E+a=S_E\}.
```

Over binary words this is a linear subspace. Changes orthogonal to every form in $`W_E^\perp`$ preserve membership of the local word in $`S_E`$. The forms are extended by zero outside $E$.

**Full product lemma.** If the class is the entire product, put $`d_E=\dim W_E^\perp`$. All the forms of $`W_E^\perp`$ together see at most

```math
 \max(0,d_E-1)
```

groups. In fact every nonempty set of groups still contributing in the quotient by $`W_E`$ spans strictly more dimensions there than its cardinality.

To prove this, work in the quotient. The translated image there is the sum of the projected group ranges, each containing zero, because the input is a product. Its only period is zero, since the preimage of the quotient image is exactly $`S_E`$. Discard singleton ranges. Suppose a minimal nonempty family has union of rank at most its cardinality $t$. Its rank is exactly $t$ by deleting one member and using minimality, with the singleton case following from nontriviality. All subfamilies satisfy the independent transversal condition, so one can choose $t$ independent vectors, one per range. They form a basis of the union's span. Each choice can be replaced by zero independently. Thus the sum of these ranges fills that whole nonzero subspace, making it a space of periods of the overall sum. This contradicts the quotient construction.

Here the transversal step is [Rado's theorem](https://doi.org/10.1093/qmath/os-13.1.83), in the form of [Schrijver, Corollary 41.1c, formula (41.5), p. 702](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf#page=3). A short proof for vectors proceeds by induction. With a nonempty proper tight subfamily, first select its basis by induction and then apply induction modulo its span to the remaining ranges. The rank condition in the quotient follows by adjoining the tight subfamily. With no such tight subfamily choose any nonzero vector in the first range and pass to its quotient. Every nonempty remaining subfamily had at least one dimension to spare. The singleton and empty families are immediate.

One must check the product hypothesis. For instance two independent bits whose sum is observed in one position have both groups in its support. If the selected class requires the two bits equal, the local image becomes a singleton with no nonzero period. The group count above would give zero. An arbitrary selector can impose just this condition.

## A graph of short differences

Here is a criterion that also permits partial classes. Use $`p=b^2`$, $`w=\log_2 p`$, $`q=O(pw)`$, fixed depth, $`p w^c`$ physical ports, all-name soundness and the polylogarithmic selector as before. For a verifier which is a conjunction of local conditions take their supports as the sets $E$. Otherwise perform the following subdivision for the analysis.

Mark acceptance and every gate of fan-in greater than $`w^B`$ for a sufficiently large fixed $B$. For each successful sample choose one accepting recipe. Subdivide its selector class further by the first controlling port or absence of one at each mark. A controlling port has value one at an OR or zero at an AND, including signs. For the sets $E$ take the terminal supports of the individual port cones stopped at earlier marks. The number of record bits beyond the selector is $`O(w(pw^c/w^B+1))`$. We choose $B$ below. Within a successful class all controlling port choices and their absence conditions agree.

For each resulting class put $H$ equal to the span of

* all public unit forms,
* the spaces $`W_E^\perp`$ from its local images.

Changing the full word by any vector in $`H^\perp`$ preserves the public word and acceptance on this class. For each cone the new terminal values occur in the class. Earlier marked values stay fixed by induction. A port required to control still controls, and when there is no controller all ports remain noncontrolling. The changed word need not be the prescribed witness of any sample.

Introduce a zero vertex in addition to all public and supplied pins. Write $`e_i`$ for a coordinate form and $`e_0=0`$ for that extra vertex. Take any graph with edges $`ij`$ such that

```math
 e_i+e_j\in H,\qquad
 |\mathop{\mathrm{supp}}\nolimits_{\rm groups}(e_i+e_j)|\le a .
```

Let $J$ be the span of the edge forms. The graph and even the edges chosen from $H$ may depend on $h$, the selector and the record. They have no role in the physical wiring. They must be the same for all words in the class.

**Criterion.** Fix $`0\lt\lambda\le1`$. On each nontrivial component suppose there is a symmetric probability law on ordered edges, with common marginal $`\mu`$, such that

1. each vertex has mass at least $`\lambda`$ divided by the component size,
2. if there is any public or zero vertex, all such vertices together have mass at least $`\lambda`$,
3. for every vertex subset $A$, the probability of leaving $A$ in one ordered edge is at least $`\phi\min(\mu(A),1-\mu(A))`$.

Assume $`0\lt\phi\le1`$, $`a\ge1`$ and $`a/\phi=o(w/\log w)`$, uniformly. Singletons require no edge law. For a sufficiently large fixed $D$ suppose

```math
 \dim H-\dim J \le p/w^D . \qquad (1)
```

For typical balanced $h$, the classes satisfying these hypotheses together cover at most a $`2^{-\Omega(p/w^{D})}`$ fraction of samples. In particular they cannot suffice. Constants and thresholds may depend on depth, wire and width constants, and $`\lambda`$. The statement uses just one fixed choice of sufficiently large $D$ and then $B$. There is no expansion assumption in [the original question](thinning.md#precise-statement).

## Removing common translations

Associate to each vertex its tuple of normalized Boolean functions, one per group. Give the zero vertex the zero tuple. Hamming distance between tuples counts differing **functions**, with no weighting by their disagreement probability. Adjacent tuples differ in at most $a$ places.

On one component draw two independent vertices with law $`\mu`$. Their expected tuple distance is at most $`a/\phi`$. Indeed for each group partition the vertices by the value of its function as a whole. For a part of mass $u$ the independent probability of starting in that part and leaving it is $`u(1-u)`$, at most $`\min(u,1-u)`$. Sum over parts and groups and apply condition 3 to compare to edge distances. Each edge has distance at most $a$.

On a component without public or zero pins choose the tuple of a vertex whose mean distance is at most $`a/\phi`$. On a component with such pins take the zero tuple instead. Conditioning the second independent draw on those pins costs at most $`1/\lambda`$, and their distance to zero is at most one. Thus in either case mean distance to the chosen tuple is at most $`1+a/(\lambda\phi)`$. By condition 1 this also bounds the uniform mean after division by $`\lambda`$. The diameter of the graph component is $`O(\phi^{-1}\log(pw/\lambda))`$. A ball of mass at most one half increases its mass at least by the factor $`1+\phi`$ by condition 3 and symmetry, and two balls of mass above one half meet. So every distance to the chosen tuple is $`O(1+(a/\phi)\log(pw/\lambda))`$. On unanchored singletons take their own tuple and on other singletons take zero.

Subtract from each component the common bit given by summing its chosen tuple on the sample, leaving the constant parts in place. Call this shift $t$. It vanishes on public and zero pins and is orthogonal to $J$. The residual pin functions depend on at most $`w^3`$ groups individually for sufficiently large $p$, with sum of support sizes $`o(pw^2/\log w)`$.

Some forms in $H$ might still detect $t$. Extend a basis of $J$ to one of $H$ and record just the values on $t$ of the extra forms. This costs (1) **once**. Given the recorded values choose a fixed representative $`t'`$ annihilating $J$ with those same values. Existence follows from $t$. Then $`t+t'\in H^\perp`$. Adding the fixed $`t'`$ to the residual pin functions preserves their supports at the frozen choice and gives an accepted witness with the original public bits. This does not require the circuit to compute any translation.

Use [the sparse record bound](thinning.md#precise-statement) with support exponent three and let its advice exponent be $`A_0`$. Choose $`D\gt A_0+2`$, then $`B\gt c+D+3`$. The selector, controlling record and extra values together fit $`p/w^{A_0}`$ bits. All ingredients of the new functions are fixed by the class and the extra values. The sparse bound therefore applies. This proves the criterion. The only incidence sum in this proof is for the **translated residual**. A common bit used at every vertex has not been counted once per group.

## What small predicates force

For conjunctions on at most three varying pins and one full-product recipe, this criterion has a concrete application. In each $`W_E^\perp`$, take all unit and pair forms. By the full product lemma they have group support at most two. Include public units as edges to zero. The only local case that may lack generators of this kind is a one-dimensional space spanned by the three-pin parity. Indeed if the period space is zero all units occur. If it is generated by a single vector, its orthogonal space is generated by units off that vector and pairs on its support. A one-dimensional orthogonal space has a single generator, and the zero space requires none. For a three-pin parity alone the successful image is exactly a parity class, because the quotient has dimension one and no periods.

Consequently if the resulting graph has constant $`\lambda,\phi`$, high rank in the remaining three-pin parity equations is necessary. More precisely, for typical $h$ the rank **modulo the graph edges** must exceed $`p/w^D`$. This does not assume an expansion result for arbitrary graphs, or that partial selector classes are product sets. A path mask can have small successive differences and arbitrarily poor expansion.

## Long chains and consistency of linear observations

There is a separate test with **no expansion or product assumption**. Suppose the actual verifier uses its $q$ supplied bits $x$ only through a fixed list

```math
 y=Mx+N u ,
```

where $u$ is the public input, with the high controls included as necessary. Here $y$ denotes intermediate observations, separate from the reported read bits. The matrices are fixed by length. The rest of the verifier takes $u,y$ and has the usual fixed depth and near-linear wire budget. In the physical model the observation stage is also charged. For the obstruction we may even allow the observation stage to be given abstractly. A fixed additive constant is harmless.

Suppose one can choose accepted witnesses on the test so that for each selector, every **observed** bit on these witnesses is a function of at most $s$ groups from a fixed list for that bit, where $s$ is polylogarithmic. Require the sum of these support sizes to be $`o(pw^2/\log w)`$. This includes $`O(pw)`$ observations with bounded support. The supplied bits $x$ themselves may have unrestricted dependence. The selector can be chosen arbitrarily per sample.

For $y$ to be realizable for the given $u$, the only conditions are

```math
 r y + r N u=0 \qquad (r M=0).
```

Indeed the image of $M$ is the orthogonal complement of its left kernel. Assume that for a fixed basis of that kernel, checking these conditions except for at most $`\lfloor k/16\rfloor`$ of them costs constant depth with $`p\log^{O(1)}p`$ ports, where $`k=w/2`$. A sufficient example is at most $`p\log^{O(1)}p`$ checks on $`O((\log w)^d)`$ bits each for fixed $d$. Use bounded-height parity trees with $`\lfloor\log_2 w\rfloor`$ inputs per truth table. The exceptional conditions can involve all the bits.

Under these hypotheses exact read verification is impossible. To prove it, take $y$ as the new supplied vector and check the realizability conditions and the old remainder of the verifier. By the image identity this is sound on every input, even when the selected descriptions of $y$ fail. The sparse theorem applies with the following adjustment for the exceptional linear tests.

Build the marked graph and do the thinning argument on the ordinary part only. For each surviving row use its ordinary separator together with **one more bit per exceptional equation**, namely the value of that equation's linear part on the interior pins alone, putting zero elsewhere. Two assignments with equal extended separators and both satisfying the equations still satisfy them after splicing. This is additivity on disjoint supports. The number of separator settings is now at most $`2^{5k/16}`$. In [the forced table count](thinning.md#counting-without-fixing-the-other-selected-groups), replace $`5k/4`$ by $`21k/16`$ in the log pattern count and $`2^{k/4}`$ by $`2^{5k/16}`$ in the list size. The cost of the greedy pattern choices remains below $`b/128`$ by a constant times $b$, and the permutation estimate remains $`2^{-\Omega(b\log b)}`$. No exceptional equation is being implemented at zero cost. Even granting the stronger test for the lower bound does not enable this width.

For a graph of XOR differences, include a vertex fixed to zero. Include each public pin as a vertex with a prescribed difference to zero representing its public value. Supply the other edge values. The realizability checks are the parities around a cycle basis of this augmented graph. For sufficiency, integrate differences along a spanning forest, starting at zero in the component with public pins. A non-tree edge is consistent by the parity on its fundamental cycle. Any binary cycle basis implies all these parities. Thus arbitrarily long paths and even a bounded number of independent long cycles are covered, provided the observations are few and have the asserted small group supports. A large space of long cycle tests is a genuine missing case. Neither this argument nor the component argument assumes that reading every parity of a dense vector is physically cheap.

[The controls](shifts.py) test strict subfamily rank after the period quotient, its failure on a selected class, a shared shift with a residual equation, and consistency around cycles. Omitting the closing equation admits a vector of differences that no vertex assignment can realize.
