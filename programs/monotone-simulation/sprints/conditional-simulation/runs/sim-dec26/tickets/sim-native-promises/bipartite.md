# The exact complete bipartite test

Keep the [incidence rule](placement.md#the-incidence-test) for one physical link per old pair. Suppose the eligible graph is $`K_{s,t}`$ plus any isolates, where $`1\le s\le t`$. For $`v\ge4`$ the following criterion is exact for incidence.

```math
\begin{array}{c|c}
\text{smaller side} & \text{necessary and sufficient}\\[0pt]
s=1 & t\ge \binom v2\\[0pt]
2\le s\le v-2 & t\ge \binom{v-s+1}{2}+v-1\\[0pt]
s\ge v-1 & \text{always}
\end{array}
```

In particular for $`v=8`$, $`s=2`$ and $`t=14`$, the graph has exactly the 28 links needed to carry the bits, but incidence requires $`t\ge28`$. At sufficiently large old orders and with room for the padding in [the placement proof](placement.md#realizing-any-placement-that-passes), the criterion also decides existence of the HC projection on adjacent central weights. With less room failure of incidence still rules it out. Small $v$ here tests the combinatorial rule alone.

## Construction

For $`s=1`$ a star is sufficient and edge count necessary. For $`s\ge v-1`$ give one left site each color $`1,\ldots,v-1`$ and one right site each color $`2,\ldots,v`$. Place each $`i\lt j`$ on the link from left $i$ to right $j$. Colors are common to all incident labels.

In the middle range give the first $`s-1`$ left sites distinct colors from one through $`s-1`$ and use the last as an uncolored center. Use right sites colored from two through $v$. Place every pair with smaller endpoint $`i\le s-1`$ as before. The $`\binom{v-s+1}{2}`$ remaining pairs get distinct additional right sites joined to the uncolored center. Each of these private sites supplies both endpoints of its label.

## Necessity in the middle range

Use only sites incident to placed links. Call a site blank when its common set is empty, colored when it is a singleton and private when it has size two. This last case occurs exactly at degree one, since labels are distinct. Write $A$ for the set of distinct left singleton colors and $`a=|A|`$. Let $l$ count private left sites.

A blank left site is necessary. Without one, every pair avoiding $A$ would need a private left site, but $`\binom{v-a}{2}\gt s-a`$ since $`s\le v-2`$. Thus $`a+l\le s-1`$.

Suppose first that $`a\ge1`$. Move every link of a private left site to the blank left site and a fresh private right site. This still satisfies the rule. Deleting a link can only enlarge the common set at a remaining site and the new links are covered at their new right ends. The left singleton colors are unchanged. We now use at most $`t+l`$ right sites, with no private left sites. Count three disjoint demands on the right.

1. Every pair outside $A$ requires a private right site. This costs $`\binom{v-a}{2}`$ sites.
2. For every endpoint outside $A$ take one pair joining it to $A$. Its right site must supply that outside endpoint. Distinct outside endpoints require distinct sites, since each such label has only one outside endpoint. This costs at least $`v-a`$ more sites.
3. For each pair inside $A$ the right site must supply at least one endpoint. None of these sites can supply an outside endpoint. Choosing one common endpoint per such right site gives a vertex cover of the complete graph on $A$, costing at least $`a-1`$ sites.

Consequently

```math
t+l\ge\binom{v-a}{2}+v-1,\qquad
\binom{v-a}{2}-\binom{v-s+1}{2}\ge s-1-a\ge l.
```

This is the desired lower bound. If $`a=0`$, at least $`n-l`$ links with $`n=\binom v2`$ use a blank left site and hence private right sites. For $`s=2`$, either all links do so or the one remaining link needs its own further right site, giving $`t\ge n`$. For $`s\ge3`$ use

```math
\binom{v-1}{2}-\binom{v-s+1}{2}
\ge (s-2)(v-s+1)\ge s-1\ge l .
```

Thus $`t\ge n-l`$ suffices for the conclusion here too.

## Finite cross-check

[sides.py](sides.py) constructs the boundary placements and recomputes the common sets. It checks the converse numerically by a different relaxation. If there are $a$ distinct singleton colors on the left, $b$ on the right and $d$ in common, links with two colored sites carry at most $`ab-d-\binom d2`$ distinct pairs, subtracting loops and duplicate reversals. Every other link uses a private site. Allow each side any private links fitting the available sites, even when the two sides would be incompatible. Charge the necessary blank on the left. If $`t\lt n`$ and $`b=0`$, the right also needs a blank. The relaxed lower bound still reaches the table for all 19,227,932 cardinality and overlap patterns tested at $`4\le v\le64`$, $`1\le s\le v-2`$. There were 2,013 constructions including $`s=v-1`$. Replay with `python3 -B sides.py`. These are finite internal tests, with no independent reviewer implied. [Bipartite.lean](Bipartite.lean) verifies the weaker inequality (6) used in [the asymptotic proof](counts.md#the-bipartite-obstruction). The exact table above is a hand proof.
