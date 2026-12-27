# What extra first-word queries does the band support?

There is a direct description of the missing resource. Under the [same model](upper.md), the band in the question is equivalent, as a guarantee over languages, to **one first-word task per index among $h$ choices at length $h$**. The answers can be independent. This does not follow by simply requesting $h$ different fixed languages, because the number of indices depends on the length.

## Equivalence at each oracle

For a fixed integer $`d\ge0`$ consider two assertions at the same membership oracle $A$.

* $`P_d(A)`$. For every fixed relation on $`(1^h,i,x)`$ decidable nondeterministically with $A$ in $`2^{O(h+1)}`$ time, one deterministic transducer with $A$ on $`1^h`$ returns for each $`0\le i\lt h^d`$ the first $`h`$-bit word $x$ in that section or absence. Its time is $`2^{O(h+1)}`$. Use $`h\ge1`$, binary indices, and one presence bit and $h$ data bits per result, with zeros on absence in the data positions. Computing one requested index with a single uniform algorithm is equivalent by looping over the polynomially many indices.
* $`Q_d(A)`$. For every $`L\in\mathrm{NE}^A`$ the canonical interval test $`B_f(L)`$ for $`f(h)=h^d`$ belongs to $`\mathrm E^A`$.

Then $`P_d(A)\iff Q_d(A)`$. In particular $`P_0(A)`$ is precisely $`\mathcal P(A)`$ since the only index is zero, and length zero of ordinary first-word output can be handled by finite simulation. Thus $`Q_0(A)`$ is the doubling control and $`Q_1(A)`$ is the question.

**From indices to bands.** The [extremal fields](upper.md#the-size-of-an-encoding) for input length $h$ number $`6m_h\le12h^d`$ and have width at most $h$. Use twelve fixed relations. For relation number $`t=0,\ldots,11`$, index $i$ requests field number $`th^d+i`$ starting at field zero. Require the candidate word to be an allowed value padded on the left with zeros to $h$ bits, or just the all-zero word for an unused index. Each test is feasible in nondeterministic linear-exponent time as in the product construction. The twelve result lists therefore supply every extremum in deterministic linear-exponent time.

**From bands to indices.** Fix the relation and set $H=8h$. Use the cells for length $H$ with denominator $`H^d`$, writing $`a=2^{H-1}`$, $`m=m_H`$ and $`b=b_H`$. For all large $h$, $`b\ge2^h`$ since $m$ is polynomial in $h$. All the cells numbered $`5i`$ for $`0\le i\lt h^d`$ fit. For $d=0$ only cell zero is needed, and for $`d\ge1`$ we eventually have $`m\ge(8h)^d\ge 5h^d`$.

Define one language $M$ on canonical words of such lengths. Check these size conditions explicitly and reject when they fail. In cell $5i$ accept just those points

```math
 a+5ib+z,\qquad 0\le z\lt 2^h,
```

for which some word in section $i$ has value at most $`2^h-1-z`$. Reject everything else, including lengths not positive multiples of eight. Locating the cell, guessing the full word with leading zeros and checking the original relation cost $`2^{O(H+1)}`$ nondeterministically with $A$. Thus $`M\in\mathrm{NE}^A`$.

For $`0\le y\lt2^h`$ ask the $`Q_d(A)`$ decider for $M$ at the start with $`z=2^h-1-y`$. Accepted points in the cell form a prefix. The band contains the start and sees no other designated cell, by the strict radius bound $`\lfloor N/H^d\rfloor\lt4b`$ and the blank next length. Its answer is yes exactly when section $i$ contains a word of value at most $y$. Test presence at $`y=2^h-1`$, then use binary search for the first value, restoring the exact width. The $`h^d(h+1)`$ calls including construction of each $`H`$-bit input, overhead and output meet the required time. At the finitely many excluded lengths enumerate words and clocked branches directly.

## Strictness and time

The same two proofs give a family of controls. Let $`0\le d\le r`$ be fixed integers. At every oracle with $`P_d(A)`$, the bands with denominator $`h^r`$ for all binary $`\mathrm{NE}^A`$ languages have deterministic tests in time

```math
 2^{O(h^{(r+2)/(d+2)})}.
```

At some recursive oracle with $`P_d(A)`$ there is such a band with no deterministic test in time $`2^{o(h^{(r+2)/(d+2)})}`$. In particular each $`Q_{d+1}`$ implies $`Q_d`$ by ignoring extra indices in the equivalent first-word condition, and each reverse implication fails relative to a recursive oracle. The pair of exponents $d=0$ and $r=1$ is exactly the ticket.

**Allocation.** In the [packing proof](upper.md#use-one-auxiliary-language), use $`k^d`$ successive slots of capacity $k$ at length $k$, one per index. At source length $h$, add $`h^d`$ dummy fields of width $h$ forced to zero, as well as the required extremal fields. The dummies at lengths below $h$ consume as much space as all slots below $h$. For $`h\ge2`$ the extra real fields from earlier lengths ensure that even the first attempt for $h$ is at $`k\ge h`$. This also holds at $h=1$. A field failing to fit always fits in the next slot. The single indexed relation for $`P_d`$ computes the layout of the slot for its given length and index and checks the proposed word field by field, with the same zero padding and defaults as before. All setup and checks still take nondeterministic linear-exponent time in $k$.

Through source length $H$ there are $`O(H^{r+2})`$ bits including dummies. If the last slot used has word length $K$, the sum of capacities of slots at lengths strictly below $K$ is bounded by twice that bit total, by the same adjacent load argument. Thus

```math
 \sum_{k=1}^{K-1} k^{d+1}=O(H^{r+2}),\qquad
 K=O(H^{(r+2)/(d+2)}).
```

One invocation of the indexed output algorithm at each positive length through $K$ suffices. This proves the upper time including the cost of all lists.

**Separation.** In the [storage proof](bands.md#store-all-first-words), use width $`(k+1)^{d+1}`$ in place of $k+1$, padding or truncating to that width. Increase the coefficient in the exponent of $`\lambda(e,k)`$ to $`d_e+2^e+d+2`$, enough even for unary bit positions since $`(k+1)^{d+1}\le2^{k(d+1)}`$. Addresses still point to strictly shorter queries. The indexed list needs only $`k^d(k+1)`$ bits at positive $k$. It is computable in deterministic linear-exponent space by the same enumeration, with the index loop added. Reading all summary bits and keeping the desired prefix gives $`P_d(A)`$. At most $R$ pairs can be reached through $`p=2^R`$ and each has at most $`R^{d+1}`$ bits.

Use [the same trials](bands.md#many-answers-at-once) with denominator $`h^r`$. Now $`F(H)=\Theta(H^{r+2})`$. Take the greatest integer $R$ with $`64R^{d+2}\le F(H)`$. The pattern count is unchanged, with logarithm at least $`F(H)/40`$. The trial count has logarithm at most $`R^{d+2}`$. Replace $`R^2`$ by this latter bound also in the probe inequality. It still holds eventually, and $`2F(H)+2H+2\le 2^R`$ holds eventually because $`F(H)\lt64(R+1)^{d+2}`$. All other stage conditions, skipped lengths and payload choices are unchanged. The resulting failure clock has exponent $`\Omega(h^{(r+2)/(d+2)})`$ at the selected input length $`h\le H`$. The oracle may depend on the pair of powers.
