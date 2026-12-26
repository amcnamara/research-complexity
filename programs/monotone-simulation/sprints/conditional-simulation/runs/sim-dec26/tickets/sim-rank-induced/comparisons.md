# Local comparisons including the induced edge count

At a labelled pair, use the central bit, the three multisets of **full degrees** of common, first exclusive and second exclusive neighbors, and the number of edges **induced on the common neighbors**. Classes exclude both observed labels. Call this information the profile. The two endpoint degrees are determined. Order the endpoints by label. The comparison below holds for every real map of this information at the pair that is nondecreasing on the entire graph cube. Different pairs can use unrelated maps. In particular a map need not be increasing on a formal product of statistics.

Take an old graph $X$ in [one step](graphs.md#choices-and-earlier-histories) and let $Y$ be the graph after the advances with the selected main edge $`e=ab`$ deleted. Here the letters $a,b$ in local arguments stand for vertices. Write $D$ for the current residual degree (1), and $m$ for the number of previous central choices per list in the block.

For each pair it suffices to compare $X$ with a subgraph $G$ of $Y$. We can also realize the two profiles under comparison by **different** graphs $`X'\subseteq G'`$ at the same labelled pair. This works because the map uses only the profile and is increasing under edge addition. All resulting inequalities compare scores on the same $X,Y$. The auxiliary realizations need not themselves be promised inputs.

## Reference profiles

The two old profiles $U,V$ of a fresh central main pair on opposite sides and a fresh central matching pair, respectively, have bits one and zero. All common and exclusive members outside $S$ have the following multiplicities. Add $s$ to every listed degree.

| Class | Residual degree | Main $U$ | Matching $V$ |
| --- | ---: | ---: | ---: |
| Common | $`116d`$ | $`64d`$ | $`64d`$ |
| Common | $`D+17`$ | $`30m`$ | $`30m`$ |
| Common | $D$ | $`c-64d-30m`$ | $`c-64d-30m`$ |
| Each exclusive | $`D+17`$ | $`21m`$ | $`21m`$ |
| Each exclusive | $D$ | $`12d-4+r-21m`$ | $`12d-3+r-21m`$ |

Both have the same $s$ additional common members of full degree $`s-1+704d`$ and exactly

```math
\binom{s}{2}+sc+E(r,m)
\qquad (6)
```

induced edges by [the cancellation and the bank construction](graphs.md#why-the-direct-edge-count-is-independent-of-slot).

Indeed the main common set has $`6m`$ advanced mains and $`24m`$ advanced boundaries, one in each group per earlier main advance. Each exclusive side contains $`4(4d-W)`$ prefix and $`9r`$ cyclic helpers. Of these, $`12m`$ prefix helpers are the other boundaries on the opposite side. Exactly $m$ in each cyclic list are promoted by the left window of (2). For a matching pair each side sees its private bank and $r$ earlier partners exclusively. Precisely $m$ partners have advanced, by the left window at the first endpoint and the right one at the second. The private promotions add $`20m`$ per side. This proves the table independently of the earlier choices.

**Deletion.** Take $G$ to be $X$ without $e$ plus just one new cyclic neighbor per endpoint. Both are exclusive, of degree $`D+1`$ after their new edge. Neither was in either row. The common class and (6) are unchanged. This dominates $V$ by adding one edge from an old exclusive vertex of residual degree $D$ on each side of an actual $V$ realization to an isolated label. The labels for the observed pair can always be fixed by relabelling. The table and $`16m\le d`$ leave enough such vertices.

**Insertion.** At each selected central matching pair take $G$ to be $X$ plus its matching edge alone. This dominates $U$. Indeed, in an actual $U$ realization introduce one additional exclusive neighbor on each side of full degree $`s+D`$. Use a vertex in $A$ originally isolated **within** $A$, already joined to $S$, for each new exclusive. Add its row edge and $`D-1`$ edges to isolated labels outside $`S\cup A`$. There are at least $d$ such choices in $A$ by the space calculation. This keeps all old common and exclusive degrees, including the degrees in $S$, unchanged.

Thus if $f$ is the given pair map, deletion costs at most $`f(U)-f(V)`$ and insertion gains at least the same difference at its own pair. Insertion also preserves the actual old value.

## Available new neighbors

Call the seventeen new helpers at a selected main $a$ its candidates. For any $z$ distinct from $a,b$ use adjacency in $X$.

1. If $z$ misses $b$, at least three candidates at $a$ miss $z$ and differ from $z$. A prefix helper missing $b$ is on the side of $b$ and misses both candidates in each of the other three groups. A cyclic helper misses all the cyclic candidates except for the possible need to avoid itself. Each support sees at most one kind. Other possibilities outside the core component miss all candidates, and every core or $S$ vertex under consideration sees $b$.
2. If $z$ sees $b$, choose three candidates at $a$ of **distinct groups** already seen by $z$. A vertex in $S$ or an opposite main sees every prefix candidate. A remainder vertex sees candidates of the other three groups. Another main of the same side sees one boundary per group by the strict opposite prefix slopes, even if it has already advanced. A prefix helper sees every cyclic candidate, and a cyclic helper every prefix candidate.
3. If two labels $u,v$ both see both $a,b$, a candidate at **one of** $a,b$ is seen by both. When they are in $`C\cup S`$, use an endpoint whose side contains at most one observed main, choose a group avoiding any observed remainder groups and use the orientation seen by the same-side main if present. The only other possible observers are prefix helpers. For two of them, or one paired with a remainder or $S$ vertex, take a cyclic candidate in a permissible group. For one paired with a main, take a prefix candidate on the side **opposite the helper**, in the helper's group. The cross join sees it, and the main sees at least one orientation.
4. Given a candidate on one side, at least six candidates on the other side are nonadjacent to it. For a prefix candidate use the other three groups of prefixes, for a cyclic one use cyclic candidates.

## Disjoint observation

Observe $u,v$ disjoint from $e$, and call membership in their old common set being common. Use candidates $x,y$ at $a,b$, respectively, avoiding the two observed labels. Take

```math
G=X-e+ax+by .
\qquad (7)
```

This restores both old endpoint degrees. The two observed rows are unchanged. Only $x,y$ increase in degree, by one each.

* If neither endpoint is common, no changed edge counts internally. If just $a$ is common, use item 1 at an observer missing $b$ to choose a noncommon $x$. Interchange sides for just $b$.
* If both are common, by item 3 take $x$ common after possibly interchanging the endpoints. Choose $y$ nonadjacent to $x$ by item 4. The edge $ax$ replaces the lost induced edge. If $y$ is also common, $G$ has exactly the observed profile of $`X+xy`$, including one extra induced edge.

In every case with unchanged induced count the profile is realized simply by adding to $X$ one edge from each of $x,y$ to unused isolated labels avoiding the observers. These labels have no observed row membership. This proves the comparison.

## Incident observation with no common loss

Observe $a,z$ where $z$ misses $b$. Use (7) with $x$ from item 1 and $y$ a cyclic candidate different from $z$. The former exclusive $b$ is replaced by $x$, of one higher degree. The increase at $y$ can affect only the other exclusive class or an unobserved label, since $a$ never sees an opposite cyclic helper. The common set and its induced edges are unchanged. To realize the new profile above $X$, add an edge from each of $b,y$ to an unused isolated label, avoiding $z$.

## Incident observation with common loss

Now $z$ sees $b$. Take three candidates $`t_1,t_2,t_3`$ at $a$ as in item 2 and a cyclic candidate $y$ at $b$ different from $z$. Use only

```math
G=X-e+at_1+at_2+at_3+by .
\qquad (8)
```

The row at $z$ does not change. Let $L$ be the active common set in $X$ excluding $b$, and put $`l=|L|`$. The new active common set is $`L\cup\{t_1,t_2,t_3\}`$. The vertex $y$ is outside both common sets. All of $S$ except any observed member remains common. Hence it suffices to realize the active induced count, with the clique and all its links to $A$ held fixed.

Let $q$ count the edges from $b$ to $L$, and let $p$ count the edges within the triple and from the triple to $L$. Write $`\delta=p-q`$. Then

```math
0\le\delta\le 2l+3,\qquad
\delta\le2(D-2).
\qquad (9)
```

Indeed each of the three candidates sees at least $`32d-1`$ remainder vertices in $L$, since $z$ can miss at most one group or be a remainder vertex itself. This gives $`p\ge96d-3\gt93d\ge q`$. All but at most $`D-(H-1)\le27d+1`$ vertices of $L$ are core vertices and see $b$. At least two candidates miss at least $`16d-1`$ vertices of $L$ each, by their distinct groups. Therefore

```math
p-q\le3l+3-2(16d-1)-l+27d+1
=2l+6-5d .
```

Use $`l+1\le D`$ to obtain (9).

### Two nested realizations

Let $M$ be the old induced count on $`L\cup\{b\}`$ inside $A$. On these $`l+1`$ labels realize $M$ edges with maximum degree at most $`D-4`$. To see this, one can balance degrees until they differ by at most one. If the difference is at least two, move an edge from the higher to the lower vertex using a neighbor missed by the latter and distinct from it. This lowers the sum of squared degrees. When $`l\le D-4`$ no balancing is needed. Otherwise $L$ includes at least $`D-3-H\ge19d`$ helpers. Then $z$ cannot be a helper since it would miss a full group of $`16d`$ in the row of $a$. Each such helper misses at least $`16d-1`$ remainder vertices in the old common set. Thus the average internal degree is at most

```math
l-\frac{2\cdot19d(16d-1)}{l+1}\le D-4
```

using $`l+1\le D\le93d`$. This proves the desired bound.

In the old realization keep the observed rows, but designate $`t_2,t_3`$ for promotion. They are exclusive to $z$. Place exactly $`\delta`$ edges from these two to the $`l+1`$ old common labels and possibly between themselves. With $`l+1\le D-2`$ there is room for all $`2l+3`$ edges, each promoted vertex using at most $`l+2\le D-1`$ incident edges. Otherwise split $`\delta`$ between the two as evenly as possible with no mutual edge, using at most $`D-2`$ each by (9). Each old common label receives at most two more edges.

Realize all remaining active degrees required by the two rows with edges to isolated labels outside $`S\cup A`$, reusing the same spare labels for different vertices. Old common labels have residual target at least $D$ and use at most $`D-4+2+2`$ edges including their active row edges. Each designated exclusive has target $D$ with at most one active row edge. Other observed active neighbors can start with just their row edges. For this last padding step note that if $z$ belongs to $S$, all active labels appear, including support vertices. Their residual degrees are at most $`256d`$ since each support has only one supported population, and $`386d`$ spare labels suffice. No new label enters the rows.

For the larger realization add $`at_2,at_3`$, and increase the old common $b$ and $y$ by one degree each using spare edges. The larger profile matches (8) after interchanging the roles of $b$ and $`t_1`$. Indeed the old common $b$ now has degree $`D+1`$, as does $`t_1`$ in (8), and the old exclusive $`t_1`$ has degree $D$, as does $b$ in (8). Both are seen by $z$. The other two promotions increase their degrees by one each. The active induced count is exactly $`M+\delta`$. This gives the required inclusion for the last incident case.
