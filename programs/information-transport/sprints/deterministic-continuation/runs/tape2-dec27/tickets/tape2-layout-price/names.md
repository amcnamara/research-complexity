# How much circuit complexity a large square forces into its tags

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** On the [actual zero-body experiment](gates.md), almost every member of **any** qualifying tag set needs essentially the maximum possible number of gates to index it. For a systematic parent this conclusion holds for **every** isolated member, even if the parent has only one such member. There is a further cost for representing the failed buckets by a sparse list.

Use $`s(a)`$ for the [cost of indexing](dependency.md) the bits of a tag. Constants in order bounds below are uniform in the tag and the chosen square.

## Merging gate sets

Suppose each unequal pair from a set $D$ of tags gives NO on the zero body. For every integer $`0\le g\le S`$,

```math
\left|\{a\in D:s(a)\le g\}\right|
\le 2^{\max(0,2g-S)L+O(S)}. \qquad (1)
```

To see the saving, consider two circuits indexing their respective tags with the **same** $`b=\lceil\log m\rceil`$ ordered input bits. Select the appropriate one of the two terminal intervals and compute the relative offset using one address of length $n$. Feed these same offset bits to both circuits. The output selects the required tag or zero. All routing and selection together cost at most $`cn`$ gates for a fixed integer $c$ and large lengths, including possible constant synthesis.

For $`g\le S-cn`$ put $`l=\max(0,2g-S+cn)`$, so $`l\le g`$. Take one minimum circuit and topological order per eligible tag. For each with at least $l$ gates retain the first $l$ as a directed acyclic graph with input names, gate types and pin positions preserved. Forget all gate labels and which gates the rest of the circuit reads. **There is no distinguished output.** This set of gates is closed under predecessors except for primary inputs or free constants. Two equal types of retained graph can be identified in the routed circuit. Translate the later pins in each remaining part via the respective isomorphism. No bound on fan-out or on the number of outputs needed from the shared part is required. The union uses at most

```math
2g-l+cn\le S
```

gates. Thus two distinct tags with the same type would give a forbidden YES pair. This includes an empty shared part when the two separate costs already fit.

The count of types matters because these prefixes can have many sinks. For any $`0\le j\le S`$, the number of unlabelled such graphs on $j$ gates without duplicate gate records is at most

```math
\frac{(5(b+j+3)^2)^j}{j!}\le 2^{jL+O(S)}. \qquad (2)
```

Use one record for the operation and the two named pins, using fixed padding for missing pins. For paid constants allow both constant operations. Count arbitrary arrays, including forward references and invalid graphs. Every valid graph under consideration has exactly $`j!`$ different labelled arrays. Indeed an equality of arrays fixes the names of each gate in topological order. Once the parents have the same names, the row is fixed and occurs only once. Minimum circuits cannot contain duplicate records, since the later copy can be deleted and all its uses redirected. A predecessor-closed subset inherits this property. No topological order is required in the **printed array**. Use $`j!\ge (j/e)^j`$ for positive $j$ and $`j\log(1+(b+3)/j)=O(b+3)`$ for the displayed estimate. The empty array is unique.

For circuits shorter than $l$, count the full arrays by (2) plus a choice of output. Sum over the shorter sizes and add the bound for the prefixes of length $l$. The result is at most $`2^{lL+O(S)}`$ because all extra factors are polynomial in $S$. Since $`nL=o(S)`$, this proves (1). For $`g\gt S-cn`$ even the total number of tags is within (1) for large lengths.

The factorial saving is classical in circuit counts, for example the [Shannon bound in the UCSD circuit notes, page 5](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math262A_2013F/Scribe01.pdf#page=5). The use here is to count **shareable initial gate sets** with arbitrary later uses. The final-output cone traversal alone would require specifying its extra roots.

## Consequences without a systematic parent

For $`\log |D|\ge (1/2-o(1))U`$ and every fixed $`0\lt\delta\lt1/4`$, at most a fraction $`2^{(-2\delta+o(1))U}`$ of the tags have $`s(a)\le(3/4-\delta)S`$. All tags have the [packed upper bound](gates.md) $`m/L+O(SJ/L)`$. Hence all but a vanishing fraction attain this to first order. One can take a loss tending to zero by taking it sufficiently slowly compared with the relative deficit in the log size. For the explicit size $`K=2^{p-1}`$ or greater one can use $`\delta=2/\sqrt L`$, giving an exceptional fraction at most $`2^{-3S\sqrt L+O(S)}`$.

For each surviving tag, **simultaneously** every contiguous piece $y$ of length $B$ satisfies

```math
s(y)\ge B/L-\delta S-O(SJ/L).
```

Otherwise use a single call to that circuit for the piece, bank the remaining $`m-B`$ bits and route by interval. This would contradict the bound for the entire tag. No union bound over pieces is needed.

For instance, consider an injective representation of the whole set by messages of length $`(1/2+o(1))U`$. Suppose each index circuit can be built with constantly many packed lookup calls totalling at most that message length plus $R$ literal bits and $g'$ other gates. Charge a bank again if another independent indexed read requires another copy of its lookup circuit. Even with arbitrary wiring, covering the whole set requires

```math
R/L+g'\ge (1/4-o(1))S
```

by applying the preceding estimate to a high-cost tag. The case $`R\gt U`$ already suffices. This is a tradeoff for compiled index circuits. A sequential algorithm can spend more than this many steps at moderate total cost.

## Every isolated message and each explicit list

Return to a systematic parent $`C=\{x\,c(x)\}`$ with $`|x|=p`$ and $`|c(x)|=r`$. For an isolated $`a=x\,c(x)`$ choose a different message $u$ equal to all zeroes or all ones. The tag $`u\,c(u)`$ cannot form a YES pair with $a$. Yet the concatenation $`a\,c(u)`$ has length $`m+r=U+O(S\sqrt L)`$ and determines the two tags with a constant fill interval. For **any** contiguous part $y$ of this concatenation of length $B$, storing all the other bits and using the circuit for $y$ forces

```math
s(y)\ge S-(m+r-B)/L-O(SJ/L)
       = B/L-O(S/\sqrt L+SJ/L).
```

In particular this applies to the entire tag, to its message and to its checks. Any deterministic procedure returning even **one message of an isolated vertex** in polynomial time in $N$ at every large length therefore yields the [near-maximal truth-table construction](dependency.md#from-a-length-only-generator-to-an-output-at-each-arity). Use the first $`2^d`$ bits of that message at the same chosen length, since $`p\sim U/2`$. Returning one genuinely clean bucket name is enough as well, since its remaining message bits can be zero. Neither extraction needs to compute a check bit. A flag procedure on supplied messages alone might still recognize many of these hard messages without finding one deterministically.

Finally let $`l_0=A-2r`$, positive and below $p$ eventually. Every message prefix $v$ of that length forces an internal edge. Take messages $`v0^{p-l_0}`$ and $`v0^{p-l_0-1}1`$ with their actual checks. The [prefix witness](gates.md) costs $`l_0+2r=A`$ bits. Thus **at every depth** $`l_0\le h\le p`$ there are at least $`2^{l_0}`$ dirty buckets, one or more inside each such prefix. This includes the depth of the [prepared directory](price.md). Listing just the dirty names separately still requires $`2^{(1/2-o(1))U}`$ entries. Many of these witnesses have a simple common description. The count leaves open implicit rules, which can discard even more names as long as enough clean ones remain.

## Checks

[Labels.lean](Labels.lean) proves uniqueness of a naming into a fixed array with distinct rows from a ranked gate set with two pins per row. It prints `propext`, `Classical.choice` and `Quot.sound`. Counting arrays, selecting a minimum circuit, preserving the bit order, sharing the gates, and all asymptotic estimates are hand arguments. [labels.py](labels.py) enumerates 6,800 small duplicate-free topological arrays, giving 3,490 unnamed classes, and verifies 3,310 merges on all assignments of the two primary inputs. It tests a duplicate-row failure of the factorial count and 678 dirty-bucket witnesses across depths.
