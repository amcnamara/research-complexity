# A local pairing rule for degree four

Use sums in $`\mathbb F_2`$. The following lemma concerns a fixed host of maximum degree four. It will apply to the **same physical graph** as the reduction.

## What can go wrong

An arriving retained edge at a vertex of even retained degree can see one or three retained forward edges. The identity of the unique one may take **three** different values, even with the row and all incoming data fixed.

For a local example let the four labels be the four edges leaving two adjacent cubic vertices. Take their charges zero, with the outside connected. The extendible patterns with a sole defect outside are exactly the even words on those four edges. Each individual coordinate is unrestricted. Use the four coordinate functions, in order, with all four enabled on a given row. Compare the zero word with each even word supported on the incoming edge and one forward edge. The data revealed on the incoming label are always $(0,1)$. The sole exit can be any of the other three edges, each contributing one label with the same data $(0,1)$. Thus the same incoming record allows all three. Even allowing one direction bit for that fresh label cannot distinguish the three length-two segments. Comparing instead with the all-ones word leaves all four edges retained. These are tests of the local parity and recording rules, without any assertion of a complete reduction.

An arbitrary tie rule can also lose the position of a new label. Along a spine labelled $u$, attach two leaves at each internal vertex $i$ with common private label $`v_i`$. Use the indicated coordinate functions. All four are enabled. Change $u$ and just $`v_i`$ from zero to one. A tie rule pairing the arrival with the first leaf on a full star would exit at $i$. Starting from the same spine endpoint, every such path reveals $u$ then just one fresh label with identical data and the same local turn. Even two direction bits per fresh label using local edge order would miss **when** this turn occurs. Arbitrarily many different labels could be reached with a single such record. Pairing equal functions at these stars prevents this example.

## Local hypotheses

Each edge $h$ has a fixed label set $`R_h`$ and a bit function $`f_h(z)`$ of a source word, determined by $`z|_{R_h}`$. Fix an arbitrary row $x$. Edge $h$ is enabled when $`\alpha_h(x)=1`$, and is retained for words $z,z'$ when

```math
\alpha_h(x)(f_h(z)+f_h(z'))=1 .
```

For each star $w$, there are fixed vectors $`v_{wh}`$ over $`\mathbb F_2`$, one for each incident $h$, in a common space for that star. Assume the following.

1. Retention implies $`v_{wh}\ne0`$ at **both** ends, even at terminals.
2. For every row $x$, the set $`E_w(x)`$ of enabled incident edges with nonzero vectors satisfies $`\sum_{h\in E_w(x)}v_{wh}=0`$.
3. For any word pair there are designated terminal stars. At each other star the retained degree is even and incident edges with equal vectors have equal changes $`f_h(z)+f_h(z')`$.

In the application, vectors are classes of functions on **one common domain of attainable patterns** at the star, modulo constants. Enlarging terminal sets will ensure the third property. The second property holds for every row without reference to the particular words in a path.

## Pairing and the cost of reading a star

Mark $w$ if there are four nonzero vectors summing to zero with no proper nonempty zero subsum. Marking uses only the fixed vectors. Define the augmented labels

```math
J_h=R_h\ \cup\ \bigcup_{\substack{w\in h\\w\ \mathrm{marked}}}\ \bigcup_{f\ni w}R_f . \qquad (1)
```

Here $`w\in h`$ ranges over the two endpoints of $h$. Call the edges contributing to this union, including $h$, its contributing edges. If $h$ is retained, **all contributing edges are enabled**. Indeed, at a marked endpoint the zero sum for $`E_w(x)`$ is nonempty and must use the entire star. This argument works at a terminal as well. Each $h$ has at most seven contributing edges and each physical edge contributes to at most seven such unions. If $`|R_h|\le k`$ and each label occurs on fewer than $m$ original edges, then $`|J_h|\le7k`$ and a fixed label occurs on fewer than $7m$ edges under (1).

Leave every retained incidence at every terminal unpaired. At all other stars pair as follows, with one public ordering of the incident edges.

* If $`|E_w(x)|\le3`$, there are either zero or two retained edges. Pair the two when present.
* If $`|E_w(x)|=4`$ and the star is unmarked, the nonzero vectors partition into equal pairs. Indeed a proper nonempty zero subsum and its complement must each have size at least two. In characteristic two each pair consists of equals. Choose the first such partition in a fixed order. Within each pair either both are retained or neither is, by hypothesis 3. Use that partition on the retained edges.
* At a marked star pair consecutive members of the ordered retained list.

This gives a symmetric rule on the retained incidences. It selects a mate in either traversal direction. Crucially, only at a marked star does the rule for four enabled nonzero vectors need to look at the retained list. Its **entire** list is then known once the arriving edge's augmented labels are read.

## Physical trails and repeated visits

Suppose the terminals consist of two disjoint classes, each with an odd total number of retained incidences. Form the auxiliary graph whose vertices are the retained physical edges, with one link for each pairing of incidences. It has maximum degree two, with its missing incidences precisely the unpaired ones. Its paths, including isolated vertices, give trails with two terminal ends. Its cycles use no terminal incidences. Some trail joins opposite classes, since trails returning to the same class use two of its free incidences. Traversing a path in the auxiliary graph traverses each of its physical edges once, even if several pairings take place at the same host vertex.

Every internal visit consumes two disjoint incidences. Hence at most **two** internal visits to a physical vertex are possible. A second visit uses the other pair. The rule is unchanged on that visit, with no record of previous pair choices needed. No terminal occurs internally. If the physical girth is at least $g$, every segment of fewer than $g$ edges is vertex simple, since a nonempty closed subtrail would contain a simple cycle. In particular two visits to a star are separated by at least $g$ edges. These claims concern the graph before any auxiliary bookkeeping. No replacement tree, new input map or duplicated physical edge is involved.

## One row and a fixed starting vertex

For $`d\ge1`$, consider all positive length retained trail segments starting at this vertex with at most $d$ distinct augmented labels, over all word pairs at this row. Require the pairing rule at each internal visit and no internal terminal. The terminal sets themselves may vary. Then the **union** of the augmented label sets of these segments has size at most

```math
4d\,8^d . \qquad (2)
```

Give the first edge in at most four ways. Read both word bits of each new augmented label as it is first encountered, using a fixed order for simultaneous discoveries. Include one direction bit with each new label, repeated for all discoveries on the same step. This bit is the index among the at most two forward edges in $`E_w(x)`$ when $`|E_w(x)|\le3`$ and the step leaves an internal star. Use zero elsewhere, including on the first edge. Pad to $d$ triples.

Two segments with the same record agree through the shorter one. The first edge and the first data agree. Assume agreement through an arrival, including all data on the common prefix, with both segments continuing. Both use a nonterminal transition, regardless of how their terminal sets were chosen.

* At a marked star, (1) on the incoming edge determines all changes and hence the pairing.
* At an unmarked star with four members of $`E_w(x)`$ the row and vectors alone give the mate.
* Otherwise there is exactly one retained forward edge among at most two candidates. A candidate whose original labels are known has known retention, fixing the choice if there are two candidates. With one candidate the choice is forced. If two candidates both need unread data, the chosen step must introduce a new augmented label. The next direction bit is therefore available and determines the next edge.

The next set of new labels is now common, and reading the corresponding triples preserves agreement. This induction works unchanged on repeated visits or starting partway along a trail. In particular a previous visit **outside** the recorded segment gives no side information. For each record take one longest segment. Its labels contain those of all the others with that record, proving (2). The records are a counting device. Neither participant sends any bits.

The cut at four enters where a decomposable relation on four nonzero vectors gives two equal pairs. Already five entries $a,b,a+b,c,a+c$ with independent $a,b,c$ admit two different zero triples through the first entry. Enabling that entry need not enable the whole star. This observation alone does not rule out a stronger counting argument at larger degree.
