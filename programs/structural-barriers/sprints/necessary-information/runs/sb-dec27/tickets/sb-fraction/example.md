# The first test alone misses a real obstruction

The [local assertion](local.md#a-local-parameter) fails for every $`d\ge5`$. Even if the suppliers give an incidence representation in which each neighborhood has triangular length at most four, the disjointness graph can need arbitrarily many colors. This is an obstruction to using a whole terminal class with its original questions unchanged. The supplier can refine that class very cheaply on this example.

## Realizing the universal graph

Let $`n\ge5`$. Questions are $`(i,S)`$ where $`i\in[n]`$ and $S$ is a two-element subset of $`[n]\setminus\{i\}`$. Suppliers are ordered pairs of distinct members of $`[n]`$. For a question with center $i$ take the support

```math
A_{i,S}=\{(j,i):j\ne i\}\ \cup\ \{(i,j): j\ne i,\ j\notin S\}.
```

Questions at a common center share all incoming pairs. At distinct centers $i,j$ the only possible common points are $`(i,j)`$ and $`(j,i)`$. Thus

```math
A_{i,S}\cap A_{j,T}=\varnothing
\quad\Longleftrightarrow\quad j\in S\text{ and }i\in T.
```

This is the size-two neighbor-set part of the classical universal graph for local colorings. See [Erdős, Füredi, Hajnal, Komjáth, Rödl and Seress, 1986, Definition 1.3, p. 23](https://www.renyi.hu/~p_erdos/1986-03.pdf#page=3). The shift example is already in [their introduction, p. 21](https://www.renyi.hu/~p_erdos/1986-03.pdf#page=1). The calculation here concerns the triangular length for this particular supplier representation.

For a fixed $`(i,\{a,b\})`$, its neighbors have center $a$ or $b$, and each of their sets contains $i$. At center $a$, all the neighbor supports consist of the points incident to $a$ except $`(a,i)`$ and one further outgoing pair. A triangular list restricted to this group has length at most two. Its last question must exclude every earlier diagonal supplier in that group. Those suppliers are distinct and none can be $`(a,i)`$, leaving just one possible exclusion. The same argument at $b$ gives length at most four for the whole neighborhood.

## Unbounded color demand

Use the questions $`(j,\{i,k\})`$ for $`i\lt j\lt k`$. Consecutive triples $`(i,j,k)`$ and $`(j,k,l)`$ from four increasing indices are adjacent by the formula above. If these triples are properly colored with $c$ colors, color each increasing pair $`(i,j)`$ by the set of colors on triples $`(i,j,k)`$ for $`k\gt j`$. Consecutive pairs differ, since the color of $`(i,j,k)`$ belongs to the first set and cannot belong to the second. Repeat on increasing pairs to give all $n$ individual indices distinct sets of pair colors. Hence $`n\le2^{2^c}`$.

For a concrete Boolean task, have the observer name an ordered edge with opposite answers, just as in [the graph test](graph.md). Each supplier sees at most one endpoint, so sending its prescribed bit when present is a valid separate code. With just one first class the color vectors of a common reader must properly color the entire graph. Thus any fixed report length eventually fails for that class.

## What the second test sees

For $`v=(i,\{a,b\})`$ and each $`k\ne a`$ choose a partner centered at $a$ with set $`\{i,k\}`$ when $`k\ne i`$, and set $`\{i,b\}`$ when $k=i$. It is adjacent to $v$. Now choose any question centered at $k$ with $a$ in its set. It is adjacent to the partner, so belongs to $`U(v)`$ in [the full proof](proof.md#1-incidence-and-the-graph-on-questions). Pair it with the supplier $`(a,k)`$. This supplier misses all the other chosen questions. The resulting two-step length is at least $`n-1`$.

Overall triangular length is between $`n-1`$ and $`3n`$, since at a fixed center the final question can exclude at most two earlier diagonal suppliers there. For any fixed positive $`\delta`$ and all sufficiently large $n$, the supplier can name its ordered pair using $`\lceil\log_2(n(n-1))\rceil\le\lfloor\delta(n-1)\rfloor`$ bits. Then the observer sends the separate bit. The reader sees only that bit and its question. The example separates the two local tests and gives no divergent lower bound after optimizing the first map.
