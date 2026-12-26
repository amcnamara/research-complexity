# Allow every graph edge in the two cut signals

**A larger positive result.** Keep the face and budget of [the graph construction](graph.md). For an entire class of two-NOT prefixes, one evaluation of the remaining DAG and at most **two** additional binary OR gates suffice on the face. The NOT count becomes $`q-2`$. A prefix may inspect **each graph edge separately**. The condition is on how it uses the tree data. It includes raw weight, the old clipped weight and simultaneous counts depending on growing sets of coordinates. The rank need only obey the order specified below. Its gates need no special form.

## Rank and statement

Write $u$ for a proposed full input, $`a(u)`$ and $`b(u,z)`$ for the first and second NOT inputs. Set

```math
V(u)=2a(u)+b(u,1-a(u)) .
```

This is increasing. The first input is increasing, and when it stays unchanged the second is increasing at the same first replacement. The three threshold tests are $`a\lor b(u,1)`$, $a$ and $`a\land b(u,0)`$ in order. We allow arbitrary sharing, including paths from the first NOT to the second, and any continuation correct at the legal pair. No assumption about the cost of a completion is needed.

Set $`l=\lfloor D/8192\rfloor`$ as before, even and at least two eventually since $D$ is a power of two. Use

```math
f=D-l,\qquad g=2l,\qquad B=D-l/2,\qquad
d=\left\lfloor\frac{l}{2\lceil Bk/m\rceil}\right\rfloor .
```

Here $`f+g=D+l=r`$ and $`d=\Theta(m/k)=\Theta(\sqrt m)`$. Fix any set of at most $`l/2`$ exceptional seed positions among the $`4D-2`$ positions. Assume that with padding zero, coordinatewise comparison of the following features implies the same weak order on $V$.

* Every graph bit separately and every bit of the exceptional words separately.
* The sum over nonexceptional words of $`\sigma(|x|)`$ for the [old clip](graph.md#escaping-the-score), or any common nonnegative increasing score zero at weight $k$ with its maximum at weight $m$. Several such sums may be used.
* For every increasing Boolean function $p$ of at most $d$ positions of an $m$-bit word, the sum of $`p(x)`$ over nonexceptional words. The same positions and test are used across the sum.

Coordinate comparisons include the one-bit tests in the last item, so the raw total tree weight is covered. These features are a sufficient condition. They do not need to be constructed by the decoder, and no cost is forgiven in the given circuit. In particular one may take the rank to be **any** increasing function of the total tree weight and the individual graph bits. Taking the weight of every graph edge plus the unclipped tree weight and cutting it at any three increasing thresholds gives an explicit polynomial example. A positive threshold table and the choice $`a=[V\ge2]`$, $`b(u,z)=[V\ge3]\lor(z\land [V\ge1])`$ implement the two inputs. Unequal thresholds may give all four transcripts.

## Four placements of the OR

Use one graph packing with **four** batches of $g$ words. The construction in [the graph check](graph.md#the-graph-with-spare-vertices) has this much room too. Indeed $`4g=8l\le Q/(2048m)`$, less than $`Q/(1280m)`$ for the smaller native graph and less than $`w^2/(1024m)`$ for the direct selectors. All edges outside these $`4gm`$ coordinates are fixed identically across placements, including the separated component.

Choose $f$ nonexceptional bottom positions in $X$. The other $l$ bottom positions in $X$ are zero. All internal words of $X$ and all words of $Y$ are fixed positives. Among these $`3D-2`$ words, choose three disjoint groups of $B$ nonexceptional words each. They fit since $`3B+l/2\le3D-2`$. In each group put the supports of $`t\mapsto t+b`$ on $`1,\ldots,k`$ for translations $b$ modulo $m$ in steps of $k$ starting at zero. Every translation passes. The concatenated lists run cyclically through all positions, so each coordinate occurs at most $`\lceil Bk/m\rceil`$ times per group. Use the identity support on other fixed positive words.

Index a placement by $`i=0,1,2,3`$. In placement $i$ upgrade the first $i$ groups to the all-ones word. Put the same $f$ live words in $X$ in every placement. On the graph put the other $g$ live words in batch $i$, fix future batches to zero, and put any already chosen **losing** graph words in earlier batches. In particular, none of the earlier blocks passes $h$. The root always returns the requested OR. The physical query has $`(4D-2-f)m`$ fixed tree bits, $`Q-gm`$ fixed graph bits and all padding fixed. There is no simultaneous use of two placements in the circuit.

The upgrade from placement $i$ to $`i+1`$ pays for resetting **all** live tree words to arbitrary new values. For a nonconstant test $p$ above, a fixed positive word can pass before its upgrade only if its support meets the at most $d$ inspected positions. Hence at most $`d\lceil Bk/m\rceil\le l/2`$ of the upgraded words could pass before the change. Afterwards all $B$ pass. The gain is at least $`B-l/2=f`$. Constant tests stay fixed. For a common nonnegative score zero at weight $k$, the gain is $B$ times its maximum, also sufficient. Exceptional words stay unchanged.

Given any losing input $x$ of the requested OR at placement $i$, pin its graph batch at exactly those losing words for the next placement. All previously pinned graph bits stay unchanged, and the new batch starts from zero. The graph data can therefore only increase from that particular $x$ to **every** input $y$ at the next placement. The tree feature comparison holds for all $`x,y`$ regardless of their order. Thus for the resulting queries $`u_i,u_{i+1}`$ we have

```math
V(u_i(x))\le V(u_{i+1}(y))\qquad\text{for every } y. \qquad (1)
```

Only the next placement's fixed pins depend on the chosen losing input. They are nonuniform constants chosen before evaluation.

## Which single query to use

Start at placement zero with rank at least zero everywhere. At placement $i$, maintain rank at least $i$ everywhere. If a losing input has rank above $i$, choose it for (1) and advance. This cannot happen at three. Consequently some **fixed** placement and fixed graph pins satisfy

```math
V(u_i(x))\ge i\ \text{ on every input},\qquad
V(u_i(x))=i\ \text{ on every losing input}. \qquad (2)
```

This is the losing-input alternative in disjoint OR elimination, as in [Cruz via the native proof](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#removing-nots-and-rounding-the-bound). Here the same live tree positions are reused at every placement. Their raw values can decrease.

Take $`z=[i\lt2]`$ and $`z'=[i\bmod 2=0]`$, the complements of the two bits of $i$. Use the query $`u=u_i(x)`$ with those fixed replacements everywhere in the original circuit. At its output $C$ return

```math
C(u,z,z')\ \lor\ (z\land a(u))\ \lor\ (z'\land b(u,z)). \qquad (3)
```

If the rank equals $i$, both proposals are legal and the other terms vanish. If higher, either the first bit of $i$ understates the actual first bit, or the first bit matches and its second bit understates the actual second. The corresponding extra term is true, and (2) ensures this is a winning input. The response on the illegal pair cannot spoil the answer. The two ANDs with constants simplify to wires or zero. Both prefix inputs already occur in the shared DAG at the supplied replacements. Only two ORs can be needed, even if the original NOTs were charged at their exact cap. Every physical input has one value and every original surviving gate occurs once.

**Legal-only variant for total graph weight.** If graph dependence is through its total number of ones, a simpler construction always stays legal. Use one batch and add $`igm`$ edges inside the designated component at placement $i$. This fits since $`3gm\le3Q/8192`$ and the component has $`(1/25+o(1))Q`$ edges. Now (1) holds for **every** $`x,y`$ if the rank is increasing in tree aggregates and graph weight. The four rank ranges in order have total span at most three, so one is constant. Supply its legal pair with no extra gates.

## Scope and checks

The conclusion holds in particular for cheap prefixes that charge the entire graph, even at nonuniform prices on its edges. It does not cover arbitrary location-dependent signals in the tree. The construction concerns cutting two NOTs once. The resulting OR has no fresh HC input for a second application. Nothing here changes the comparison of asymptotic K3 budgets.

[Ascend.lean](Ascend.lean) checks selection under the losing-input move for any cap, the two-bit recovery against arbitrary illegal replies, and the two integer inequalities for group sizes and gains. The graph, cyclic balancing, circuit interpretation and price remain hand arguments. Run from the checkout root

```sh
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/Ascend.lean)
```

Lean 4.19.0 reports `propext` and `Quot.sound` for `recover`, `gains` and `room`, and additionally `Classical.choice` for `select`. This is local formal coverage. Independent review remains open.
