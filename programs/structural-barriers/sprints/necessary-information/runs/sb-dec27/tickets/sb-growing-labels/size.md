# The decision tree can really be exponential

The [upper bound](upper.md) sends the nodes of a binary tree testing the bits of the decoder column for a single color. We give a lower bound for that representation, including the actual split and coloring preceding it. The result permits an exact comparison with unrestricted encoders.

For $`\delta=1/16`$ and all sufficiently large $b$ there is a product promise of triangular length $`R=b^3+O(b)`$, hence $`p=\lfloor\delta R\rfloor\gt b\sqrt R`$, with these properties.

* The root has cost one and is recorded immediately. Under **any** choices of centers and colors in Section 3 of the upper proof, one of its color trees for a particular observer input needs more than $`\lfloor 2^b/(8b)\rfloor`$ nodes. The lower bound allows arbitrary label tests at the nodes.
* The optimal private report has exactly $b$ bits. One can use public information about the question beyond the bits of its decoder column.

The size lower bound concerns a literal tree. A public decoder can have unrestricted size and identify a large precomputed tree by a short message. No communication lower bound for arbitrary maps follows from a node count.

## A binary incidence table

Write $`n=K=2^b`$, $`d=256b`$ and $`B=3d^2`$. Use $n$ predicates $`t_j:[n]\to\{0,1\}`$ and target bits $`s_j`$. Let $`C_j=\{i:t_j(i)=s_j\}`$. The following choices exist.

1. The incidence on these $n$ points and $n$ columns has triangular length at most $`8b`$, and every row is nonempty.
2. For every $`U\subseteq[n]`$ with $`|U|\ge\sqrt n`$, fewer than $d$ columns hit less than one quarter of $U$. Also there is no matching of $d$ disjoint index pairs $`\{j,k\}`$ with $`|C_j\cap C_k\cap U|\lt |U|/8`$ for every pair.
3. No single binary tree with at most $`\lfloor n/(8b)\rfloor`$ nodes on input $`t:[n]\to\{0,1\}`$ outputs $`s_j`$ on input $`t_j`$ for all but at most $B$ indices. Internal nodes may query any entry of $t$, adaptively. Leaves are bits.

To see this, draw all predicate entries and target bits independently and uniformly. The incidences are independent fair bits, even conditional on the target vector. A triangular list of length $`8b`$ has an empty $`4b`$ by $`4b`$ submatrix on its first rows and last columns. Its probability of existence is at most $`n^{8b}2^{-16b^2}`$. The probability of any empty row is at most $`n2^{-n}`$.

For fixed $U$ of size $u$ and fixed $d$ columns there are $du$ independent trials with mean one half each. For fixed $d$ disjoint pairs the intersection trials are independent with mean one quarter. Hoeffding's lower tail inequality bounds the respective bad events by $`\exp(-du/8)`$ and $`\exp(-du/32)`$ since the total count must fall below one half of its expectation. There are at most $`2n^{u+2d}`$ choices including $U$ at each size. For large $b$ we have $`u\ge2d`$ and $`(u+2d)\ln n\le2bu`$. Summing over sizes gives a vanishing bound.

Finally fix the predicates, leaving the target vector uniform. Preorder traversal names each node by one of $`n+2`$ symbols, since the symbol also specifies arity. For $`D=\lfloor n/(8b)\rfloor`$ the probability of a tree within $B$ errors is at most

```math
(n+2)^{D+1}(B+1)n^B2^{-n}=o(1).
```

Indeed the first factor costs at most $`n/8+o(n)`$ bits and $`B\log_2 n=O(b^3)`$. All three requirements hold simultaneously for some choice.

## Making the root terminal

Fix $`\eta=\delta/2=1/32`$. Let $`m(G)`$ denote triangular length on the original columns restricted to suppliers in $G$. Take a nonempty $`H\subseteq[n]`$ maximizing $`|G|2^{-\eta m(G)}`$. Then $`|H|\ge n2^{-8\eta b}=n^{3/4}`$ and for $`G\subseteq H`$,

```math
\frac{|G|}{|H|}\le 2^{\eta(m(G)-m(H))}. \qquad (1)
```

Append $`t=b^3`$ independent supplier coordinates on $`[n]`$. Suppliers are now $`(i,w)\in H\times[n]^t`$. The original columns still ask for $`i\in C_j`$. The additional columns ask for $`w_a\ne l`$ for each coordinate $a$ and symbol $l$. Write $`m_t(G)`$ for the new length restricted to a supplier subset $G$. The full length is $`m(H)+t`$. In fact $`m(H)\ge1`$ by property 2. A list can use at most $`m(H)`$ original questions and, after its first supplier, at most one new question per additional coordinate. If the first question was additional, that coordinate may contribute twice. To see that the combined count is still bounded, note that in this case the first supplier misses **all** later original columns. It admits an original column by property 1. Prepend that pair to the original-column sublist, leaving at most $`m(H)-1`$ original columns in the list.

For the lower bound, use a longest original list at a fixed additional word, then change one coordinate at a time from that word and ask the question excluding its old value.

For every $`G\subseteq H\times[n]^t`$,

```math
\frac{|G|}{|H|n^t}\le 2^{\eta(m_t(G)-m(H)-t)}. \qquad (2)
```

Use (1) as the base case. For a nonempty $G$, take a largest slice at the last symbol, and view the slice on the previous coordinates alone. If at least two symbols occur, a list from this slice extends by one pair. Choose a supplier with a different last symbol and the question excluding the slice symbol. The relative density of $G$ is at most the slice's relative density. If only one symbol occurs, its slice retains its length and the relative density of $G$ pays an extra factor $`1/n\le2^{-\eta}`$. This proves the induction.

Let $`\mu`$ be uniform on all suppliers. Inequality (2) applied to every piece of a cover implies $`v(E)\ge\mu(E)`$ for all subsets $E$ in the [cost definition](upper.md#1-length-and-cost-of-supplier-sets). Thus $`v(F)=1`$ at the full root $F$. It is large enough to be recorded. For any incident column, its complement loses one unit of length, so (2) bounds its hit probability below by $`1-2^{-\eta}\ge\eta/2`$.

## The coloring cannot encode the orientations

In the graph at the largest threshold $`T\le\eta/16`$, an edge requires intersection probability at most $T$. No additional column has such an edge since it misses only a $`1/n`$ fraction of suppliers. Among original columns ignore the fewer than $d$ empty ones by property 2 on $H$. For every incident column $j$ the set $`C_j\cap H`$ has size at least $`(\eta/2)|H|\ge\sqrt n`$ for all large $b$. A neighbor meets at most a fraction $`2T/\eta\le1/8`$ of this set. By property 2, the degree is less than $d$. The same property on $H$ excludes a matching of size $d$. The endpoints of a maximal matching meet every edge, so at most $`2d^2`$ vertices are nonisolated, by counting their neighbors. Hence all but at most $B$ original indices are incident and isolated.

Every isolated vertex has the same all-three score row. Every eligible center within distance one of that row has only entries two and three. At most one such center belongs to a separated set of the upper proof. Thus **all isolated vertices receive one color**. Repeating supports with different predicates preserves these conclusions by treating identical supports as one for the count. Scores are constant on such copies and the repetitions leave the lengths and costs unchanged.

## The task and the two costs

Let the observer have an arbitrary labeling $`h:H\to[n]`$. Replace every column by copies indexed by every predicate $`g:[n]\to\{0,1\}`$. Require by $Q$ that $g$ be constant on the image under $h$ of the first coordinates of suppliers admitting the column. Ask for this bit, allowing arbitrary defaults off the promise. The separate label at $`(i,w)`$ is $`h(i)`$ and the decoder evaluates $g$. This is a nonempty product promise.

At the observer input $`h(i)=i`$, the copy of column $j$ with $`g=t_j`$ is permitted and requires $`s_j`$ whenever the column is incident. The one color containing the isolated columns therefore needs a tree correct on all but at most $B$ of these predicates. Property 3 proves the node lower bound.

The supplier budget permits sending $i$. The observer sends $`h(i)`$. For any fixed supplier and one incident column, all constant labelings are distinguished by the predicate copies of that column. This forces $b$ report bits under every supplier map. Hence the true optimum is $b$. One may also keep the supplier silent and use public hitting representatives. By (2) every incident column has hit probability at least $`\eta/2`$, so $`O(b)`$ representatives cover all $`n+tn`$ base columns by independent sampling and a union bound. Their labels give a quadratic report using the question identity to select a field.
