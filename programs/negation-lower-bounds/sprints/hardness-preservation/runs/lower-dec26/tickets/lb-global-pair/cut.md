# A positive cut test for a regular obstruction to a half clique

**GLOBAL · candidate.** There is a polynomial price at every fixed logarithmic surplus when the native **no graph is regular**, even if the yes graph is arbitrary. The no graph can more generally have a complement with a fractional regular factor of nonbipartite support, subject to the excess bound below. One circuit works for whole classes of graphs, without computing a factor or a labelling. The argument uses no matching lower bound and no ordinary circuit premise.

## Work on the complements

Use $`v\ge 3`$ vertices, $`N=\binom v2`$, $`k=\lceil v/2\rceil`$. On complementation the native no graph becomes a graph $G$ with independence number less than $k$. The native yes graph becomes $F$ with an independent set of size $k$. The desired positive circuit in these coordinates accepts $G$ and rejects $F$. Interchanging AND and OR and interchanging the constants produces the requested native separator, at identical price. This duality follows by induction and uses no complemented physical input.

Fix an integer $`1\le r\lt v`$ and $`0\le u\le v`$. The circuit in complement coordinates will

* accept every graph with a fractional $r$-factor of nonbipartite support,
* reject every graph with an independent $k$-set and at most $u$ vertices of degree greater than $r$, and also any graph of minimum degree below $r$.

A [fractional factor](https://koreascience.or.kr/article/JAKO201116563335768.pdf#page=2) assigns each present edge a weight in $[0,1]$ and gives every vertex incident weight $r$. Give absent edges weight zero. Support means the edges of strictly positive weight. An independent $k$-set would require at least $`rk`$ weight crossing to the other side of capacity $`r(v-k)`$. At equality all support edges would cross. This proves disjointness for both parities of $v$.

The gate bound is

```math
O\!\left(2^u(v+1)(N+1)^3\right). \qquad (5)
```

Let $d$ denote the edge count of the native no graph minus that of the native yes graph, so $`|F|=|G|+d`$. If $G$ has the indicated factor, put $`b=2|G|-rv\ge0`$. For any $F$ passing the minimum degree test the sum of the excess degrees over $r$ is $`b+2d`$. Thus we may take $`u=\min(v,b+2d)`$. In particular one fixed degree polynomial suffices whenever $`b+2d\le C'\log_2 N`$ for fixed $`C'`$. For regular $G$ take its own degree and unit weights. It must be nonbipartite since every bipartite graph has an independent $k$-set. Here $`b=0`$. In the other direction, a regular native **yes** graph always has bipartite complement by the same count, also true at degree zero in the complement. An odd cycle test alone then suffices for any opposing graph.

## Circuit

Use a fixed family of red vertex sets $R$ realizing every red and blue choice on every set of at most $u$ vertices. This is the [universal set condition of Naor, Schulman and Srinivasan](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/splitters.pdf#page=2). Each requested assignment is hit by a random fair colouring with probability at least $`2^{-u}`$. There are at most $`3^v`$ requests, so $`\lceil 2^u(2v+1)\rceil`$ independent trials suffice by the union bound. Hardwire a successful family. Write $L$ for the blue complement of $R$.

For each input edge position $e$ give it a flag $`a_e`$ when **both** endpoints see at least $r$ incident edges other than $e$. Under the minimum degree guard this flags every absence and every present edge with both ends of degree above $r$. Call those vertices high. The flags are computed by positive thresholds.

For each red set use $`p=|R|`$, $`c=\binom p2`$, $M$ the number of flags on red pairs and $B$ the number of present blue edges. Define an auxiliary graph by retaining a present edge $e$ precisely when

```math
2(rp+M+B)\ \ge\ rv+2c+{\bf1}_{e\subseteq R}a_e . \qquad (6)
```

This is a **positive** threshold. Count blue edges and red flags twice, except that the red flag at the very position being tested counts only once. Move the fixed constant $`2rp`$ to the fixed threshold. A nonpositive threshold is constant one. The final circuit requires minimum degree at least $r$ and an odd cycle in the auxiliary graph for **every** red set.

To test for an odd cycle, use two copies of each vertex, with an edge crossing between opposite copies for each retained edge in either orientation. Test reachability of some vertex's other copy from its first copy. A path projects to an odd closed walk, which contains an odd cycle by splitting off repeated vertices. The converse follows by following the cycle. Boolean transitive closure by allowing one more intermediate vertex per stage has $`O(v^3)`$ positive gates. Each of the $N$ tests (6) can use its own unary prefix count on at most $`2N`$ wires, at $`O((N+1)^2)`$ gates. The flags and initial degree guard fit within (5). All uses of an input or a previous gate allow free fan-out.

## Why all support edges survive

On $G$ fix a fractional $r$-factor. Let $`W_R,W_L`$ be its weights internal to the two colours. Counting incident weight on the red set gives

```math
W_R-W_L=rp-rv/2 .
```

Every edge of weight less than one has a flag. Indeed if present, each endpoint must have degree greater than $r$ to reach incident weight $r$. Thus $`M\ge c-W_R`$, while $`B\ge W_L`$. These give $`2(rp+M+B)-rv-2c\ge0`$. If a red edge of positive weight has a flag, the first inequality is **strict**, because its flag contributes one while its missing weight is less than one. The doubled margin is an integer, hence at least one then. This proves (6) for every support edge, so the odd cycle in the support survives every colouring. The real weights never enter the gates.

## Why one colouring suffices for rejection

On a passing $F$ choose an independent $k$-set $S$ and put $`T=V\setminus S`$. Use a colouring with every high vertex of $T$ red and every high vertex of $S$ blue. Colours of all other vertices are immaterial.

Write $`D=2|F|-rv`$ and $E$ for the sum of degree excesses in $R$. It is also the sum in $T$ because the sets agree on high vertices. Let $A$ be the number of red edges, $H$ the number of **present** flagged red edges, and $J$ the number of edges internal to $T$. All $H$ edges lie in $T$. Counting degrees on $R$, then on $T$ using independence of $S$, gives

```math
\begin{aligned}
M&=c-A+H,\\[0pt]
2(A-B)&=2rp+2E-rv-D,\\[0pt]
2J&=2r|T|+2E-rv-D.
\end{aligned}
```

Hence the margin before charging the edge in (6) is

```math
2(rp+M+B)-rv-2c
=2H+D-2E=2(H-J)+r(2|T|-v)\le 0 . \qquad (7)
```

With strict inequality every edge fails. At equality every internal edge of $T$ is a flagged red edge, so its own charge makes it fail (6). In either case the retained graph lies across the cut $`S,T`$ and the odd cycle test fails. This argument includes odd $v$, where the last term in (7) is strictly negative.

## Check and scope

Run these from the ticket directory.

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Cut.lean")
python3 -B cut.py
```

[Cut.lean](Cut.lean) checks the count identity, regular survival, internal-edge rejection and fractional rounding. In the last two statements use doubled units for totals, with the edge charge zero or one. All four declarations passed Lean 4.19.0 with assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](cut.py) verify 319,692 choices of cover and agreeing colouring through six vertices, with 157,106 ties having an internal edge and 103,616 cases with an unmarked internal edge. They also check 11,484 regular cases and 5,120 half-integral support edge tests including 80 where the unit charge is tight. The graph counts, reachability, universal family and price are hand proofs.

For an example beyond integral factors, take two disjoint odd cycles in $G$ and use weight one half on each edge with $`r=1`$. No perfect matching exists there. The size in (5) depends on the number of high vertices on the **other** side, so this example alone gives no small bound at arbitrary orders. If $G$ has isolates, no positive $r$ as above works. The test makes no universal assertion for irregular pairs.
