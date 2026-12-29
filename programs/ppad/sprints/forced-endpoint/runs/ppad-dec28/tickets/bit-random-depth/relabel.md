# Hiding the layout does not rescue this witness

Allow any simultaneous permutation of the vertex coordinates fixing the first one. Give the permuted arities and ordered truth tables but no key to the permutation. Reorder names and tables consistently. This preserves the two-use budget, entire path, source, colour and uniqueness. The enlarged family contains the previous one.

## Which masks are still available

Let $Z$ be the positions with **both** tables identically zero. Let $V$ be the rest. This partition is public, whatever the order of physical names. It need not separate the pool itself from unused zero padding. There are only two types of varying XORs.

* Pool XORs have both names in $Z$.
* A signal XOR has both names in $V$. Clock bits have a nonzero successor table. Even an inactive data bit has two genuine XOR tables on arbitrary input words.

The positions with two XOR tables are exactly the data. The successor XORs outside the data are exactly the guard predicates. Thus the [map-bit classification](bits.md#upper-bound-including-full-search) and [whole mark propagation](whole.md#detecting-ancestors-in-the-last-layers) still work, using masks on $V$ and $Z$. The latter marks the same rows irrespective of their unknown positions in the triangle.

For a full answer, classify all data and guards as before. Clock positions before the last level are exactly those with a predecessor copy table. In the last level the successor is an AND or a copy and the predecessor is zero. The only possible confusion is with the second coordinate $`t_a`$ of a guard, which copies its guard's first coordinate. A single mask equal to one on the first coordinates of guards and zero elsewhere resolves every ambiguous copy. This costs at most $m$ extra bit probes. Read the clock functions with the same fixed distinguishing list used for the live data, at extra cost $`O(C\log m)=O(k^4)=O(n)`$. No knowledge of the order within a level is needed. This suffices to recover the final word at the known time. One can also identify the short time as soon as the exceptional guard type is detected.

The initial miss bounds for whole observations still depend only on the ordered list of names that occur in the final triangle, with names now drawn from the full physical width. For the map-bit finite setup, use the union bound on the enlarged family. There are at most $`m!\,m^{6n}`$ inputs on the displayed scales. The logarithm is still $O(nk)$. Thus the same map-bit and whole-colour orders hold even with **one list** of tapes for all permutations. The original lower bounds survive by restriction to the identity permutation.

## A separate printed bound from the number of reachable coordinates

The known digit of weight $8n$ need no longer separate the two regions. Here is an alternative bound for printed probes. It applies to arbitrary binary maps with public arities and ordered tables, joint named use at most two, $P(0)=0$ and a valid source. We count **every bit tested in the names**.

Start with the support of $S(0)$, available from the public tables. Let $W$ be its closure under the following rule. Whenever a successor output depends essentially on any coordinate already present, add the output index. Suppose a public bound $`1\le w\le m`$ on $`|W|`$ is given. Then with $`\ell=\lceil\log_2(m+1)\rceil`$ the sink on the source path can be determined within

```math
O\!\left(m\min\left\{\ell,\ 1+\log_2(w\ell)\right\}\right)
```

adaptive printed probes. The upper bound concerns observations, allowing free computation. Essential argument slots are identifiable from the tables, and retaining ignored slots in the count poses no problem.

Read the first $`p=\min\{\ell,\lceil\log_2(w\ell)\rceil\}`$ most significant bits of every listed name in both maps, at cost at most $2mp$ by the use cap. If $p=\ell$ all names are known. Otherwise process each newly included coordinate of $W$ once. For a coordinate $i$, read the remaining bits in every slot with the same prefix as $i$, reusing any earlier reads. At most $`2\cdot 2^{\ell-p}`$ slots have that prefix since each name occurs at most twice. Of the exact hits, add the essential successor outputs to the closure and retain all affected predecessor rows. These lookups cost at most

```math
2w2^{\ell-p}\ell\le 2^{\ell+1}=O(m).
```

Include all successor rows in $W$ and read missing arguments of these and the retained predecessor rows. There are at most $3w$ such rows, so this takes at most $6w\ell$ further probes. In the nontrivial case $p\lt\ell$ we have $`w\ell\le 2^p\lt 2^\ell`$.

Every word supported in $W$ has its successor supported in $W$. Indeed each excluded output sees only essential inputs fixed at zero and has zero value there. For a predecessor output without an essential input in $W$, its value on any such successor is its value at zero, hence zero. Consequently the queried records determine every forward proposal on that face and all the backward tests needed there. This determines the source sink including its full word. This argument requires no guarantee about other components. It yields a colour on the common-colour promise.

In the permuted clock family we can take $`w=C+H+2`$. The zero positions are never added. Inactive data and pool guards can only read zero positions. The remaining possibilities are the clock, live data and at most the single exceptional guard and its copy. Therefore $`w=O(k^3)`$, giving $`O(n\log(k+1))=O(m\log\log m)`$ printed probes at these scales. The original distribution still gives $`\Omega(m)`$. The [sharp linear printed estimate](bits.md#lower-bounds) is for the original layout. There is a gap for this enlarged one.

[relabel.py](relabel.py) tests the partition, the ambiguity mask, the size of the closure and the complete printed reconstruction on scrambled records. The unrestricted separator implication remains open even for descriptions where this closure can be large.
