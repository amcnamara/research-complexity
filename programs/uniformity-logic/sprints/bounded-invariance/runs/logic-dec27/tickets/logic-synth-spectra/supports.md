# Which three disagreement spectra can occur together?

For one sentence, let $A,P,M$ be the sets of sizes admitting a disagreement on an arbitrary digraph (loops allowed), on a spanning directed path, and on a loopless undirected perfect matching, respectively. In each disagreement the input graph stays fixed. Only the auxiliary successor changes.

**Converse to the periodicity bound.** Every ultimately periodic triple satisfying

```math
P\subseteq A\subseteq\{2,3,4,\ldots\},\qquad
M\subseteq A\cap\{4,6,8,\ldots\}
```

is realized by **one** ordinary two-variable sentence over just $E,S$, effectively from the three finite descriptions. Counting quantifiers are unnecessary for this direction. These conditions are necessary by class inclusion, parity, and symmetry. There is at most one successor below size two. On two points the unique matching admits an automorphism interchanging the two traversals. The [upper bound](paths.md) applied via the adjacent exchange gives the remaining necessity, effective ultimate periodicity.

## A size test using only the two edge relations

First build a sentence $`\psi_B`$ for one target set $`B\subseteq\{2,3,\ldots\}`$. Choose a period $`p\ge4`$ (take a multiple if needed), threshold $`h\ge8`$ and set of allowed residues $I$ from that threshold onward. Give positions ranks from one in the auxiliary traversal. Use the unary test

```math
D(x) = \exists y\,(S(x,y)\land E(y,x)).
```

Write $`\mathrm{prev}_j H`$ for testing a unary formula $H$ exactly $j$ ranks earlier. Start with $H$ at distance zero. Each further step wraps the preceding test in $`\exists y\,(S(y,x)\land \cdots(y))`$, alternating variable names. Use the absence of a predecessor or successor for **first** and **last**. At the last vertex $`\mathrm{prev}_{h-1}\top`$ tests size at least $h$ and $`\mathrm{prev}_{k-1}\mathrm{first}`$ tests size exactly $k$. These are finite formulas of two names.

* For each permitted short size $`k\lt h`$ take the exact-size test together with $D$ at the first vertex.
* For sizes at least $h$, require

```math
\forall x\,\left(
 D(x)\leftrightarrow
 \left(\neg\mathrm{last}(x)\ \land
  (\mathrm{first}(x)\lor(\mathrm{prev}_p D)(x))\right)\right).
```

At the last vertex also require the disjunction of $`\mathrm{prev}_j D`$ for $`1\le j\le p`$ with $`(1+j)\bmod p\in I`$. Take the disjunction of the short and long alternatives. All tests at named endpoints require existence of the endpoint. An empty disjunction is false.

There is no recursion in the syntax. Both copies of $D$ expand to the displayed edge test. By induction on the rank the long clause forces exactly the marks

```math
1,\ 1+p,\ 1+2p,\ \ldots \quad\text{strictly below }n .
```

The most recent mark is at a unique distance $j$ between one and $p$ from the last vertex. In particular the distance is $p$ when $`n\equiv1\bmod p`$, since there is no mark at the last vertex. This proves that on every graph, truth forces membership of the size in $B$. Every true instance has a marked first vertex.

## Realizing both answers on a common graph

At a permitted size use the traversal in increasing label order and the marks just described. At a short size retain only the first mark. We specify graphs by these labels.

* **Directed path.** Exchange positions $`i,i+1`$ for each marked $i$ in a copy of the increasing list, and use the resulting list as the path for $E$. These blocks are disjoint and all edges between successive blocks go forward in the original list. Precisely the marked pairs have a backward edge. Thus $`\psi_B`$ accepts. Use the path $E$ itself as the second auxiliary successor. It has no backward edge, so the required first mark is absent.
* **Digraph with a loop.** Add one loop to the preceding path. The two answers stay unchanged since a genuine successor is irreflexive.
* **Perfect matching at even sizes from four.** Match $i$ with $i+1$ at each mark. At short sizes complete the matching arbitrarily, since only the first mark is tested. At long sizes there are $`m=\lceil(n-1)/p\rceil`$ marks. The number of unused ranks is even and at least four. Indeed $`m\le (n+2)/4`$, so $`n-2m\ge n/2-1\ge3`$. Sort the unused ranks and pair the lower half with the upper half in order. Each new pair differs in rank by at least two. Thus there are no unintended marks. To reject, exchange the second and third positions of the auxiliary traversal. The fixed partner of the first vertex is now third.

## Combining the three tests

Use disjoint guards determined solely by $E$.

| Guard | Test |
|---|---|
| There is a loop | $`\psi_A`$ |
| No loop and some edge lacks its converse | $`\psi_P`$ |
| No loop and all edges have converses | $`\psi_M`$ |

Each guard takes only two names. Disjoin the three guarded sentences. A directed path of size at least two selects the second branch, and every matching selects the third. In the unrestricted class the first branch realizes all of $A$, while the other two can only give disagreements inside $`P\cup M\subseteq A`$. This proves simultaneous realization, including arbitrary finite exceptions. In particular one can eliminate counting **for these three spectra jointly** after computing their periodic descriptions. This gives no equivalence on each individual graph.

For example, choose all three sets equal to the even integers from four with six deleted. The first failure in each class is four. Restoring six preserves every answer to the question of existence of failure **up to** an input bound. A first-failure test alone therefore cannot supply the exact-size inspector.
