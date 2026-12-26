# Which comparisons preserve native HALF-CLIQUE?

**NATIVE · candidate for [native](../../../../../../OBLIGATIONS.md).** On **two adjacent central weights**, any successful perfect matching must compare the two copies of each label with one another. On **one central weight**, comparing both copies of even one label with other labels forces quadratically many physical vertices. This order can be attained on one weight. All claims concern exact representations.

## One layer, two copies

Use the [benchmark](../../../../../../../negation-bounds.md) and the [two-copy model at the prior revision](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#model-and-quantifiers). Old and physical orders, edge counts, thresholds and central intervals are

```math
n=\binom v2,\qquad k=\lceil v/2\rceil,\qquad
N=\binom V2,\qquad K=\lceil V/2\rceil,\qquad
I_j=[\lceil j/3\rceil,\lfloor 2j/3\rfloor]\cap\mathbb Z .
```

We take $v$ sufficiently large. An old input $x$ is a set of labelled pairs. Native HC tests whether it contains all pairs of some $k$ vertices. The physical test uses $K$. The forbidden set $R$ contains all positions read negatively, including any also read positively. Let $U$ be the other physical pairs.

Start with two wires for each old pair, called its **label**. Compare disjoint pairs of wires, retaining both AND and OR. A comparison between copies of the same label is equivalent to two raw outputs. A **mixed** comparison involves different labels. We include partial matchings by transmitting each unmatched wire raw. The full matching case uses every wire in a comparison. Place all $`2n`$ outputs $C(x)$ on distinct links of $U$. Every other link is a fixed constant. A site is a physical vertex incident to some output link. Write $h$ for the number of sites.

The matching, link assignment and constants are fixed before the input within the block. The physical HC bit must equal the old bit throughout the block. Thus a positive old graph gives some physical $K$-clique. Its data requirements are precisely that each output whose link lies in this clique must be high. Call those links **active**. Constants do not change. In particular any other input satisfying all these requirements must also give a physical clique. No uniformity or rule for picking the clique is assumed.

The comparison vector has weight $`2|x|`$ by conservation, so $d$ consecutive old weights span $`2d-1`$ physical weights. For the circuit application the sprint assumes eventual polynomial ordinary size. We additionally need a polynomial signed source correct on **every** graph in a suitable central physical band with these fixed negative positions. The necessities here use only exact preservation of the native bit. They make no existence claim for a signed source.

## When both copies meet other labels

Suppose label $e$ has two mixed comparisons with partners $f,g$ (possibly equal). Take any $`b\in I_n`$. Choose a $k$-set $S$ containing the ends of $e$, excluding every endpoint of $f,g$ other than the ends of $e$. There are $`1\le j\le4`$ excluded vertices. Neither partner is internal. Plant the clique on $S$ and keep the excluded vertices isolated. To reach $b$ use the pool of all edges from remaining outsiders to a fixed $`k-3`$ members of $S$. With $`M_0=\binom k2`$ and $`p=(v-k-j)(k-3)`$, the margins obey

```math
\min(b-M_0,\ p-b+M_0)\ \ge\ v^2/24-O(v).
```

Indeed the leading coefficients for $`M_0,p`$ are $`1/8,1/4`$ and those of the central endpoints are $`1/6,1/3`$.

Remove $e$ and add the **distinct** members of $`\{f,g\}`$. The old graph becomes negative. The excluded vertices have degree at most two and the other outsiders still have degree at most $`k-3`$. The only possible $k$-set left is missing $e$. Yet in each comparison involving $e$ the two outputs stay fixed as the input pair swaps. All other outputs can only increase. Every previously accepting physical clique survives.

* For $`f=g`$ this is impossible even on weight $b$ alone.
* For $`f\ne g`$ it is impossible on weights $`b,b+1`$ together.

Thus on two adjacent central weights each label has at least one raw output. The mixed comparisons of a partial matching now form a matching on **labels**. In a perfect matching even one mixed comparison would leave its labels with no possible self-comparison, hence two mixed comparisons each. Only self-comparisons remain possible. If distinct labels are required throughout a perfect matching, no such representation exists at any physical order.

## A single layer still has a cost

Keep $`f\ne g`$ and assume correctness only at $b$. On the labels form the simple graph of mixed comparisons. Its maximum degree is at most two. In the pool above choose $`2r`$ mutually nonadjacent labels $J$, for $`r=\lfloor v^2/64\rfloor`$. Greedy deletion gives at least $`p/3\ge2r`$ choices in an independent set. Fix $`b-M_0-r`$ other pool labels outside $J$, possible by the margins. Vary a set $`H\subseteq J`$ of size $r$ and include just these members of $J$. Denote the resulting positive graph by $`x_H`$. Even on arbitrary subsets of $J$ each physical output is constant or one membership bit. No comparator sees two distinct free labels.

Choose one accepting physical clique for each $H$. Deleting any $`i\in H`$ alone must kill this particular clique. Indeed, if it survived at the unpromised weight $`b-1`$, we could then remove $e$ and add $f,g$ as above. The resulting old graph is negative, **back at weight** $b$, and by coordinatewise domination that same physical clique survives. This uses no correctness off the promised layer.

The chosen clique's intersection with the $h$ sites determines $H$. If two distinct words $`H,H'`$ had the same pattern, their active data links would be identical. For $`i\in H\setminus H'`$ no such link can require the bit of $i$ since it is high under both words. All these links thus survive its deletion from $H$. The constant links of the first clique stay fixed even if the two cliques use different nonsites. This contradicts indispensability. Counting patterns now gives

```math
2^h\ \ge\ \binom{2r}{r}\ \ge\ \frac{2^{2r}}{2r+1},
\qquad
V\ge h\ge (1/32-o(1))v^2 . \qquad (1)
```

The loss of one unit of old weight in the auxiliary deletion is essential to this argument. The comparison vector itself can be injective.

## What a remaining link must certify

Suppose every label has at most one mixed comparison. On each output write a list of labels by the following rule.

| Output | Listed labels |
|---|---|
| Raw bit, including either output of a self-comparison | Its own label |
| Mixed AND | Both labels |
| Mixed OR | None |

Each label occurs exactly twice in these lists. Every label listed on a high output is present. Take a graph at weight $b containing a clique on $S$ with every outsider of degree at most $`k-3`$. Fix **one** accepting physical clique. For every internal $e$ there must be an active link listing $e$.

To see this, delete $e$ and add an absent label. If $e$ has a mixed partner that is absent, add that partner. Otherwise choose any absent label, which exists at the central weight. The new graph has the same weight and is negative since each outsider still has degree at most $`k-2`$. The chosen clique must lose a high link. Only $e$ fell and its mixed partner, if any, is high at the end. Hence no OR can fall. Only a raw bit of $e$ or an AND involving $e$ can fall, proving the claim simultaneously for all internal pairs. In particular when the absent partner is added the comparison itself stays fixed and a raw link is forced. We ignore ORs only when counting these certificates. Their actual links remain present and charged.

## Sharpness for one weight

For a fixed comparison layer and a single old weight $b$, the obvious necessary condition is

```math
|x|=|y|=b,\quad C(x)=C(y)
\quad\Longrightarrow\quad
\mathrm{HC}(x)=\mathrm{HC}(y). \qquad (2)
```

If (2) holds, $`V=O(v^2)`$ suffices for every support with $`|R|\le C_0 V^2/(\ln V)^2`$ for any fixed $`C_0\gt0`$. In fact a star of $`2n`$ eligible links and enough padding space suffice.

To see that (2) is possible even for perfect matchings requiring different labels, arrange the $n$ labels in odd cycles of lengths at least three. Use one cycle for odd $n$, lengths three and $`n-3`$ for even $`n\ge6`$. Compare neighboring labels using their separate copies. Each output pair determines the sum of its two inputs. Two words with identical outputs have alternating differences around each cycle, necessarily zero by odd length. This is the odd-cycle case of the [incidence matrix criterion of Hessert and Mallik, v1, p. 1](https://arxiv.org/pdf/2201.02580v1#page=1) ([journal](https://doi.org/10.1080/03081087.2022.2035307)). This layer satisfies (2) at every weight individually. The physical construction below uses $b$, so the adjacent-weight impossibility still applies.

### Records for a guessed graph

Take $`V=8192n`$ for definiteness. The average eligible degree is $`V-1-2|R|/V\ge2n`$ eventually. Fix the center and $`2n`$ distinct eligible neighbors. Use independent parts of vertices, each vertex a local record of named bits. In distinct parts link records by constant one exactly when they agree on every common bit, except at the specified data links. All other constants here are zero. A transversal chooses one record per part and therefore enforces consistent names.

* Guess all $n$ old bits $y$ and $v$ old membership bits. Use a counter for each list enforcing respective sums $b$ and $k$. For every old pair include a part with the at most eight records on its two memberships and guessed edge which satisfy that joint membership implies the edge.
* For each comparator make a part with its at most four possible records, naming the two guessed inputs and both sorted outputs consistently. For an unmatched wire the guessed output already has its old name.
* Give the center a singleton part with no names. Make a part per output bit. Its actual leaf requires the guessed output one and its dummy requires zero. Only the link from the center to the actual leaf carries the corresponding true bit of $`C(x)`$. The center to dummy link is constant one.

A counter on $a$ bits uses at most $`37a`$ vertices. Pad to a power of two $`P\lt2a`$ with zeros and give each input a part with at most two records. At level $i$ of the addition tree use $`iP/2^i`$ full adders, one part per adder with at most eight records for its three inputs and two outputs. Each addition starts with carry zero and uses its final carry as the top bit. There are fewer than $`2P`$ adders. Prescribe the root bits by one singleton record. This gives at most $`18P+1\le37a`$ vertices. The whole construction before padding uses at most $`37(n+v)+8n+4n+4n+1\le100n`$ vertices.

An accepting transversal is exactly a guess $y$ of weight $b$ with an old clique and with the ones of $`C(y)`$ contained in those of $`C(x)`$. On the promised layer both vectors have weight $`2b`$, so they coincide. By (2) the actual input is positive. Conversely for a positive input use $`y=x`$ and its clique. There are no guess inputs supplied to the circuit. The existence of records is measured by the physical HC bit itself.

### Padding to the physical threshold and promise

Here is the padding also used for the smaller constructions. Suppose the initial graph has $p$ parts and $z$ vertices in excess of one per part. Allow also a separate group of $`a_0`$ vertices with no links outside that group, permitted to carry some outputs internally. The star uses $`a_0=0`$. Assume $`p,z+a_0\le V/64`$. Add $`K-p`$ singleton parts fully joined to other parts. The remaining $`V-K-z-a_0`$ vertices are independent spares with one optional constant link to a fixed representative in each part except two new singleton parts. No spare reaches degree $`K-1`$ and $`a_0\lt K`$. Thus a physical $K$-clique is exactly a transversal clique extended by the new singletons.

With all optional links low let $c$ count constant ones and $F$ count options. Then

```math
F=(V-K-z-a_0)(K-2),\qquad
\binom{K-p}{2}\le c,\qquad
c+2n\le\binom{K+z+a_0}{2}\le N/3,\qquad c+F\ge2N/3.
```

Indeed $`K+z+a_0\le13V/25`$ while $`K-p-1,V-K-z-a_0,K-2\ge12V/25`$ eventually for both parities. For a physical band starting at $`w\in I_N`$ and an old block starting at $a$, set exactly $`w-2a-c`$ options high. The inequalities ensure this lies in $`[0,F]`$ even at the extreme starts $`0,n`$. The physical weight is $`w+2(|x|-a)`$. All forbidden positions are constants with their two polarities fixed consistently. Take $`a=b`$ for the star.

Hence (1) is tight in order when a label has two mixed comparisons and (2) holds. Even though $`N=O(n^2)`$ here, using one block per weight alone gives no growing negation saving.

## Verification and comparison

[Exchange.lean](Exchange.lean) proves `sound`, `loss` and `required` for the listed-label test, `dominates` for a label with no raw output and all partners switching on, `distinguish` for the pattern injection assuming unary behavior and the deletion test, `odd_cycle` for periodic sequences and `same_weight` for containment given the fiber condition. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` across these results. The graph instantiations, count asymptotics, record construction and padding are hand arguments.

[exchange.py](exchange.py) exhausts 764 partial matchings on eight wires and 945 perfect matchings on ten, checking all input words. This includes 34,080 same-weight exchanges with at most one mixed partner, 5,760 same-weight collisions with a double partner and 16,320 tests of domination across adjacent weights. It also checks 54,584 cycle words, 9,800 comparisons of free subsets on an independent filler example and 38,980 integer capacity cases. These are internal finite tests. From this directory use a built project at the pin above.

```sh
python3 -B exchange.py
file="$PWD/Exchange.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Cook, Filmus and Lê v3, Section 2.4](https://arxiv.org/pdf/1208.2721v3#page=5) ([journal](https://doi.org/10.1145/2635822)) give the comparator model. [Kardeş v1, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) uses multipartite compatibility for a monotone projection. The [prior native construction](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#native-threshold-shift-and-selector) counts old memberships. Here the star also counts the guessed input and uses equal weight to verify the whole comparison vector. The new obstruction being tested is whether lost labels can be certified by other outputs of one layer on the native promise. Neither comparator injectivity alone nor a single-input influence count settles that question. Independent verification and priority remain open.
