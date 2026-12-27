# One coloring for every supplier class

Take a finite simple graph $G$ on $n\ge1$ vertices. The supplier may hold any independent set $I$. The observer names an ordered edge and the reader has one of its endpoints in $I$. The answer is zero at the first endpoint and one at the second. Edges or vertices off the promise need no answer. Assume at least one edge for a nonempty task.

This is a [binary instance of the private model](../sb-header/endpoint.md). The separate bit indicates the selected endpoint if either is selected. The first separate message is empty. Triangular length is exactly $n$, since the singletons witness $n$ and the questions in a triangular list must be distinct.

For fixed $`0\lt\delta\lt1`$, take $`p=\lfloor\delta n\rfloor`$. Uniformly in $n$ there is a common reader with report cost

```math
q=O\big(1+\log_2\log_2(2/\delta)\big).
```

This order as $`\delta\to0`$ is sharp. The argument handles the choice of both encoders. All maps are deterministic, all messages are fixed length and public descriptions are free. Logarithms below are base two except $`\ln`$.

## The coloring condition

Given any chain, color a vertex by its vector of output bits under all $`2^q`$ reports. There are at most $`2^{2^q}`$ colors. Take the union $U$ of the independent sets in any one first-message class. Every edge in $`G[U]`$ must have differently colored ends. Indeed orient this edge and keep the observer input fixed. Each endpoint is legal for some member of the class. The reader must give opposite answers from a single report.

Conversely suppose one coloring with $C$ colors is proper on every such union. Give the reader a library of the two constant tables, each bit of a $`\lceil\log C\rceil`$-bit color name, and its complement. For each class and edge the observer can choose a constant when at most one endpoint lies in the union. Otherwise use any distinguishing bit in the correct orientation. The report is an index of length $`\lceil\log(2+2\lceil\log C\rceil)\rceil`$. The first class need not be identified to the reader.

## First split the independent sets

Set $`\eta=\delta/4`$ and $`D=\lceil\log(2/\eta)/\eta\rceil`$. Keep a residual induced graph and the vertices already declared present. While there is a residual vertex of degree at least $D$, choose the first such vertex in public order. Branch on its membership in $I$. If absent delete it. If present record it and delete it and every residual neighbor. Recorded vertices are independent and have no edges to the final residual set.

For a residual graph on $s$ vertices, the sum of $`2^{\eta s'}`$ over children of sizes $s'$ is bounded by $`2^{\eta s}`$. In fact

```math
2^{-\eta}+2^{-\eta(D+1)}\le 1-\eta/2+\eta/2=1.
```

The first bound follows by convexity of $`2^{-u}`$ on $`[0,1]`$. Hence there are at most $`2^{\eta n}`$ leaves. Each final residual graph has maximum degree below $D$. This count prices the whole path including absent answers.

## Then choose the colors together

Take $`s=\lceil\eta n\rceil`$, $`C=\lceil4eD/\eta\rceil`$. Color all original vertices independently and uniformly from $C$ colors. In one leaf, a matching of size $s$ has all its edges monochromatic with probability $`C^{-s}`$. The edge count there is at most $`Dn/2`$. The number of such matchings is at most $`(eDn/(2s))^s`$ by the binomial bound, including the case with too few edges. Thus over all leaves the probability of any such matching is bounded by

```math
2^{\eta n}\left(\frac{eDn}{2sC}\right)^s
\le 2^s\,8^{-s}\lt1.
```

Fix one successful coloring. In each leaf choose a maximal matching among the residual monochromatic edges. Its endpoints cover all those edges, and their number is at most $`2(s-1)\lt2\eta n`$. Refine the leaf by membership in $I$ of these endpoints. No monochromatic edge can have both endpoints in a refined union. One endpoint is tested. If absent it is outside the union. If present, every independent set in the class excludes the opposite endpoint. Recorded vertices give no additional edges.

There are at most $`2^{3\eta n}\le2^{\delta n}`$ refined classes. For the integer budget we need the stronger bound $`3\eta n\le\lfloor\delta n\rfloor`$ which holds for $`\delta n\ge4`$. In that range the supplier sends one class number with padding. For $`\delta n\lt4`$ give each vertex a different color and use no first bits. In both cases the number of colors is polynomial in $`1/\delta`$, proving the report bound.

## A lower bound after optimizing both maps

For $`\delta\le1/4`$ put $`h=\lfloor1/\delta\rfloor`$ and take $t$ disjoint cliques of size $h$, so $n=th$. Let a proposed chain induce $C$ colors. In each clique keep a largest color class, of size at least $`h/C`$. Choosing one of its members in each clique gives at least $`(h/C)^t`$ independent sets. Different choices must have different first messages, since a differing coordinate places two same-color adjacent vertices in the union.

Now $`p\le t`$, so $`(h/C)^t\le2^p`$ gives $`C\ge h/2`$. Since $`C\le2^{2^q}`$ this proves $`q\ge\log\log(h/2)`$ for small $`\delta`$, with arbitrarily large $t$.

## A reduction for general questions

Delete questions admitted by no supplier. Join two remaining questions when their supplier sets are disjoint. Each supplier's questions form an independent set. For a fixed observer input, a permitted question either allows both separate labels or forces one label. Any two forcing opposite labels must be adjacent. A common supplier would have to give both labels on the same observer input.

Consequently the coloring condition above on the class unions suffices even for arbitrary observer inputs. The observer sends one working bit per color and the reader applies the public separate decoder to its question. The cost is now $C$ bits. This proves a constant bound whenever the number of questions is at most a fixed multiple of the triangular budget. Apply the graph proof with a correspondingly smaller fixed fraction and restrict it to the actual supplier supports. Repeated identical supplier sets may be identified for the coloring. The unrestricted problem allows arbitrarily many distinct questions relative to triangular length.
