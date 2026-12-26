# Reading inputs and sharing gates at the first K3 crossing

**Supervisor · transfer · candidate.** Consider an exact deterministic increasing match to the two balanced graph counts in [SHARE's first crossing test](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/first.md). At the endpoint with no missing graph edges, suppose the tree rejection bit has the representation below. If the bottom blocks have polylogarithmic width in the graph order $w$, then

```math
R(B+1)=\Omega(\log w).
```

Here $R$ counts reads through bottom blocks and $B$ bounds consecutive gates with two uses. In particular, even with overlapping blocks, arbitrary depth and many shared gates, bounded reads require a logarithmically long run of shared gates. This extends the disjoint majority example in the linked note. The premise concerns a representation of the endpoint function. An arbitrary positive circuit need not have it.

## Input from the pin comparison

K3 has two tree votes and HALF-CLIQUE on $`Q=\binom w2`$ graph positions. Count zeros. The proposed match sees the entire tree word and two graph counts on a fixed partition of sizes $`\lfloor Q/2\rfloor,\lceil Q/2\rceil`$. It ignores the original unused suffix. It agrees on the number of rejections at each remaining weight after **each** value of **each** named pin. Let $V$ be its rejection bit on tree zeros when all graph bits are one.

Use [the proposed coefficient bound (3)](https://github.com/amcnamara/research-complexity/blob/c01083864c2ef47f01b1296ad5b4d947a06001d7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/first.md#a-restriction-on-the-endpoint-polynomial) as a premise. Let $J$ be the first total zero count with a graph crossing. It equals $`w/2+O(1)+t`$ with $t$ the polylogarithmic minimum branch loss. For the multilinear expansion $`V(x)=\sum_S a_S\prod_{i\in S}x_i`$, the coefficient of $`q^J`$ in the rejection probability at independent zero bias $q$ is $`\sum_{\lvert S\rvert=J}a_S`$. Its magnitude by (3) is at least $`\exp((w/2)\ln w-O(w))`$. Each $`|a_S|\le 2^J`$ by expansion of a Boolean truth table on $S$ with other variables zero. Hence

```math
\log_2 \#\{S: |S|=J,\ a_S\ne0\}\ \ge\ J\log_2 w-O(J). \qquad (1)
```

The conversion uses $`t\ln w=o(w)`$. The rest of the argument uses only (1).

## The representation

Allow a finite acyclic diagram with one root. Each bottom port reads any zero-preserving Boolean function of at most $D$ tree positions. Each raw position belongs to at most $R$ port lists. Count separate uses of the same block separately in this read parameter. This counts incidences, without charging multiple physical copies of its computation.

Each internal gate uses at most a fixed $d$ inputs and vanishes on words of weight zero or one. Examples include binary AND and ternary majority. Its output can feed at most two ports of later gates, counting multiplicities. Repeated arguments are allowed. Along every directed path at most $B$ **consecutive** internal gates have two uses. Many such runs can be separated by gates with a single use. The hypothesis concerns the specified logical gates before a binary implementation. Wires and fan-out are free in the original size model. No lower bound on the cost of implementing these gates is assumed.

## One expansion on the DAG

Multilinearize after each substitution, using $`z^2=z`$ for every still unexpanded Boolean signal. Process gates from root to inputs in an order that visits each gate after all its users. In one term, a gate that occurs is expanded **once**, even when several selected parents requested it. Choose one nonzero monomial of its truth polynomial. It selects at least two child ports because the constant and linear coefficients vanish. Any nonzero final coefficient has a trace of such choices, followed by a nonempty monomial from each selected bottom port. This follows by distributivity before cancellation. The selected bottom monomials have union exactly the resulting support $S$.

Orient selected arcs from user to argument. For a trace on $J$ positions let $A$ count arcs into bottom ports. As every selected bottom port meets $S$, we have $`A\le RJ`$. Let $U$ count selected internal vertices with zero or one incoming arc, $H$ those with two. Counting arcs at their sources and destinations gives
```math
2(U+H)\le U+2H+A,\qquad U\le A.
```

For a vertex with two incoming arcs assign level one plus the greatest level among its two-incoming-arc parents, taking the empty maximum as zero. Every such vertex has two uses in the given diagram. Levels are at most $B$. Fix a level $j$ and take the set of all vertices with assigned level at least $j$. Both arcs entering each level-$j$ vertex come from outside this set. Inside the set every vertex has outgoing degree at least its incoming degree. Summing cancels all internal arcs, so the number entering is at most the number leaving. Arcs leaving can end only at bottom ports or at the $U$ vertices. At most $`A+U\le2A`$ arcs do so. Thus each level has at most $A$ vertices. In particular

```math
U+H\le (B+1)A\le (B+1)RJ . \qquad (2)
```

One can equally level these vertices according to the longest run ending there in the original diagram. Levels still strictly increase along selected arcs between two such vertices. This is the convention used by the finite replay.

## Counting supports

For the fixed diagram, write a $d$-bit port mask for each visited internal gate in the fixed order. The root and all next visited gates are determined while reading the masks. Thus at most $`2^{d(B+1)RJ+1}`$ strings suffice for the internal choices. For any one such string used by a support of size $J$, all its bottom ports together touch at most $`DRJ`$ raw names. This allows at most $`\binom{DRJ}{J}\le(\mathrm eDR)^J`$ different supports of size $J$, even if bottom functions have large expansions. A root that is just a bottom function fails (1) when $`D\lt J`$.

Combining with (1) gives
```math
d(B+1)R+\log_2(\mathrm e DR)\ \ge\ \log_2 w-O(1).
```
For $`D=(\log w)^{O(1)}`$ use $`\log_2 R\le R`$ to get the stated bound. No formula expansion is charged as physical size. Unrestricted OR gates can produce a one-child monomial, higher fan-out breaks the level count, and repeated bottom reads can exhaust the bound. Exact balanced matches without these restrictions remain open.

## Checks and scope

[TraceCounts.lean](TraceCounts.lean) checks the layer arithmetic and summation in (2) from the arc inequalities. Lean 4.19.0 at trust zero with warnings fatal reported only `propext` and `Quot.sound`. [trace_counts.py](trace_counts.py) compares the supports obtained by Boolean differences with reachable port covers on 6,492 ternary majority diagrams of one to four gates with four overlapping OR blocks. It checks 884,424 traces and 192,441 nonzero coefficients. The graph cut argument, support encoding and use of (1) are hand arguments. Independent review and priority remain open.

```sh
r=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports
python3 -B "$r/trace_counts.py"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$r/TraceCounts.lean"
```
