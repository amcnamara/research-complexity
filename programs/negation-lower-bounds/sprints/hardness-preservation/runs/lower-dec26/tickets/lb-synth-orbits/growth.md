# Direct clique substitutions spend at least a squared logarithm per pair

The [placement bound](cover.md) needs substantial coverage of the previous no graph in a lift. Here is a different obstruction **without** that assumption. It even allows every link to start with an unrelated projection. The restriction is now on the forward projection and its source promise.

Use the [same native model](cover.md#model-and-conclusion). Take a price $`s\ge 2N^2`$ and a gap $`0\lt\delta\le e^{-24}`$. At a given forward link suppose these conditions hold.

1. The source has $u$ vertices. Its positives are all $p$-cliques with the other vertices isolated. Its negatives include all complete $c$-partite graphs (allow empty parts), $`2\le c\lt p\le u`$. When $c=p-1$, it suffices that the negatives include just all **balanced** such graphs, with part sizes differing by at most one. All negatives used are $c$-colourable.
2. There are source laws on the two signs of directed gap at most $`\delta`$ at price $s$. They need not put positive mass on every promised input.
3. A single map to the native graph at this link uses constants and positive input wires, allowing repetitions. For **every** source positive its image contains some member of the native yes orbit. For **every** required source negative its image is contained in some member of the native no orbit. These inclusions allow arbitrary graph-dependent thinning of positives and enlargement of negatives before relabelling.

These hypotheses describe a standard one-pair transfer. A test restricts through the fixed wires at no extra cost. Thinning, enlargement and common uniform relabelling can only improve the directed bound. The all-input guarantee in item 3 matters.

Write $Y,Z$ for the respective native edge counts. Then

```math
Z-Y\ \ge\ \frac1{64}\ln^2(1/\delta).
\qquad (5)
```

If all forward links arise this way, the parameters and map may change from link to link. Each reverse link at gap below one cannot decrease the edge count, by testing the threshold at the earlier count. All thresholds on $N$ bits cost at most $2N^2$ positive gates by unary prefix counting. Hence

```math
K\le 64N/\ln^2(1/\delta).
\qquad (6)
```

At every fixed $`\delta=N^{-B}`$ with $`B\gt0`$ this is $`o(N/\log N)`$. Even a construction using another method on some links can have only this many forward links of the stated kind, since every link of the single-orbit list has nondecreasing edge count.

## The number of wires used

Put $j=c+1$. Let $m$ count variable output positions including repetitions, and let $b$ count constant ones. Make a graph $D$ of the source pairs used at least once. For every $p$-set $S$, $D[S]$ requires more than $c$ colours under the full promise. Otherwise complete such a colouring to all $u$ vertices and put in all edges between colours. Its image contains the image of the planted clique on $S$, impossible for opposite signs of an increasing native target. A graph requiring more than $c$ colours has at least $`\binom j2`$ edges. Take a vertex-minimal subgraph still requiring that many colours. It has at least $j$ vertices and minimum degree at least $c$, since otherwise a colouring extends on restoring the deleted vertex.

For the balanced-only option, $c=p-1$ forces **every** pair to be used. If a pair in $S$ is missing, give its endpoints one common colour and each remaining member of $S$ its own colour. Place the doubleton in a part of size at least two, which exists since $`u\gt c`$, then fill out the balanced sizes with unused vertices. This also contradicts the promised images. In either case each planted clique turns on at least $`\binom j2`$ variable positions.

Average over **all** placements of the planted clique and separately over all permutations of a balanced partition. Write $P,Q$ for the fractions of possible edges in these two source graphs. Each variable position has those same two means. Thus

```math
P=\frac{p(p-1)}{u(u-1)},\qquad
mP\ge\binom j2,\qquad Y\le b+mP,\qquad Z\ge b+mQ .
\qquad (7)
```

This averaging is a count from the promised projection. It makes no uniformity assumption on the source gap witnesses.

## The price of guessing part of the plant

A fixed $j$-clique test costs at most $`\binom j2\le m\le N`$ gates, and no negative sample can pass. Averaging its success over the choice of $j$-set on an arbitrary positive sample gives $`\binom pj/\binom uj`$. Hence with $`z=\ln(1/\delta)`$, $`r=(u-p)/u`$, $g=p/u$, we have

```math
24\le z\le\ln\frac{\binom uj}{\binom pj}
\le\frac jp\ln\binom up
\le\frac{2j}{g}\sqrt r .
\qquad (8)
```

Indeed the average of the first $j$ terms $`\ln((u-i)/(p-i))`$, starting at $i=0$, is at most that of all $p$ terms by monotonicity. In particular $`p\lt u`$ and $`u\ge 24/\ln 2`$. For the last bound choose the $ur$ omitted vertices and use $`r\ln(e/r)\le 2\sqrt r`$. The latter also follows from $`\ln x\le x-1`$ at $`x=1/\sqrt r`$.

## Density difference, including near-full cliques

We claim $`Q-P\ge r/4`$. The balanced partition maximizes the number of crossing edges by smoothing part sizes, so $`Q\ge 1-1/c`$ by comparison with independent colours. Also $`P\le g^2`$.

* If $`r\ge1/2`$, then $`P\le1/4`$ and $`Q\ge1/2`$.
* Let $`r\lt1/2`$ and $`c\ge u/2`$. The balanced partition has $u-c$ missing edges since its classes have size at most two. Thus $`1-Q\le 1/(u-1)\le 5r/4`$ using $`r\ge1/u`$.
* Let $`r\lt1/2`$ and $`c\lt u/2`$. In fact $`cr\ge2`$. When $`r\ge1/4`$, (8) gives $`24\le4j\sqrt r\le6c\sqrt r\le12cr`$. When $`r\lt1/4`$, all denominators $p-i$ in the first $j$ terms exceed $u/4$, so each logarithm is at most $4r$. Thus $`24\le4jr\le6cr`$. In either case $`1-Q\le1/c\le r/2`$.

In the last two cases $`1-P\ge 2r-r^2\ge 3r/2`$, proving the claim. Combining (7) and (8) gives

```math
Z-Y\ge (Q-P)m\ge\frac{rm}4\ge\frac{rj^2}{16g^2}\ge\frac{z^2}{64}.
```

## Limits and replay

The estimate applies in particular to a complete balanced $`(p-1)`$-partite orbit against the planted $p$-orbit. For $`c\lt p-1`$ it uses all colourings in the projection, including unbalanced ones, even if all their images are enlarged to one balanced orbit. If a method controls only specially selected inputs, or computes the target edges by nontrivial positive gates, (7) needs another proof. The sparse flag projection in the [single-weight product](https://github.com/amcnamara/research-complexity/blob/36f5ffd3a76b86cfd4e835fcd37b5fffc4ae21c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/native.md#packing-and-the-first-list) has neither this source nor the all-plant guarantee. There is no lower bound here on the edge gain of a general weak pair.

[Growth.lean](Growth.lean) proves the finite averaging in (7) from the incidence premises, the density arithmetic from the three cases and the final growth inequality. The colouring, logarithms, circuit tests and asymptotic deductions are hand arguments. All three declarations passed at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [growth.py](growth.py) checks 6,144 combinations of parameters and read sets on five vertices, including 3,072 balanced-promise tests. Among 140,121 parameter triples it checks 39,930 with log ratio at least 24, of which 25,394 have more than half the vertices planted. The density inequalities use integer products. The logarithm tests use floating point. Run from here in [the same pinned setup](cover.md#checks).

```sh
python3 -B growth.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Growth.lean")
```
