# The two inequalities in integer form

[Product.lean](Product.lean) proves `PrescribedLoss.Product.prescribedLoss`. For any $k$, a finite set of starts $A$ and a destination function $d$ with

```math
         i\lt d(i)\lt k,\qquad d(i)\notin A\quad(i\in A),
         \qquad d\text{ injective on }A,
```

there is a **maximum** disjoint product $V$ such that

```math
 \begin{aligned}
   &V |S|^{10}\le (2^k)^{10} &&\text{for every admissible set } S,\\[0pt]
   &2^k\le V^{24}|S|         &&\text{for some admissible set } S.
 \end{aligned}                                                       \qquad (14)
```

Words are subsets of $`\{0,\ldots,k-1\}`$. `LocalCost.Avoid` forbids agreement before $i$, a sole gain at $i$ up to but excluding $d(i)$, and a drop there. This is equivalent to [the lexicographic test (1)](packing.md). The gain with previous agreement orders the words, and conversely a sole gain before the dropping bit must be the first change in lex order. The theorem has no size, lifting or asymptotic assumptions.

## Connecting the product to the two counting arguments

[Pack.lean](Pack.lean) defines the finite products recursively. Start with one on any initial prefix, then append a nonempty consecutive block $[a,b)$ with factor $`1+r_{[a,b)}`$. These blocks are disjoint. Conversely fill gaps of any disjoint collection with blocks and complete to $k$. This can only increase its product. The maximum $V$ is therefore exactly $`2^F`$. Taking logs of (14) and optimizing the nonempty list gives (2). These interpretations use elementary order and logarithm identities.

For sufficiency the Lean proof takes $f(p)$ equal to the floor of the logarithm of the **maximum product** through $p$. It may exceed the sum of rounded terms used in [the written proof](packing.md#integer-budgets-from-disjoint-intervals), but satisfies the same (3). Indeed $`2^{f(a)}(1+r_{[a,b)})\le V_b\lt2^{f(b)+1}`$, where $`V_b`$ is the maximum through $b$. Either choice costs at most $F$ at the last position. [Layout.lean](Layout.lean) constructs the assignment and proves the bounds on the sums of ranks. [Budget.lean](Budget.lean) proves the distinct power bound and the strict decrease modulo the chosen power. [Capacity.lean](Capacity.lean) counts the slots by distinct integers $2a+d$ below twice the budget, counts the combined colors, takes a large class, and proves that even the first gain condition without the terminal drop is excluded in this class.

## Necessity by counting ordered pairs of words

The following variant avoids second moments in Lean. Work on a finite coordinate set $C$ with a matching of $r$ pairs in it. Write $`n=2^{|C|}`$, $`m=|S|`$, and $H(X)$ for the number of pairs with two ones in $X$. Use [the earlier safe erasure](../../reports/2026-12-29-070129-missing-pairs.md#a-graph-on-physical-gates) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca`. Each double one at $i,d(i)$ pays for an erasure from $X$. Choose its end if no word agrees before that end and drops it, and otherwise choose its start. The erased coordinate is safe in the sense that no word agreeing earlier can omit it and retain every other one. In the second case such a word and the available end alternative would be forbidden. Erasures leave $S$. If two erased words agree and the erased coordinates differ, the original at the larger coordinate denies safety at the smaller. The matching prevents ambiguity at an equal coordinate. Hence

```math
               \sum_{X\in S}(H(X)+1)\le n .
```

For each integer $`h\ge0`$ there is a complementary operation. For each $`Y\in S`$ with $`H(Y)\le h`$, pick any of the $r$ pairs and **set both bits to one**. At most one new pair becomes full. In the resulting word the chosen pair is among at most $h+1$ full pairs, and its two old bits suffice for recovery. Therefore

```math
               r\,|\{Y\in S:H(Y)\le h\}|\le4n(h+1).
```

Sum over $h=H(X)$ with $`X\in S`$. At least half the ordered pairs satisfy $`H(Y)\le H(X)`$. The two bounds give $`rm^2\le8n^2`$, hence $`(1+r)m^2\le9n^2`$. For $`r\gt0`$ also $`4m\le3n`$ by the single-pair projection. If $`1+r\le16`$, use $`16\cdot3^{10}\le4^{10}`$. Otherwise raise the quadratic inequality to power five and use $`9^5\le16^4\le(1+r)^4`$. This gives $`(1+r)m^{10}\le n^{10}`$, immediate for $r=0$.

[Local.lean](Local.lean) checks this argument including safe erasure, insertion, the comparison count and the small cases. [Product.lean](Product.lean) carries it through a disjoint product. Project to the preceding prefix and take a largest fiber. An illegal pair of prefixes would lift regardless of suffix. An illegal pair inside a suffix with that prefix fixed would likewise lift. The fiber size equals its number of distinct suffixes. Bounding the number of prefixes by induction and the fiber by the local inequality proves the first line of (14).

The proof files formally establish both directions at integer exponents. The [cut partition comparison](cuts.md) and the [full circuit application](application.md) have separate written arguments. [Witness.lean](Witness.lean) checks the local ordering and hit statements used when all other arcs are to be witnessed.
