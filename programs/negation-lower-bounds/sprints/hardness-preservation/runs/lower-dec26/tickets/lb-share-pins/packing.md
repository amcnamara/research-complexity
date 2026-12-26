# What a clique versus coloring section costs

**Result.** Let $w$ be the number of vertices and $t$ an integer such that $`\min(t,w-t)\ge\gamma w`$ for fixed $`\gamma\gt0`$. Suppose a section of a Boolean output accepts every graph containing a $t$-clique and rejects every $`(t-1)`$-colorable graph. Its values elsewhere are arbitrary. For any exact circuit for this output of size $s$ with at most $q$ negations,
```math
\log_2(s+2)=\Omega_\gamma\!\left(\max\{\log w,\ (w/2^q)^{1/4}\}\right). \qquad (5)
```
With the **additional sparse matching hardness premise** specified below the stronger conclusion is
```math
\log_2(s+2)=\Omega_\gamma\!\left(\max\{\log w,\ w/2^q\}\right). \qquad (6)
```
Both proofs substitute just constants or positive input wires into one circuit of arbitrary depth, paying once for each binary AND, binary OR and unary NOT including those on inputs. Constants, wires and fan-out are free. A section fixes outside inputs to constants. There is no requirement on where it is computed in the DAG. For either bound the logarithmic term follows because every edge is essential. A clique on exactly $t$ vertices with all else isolated is accepted. Deleting one prescribed edge makes it $`(t-1)`$-colorable. A connected output cone on $`\binom{w}{2}`$ input nodes needs at least $`\binom{w}{2}-1`$ binary gates.

## A promise version of deleting negations

Let a block test $f$ be prescribed only on a domain containing the all-zero word as a negative instance. Suppose a circuit must agree with the OR of $`2^q`$ independent copies on the product of these domains. A monotone circuit of at most the same total size suffices on the domain of one block.

Use the split credited to Cruz by [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). If there are no negations, set all but one block to zero. Otherwise split evenly into halves $`x,y`$ whose respective tests are $`f_*(x),f_*(y)`$. The first NOT reads an increasing signal $`g(x,y)`$. Replace its output by an input $z$, leaving $`W(x,y,z)`$.

* If a **valid losing** $x$ has $`g(x,0)=1`$, use that fixed $x$. Then $`W(x,y,0)=f_*(y)`$ for every valid $y$ since $g$ stays one.
* Otherwise $`g(x,0)\le f_*(x)`$ for every valid $x$. Use $`g(x,0)\lor W(x,0,1)`$. When the first disjunct is zero the substitution is correct. When it is one the required value is one.

At most one OR replaces the removed NOT. All uses of the signal share its original gates, and later negations may depend on the modified computation. Only promised inputs were needed for the surviving half. Iterate. [Sections.lean](Sections.lean) proves `split_or` with this domain distinction.

## A direct separator restriction

Set $`B=2^q`$ and $`v=\lfloor\gamma w/B\rfloor`$. For $v$ sufficiently large set $`l=\lfloor\sqrt v\rfloor+1`$. Form the disjoint union of $B$ graphs on $v$ vertices. Add a clique of $`t-l`$ new vertices and connect it completely to the union. Fill unused places with isolates. There is space since $`Bv\le w-t`$ and $`l\le t`$. An $l$-clique in any block forces acceptance. If every block has an $`(l-1)`$-coloring, reuse its palette across all blocks and add a fresh color per new clique vertex. The whole graph must be rejected. This is exactly the promised OR needed above.

The resulting zero-NOT circuit on one block separates $l$-cliques from $`(l-1)`$-colorability. The [Alon–Boppana argument, Lemma 3.10 and Theorem 3.11](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=12) uses the corresponding positive and negative graph families. For the exact parameters use [Schlesinger's `two_pow_lt_size_of_separates_sqrt`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/Clique/Closure/Asymptotic.lean#L183-L195) with [the separator definition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Clique.lean#L189-L192). For $`v\ge2^{40}`$ and $`\lfloor\sqrt v\rfloor\lt l\le\lfloor\sqrt v\rfloor+2`$ this gives
```math
s+2\gt 2^{\lfloor \lfloor\sqrt{\lfloor\sqrt v\rfloor}\rfloor/2\rfloor}.
```
Two shared constant gates cover the convention change. This proves (5), using the input count if $v$ is bounded.

## A literal projection with two vertices per flag

For (6) assume a sequence of bipartite hosts on $h$ vertices per shore with maximum degree three whose perfect matching test on the present-edge bits requires $`2^{\Omega(h)}`$ monotone gates for all large $h$. This is precisely [the scoped sparse seed, equation (3)](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise) at bit length $`3h`$. See [Artsemyeu's formal matching seed](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L106-L149). A circuit on actual edges is also one on the three slots per row, simply ignoring empty slots. Only this external premise is added. No uniform choice of the host is needed.

Fix $`B=2^q`$, $`h=\lfloor\gamma w/(6B)\rfloor`$ and consider $h$ sufficiently large. In each of $B$ disjoint copies take **two vertices for each possible host edge** $e$. Assign the unordered pair between them the single flag $`x_e`$. Between vertices belonging to distinct host edges set all four cross pairs to one exactly when the host edges have different rows and different columns. Set all pairs between copies to zero. There are at most $`6Bh`$ vertices so far. Join the union to a clique on $`t-2h`$ new vertices as above. Both $`6Bh\le w-t`$ and $`2h\le t`$ hold. All remaining vertices are isolated.

**Positive case.** A present perfect matching gives $`2h`$ mutually adjacent vertices by taking both vertices for every matched edge.

**Negative case.** If there is no present perfect matching, Hall's theorem gives rows $S$ with $`|N(S)|\lt|S|`$ in the present graph. Rows outside $S$ and columns in $`N(S)`$ cover all present edges using at most $`h-1`$ endpoints. Give the first vertex of every pair its row color among $h$ colors. For an absent edge use that same row color on the second vertex. For a present edge use one of the $`h-1`$ new endpoint colors on the second vertex, choosing a covering endpoint. Vertices with the same color cannot be adjacent. This proves $`(2h-1)`$-colorability. In particular the internal edge is the only variable read per flag, on a fixed vertex set independent of the input.

Thus the disjoint union and common clique realize an **exact** OR of matching decisions even for a circuit constrained only by the separation promise. Apply the split and the matching premise to obtain (6). The input-count bound covers $h$ below threshold. In particular (6) rules out every fixed polynomial in $`n=\Theta(w^2)`$ when $`w/2^q=\omega(\log w)`$.

The graph construction is related to replication in perfect graphs, see [Trotignon, Lemma 2.2](https://arxiv.org/pdf/1301.5149#page=6). The explicit coloring proves what is needed here for both settings of the flag.

## Why a dense selector construction can fail

The [shared selector construction for exact HC](https://github.com/amcnamara/research-complexity/blob/2251b98bb50a2eb70d262348349cac5e027b364d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#one-finite-restriction) uses one leaf per host edge, compatibility between leaves, and independent selectors testing flags. Its clique equivalence remains valid. The new requirement is that when every block loses, the graph be colorable below the clique threshold.

Take two selectors in one panel whose host has a perfect matching and at least one extra edge. Relabel to make the matching diagonal and the extra edge $`(1,2)`$. Write $`U=(1,1),V=(2,2),W=(1,2)`$ for leaves. Connect selector $A$ just to $`V,W`$ and all remaining diagonal leaves from row three onward. Connect $B$ just to $`U,W`$ and the same remaining leaves. Turn off all other flags. Both blocks lose, one repeating a column and the other a row. Yet
```math
U,\ V,\ A,\ W,\ B,\ U
```
is a five-cycle. The other $`h-2`$ diagonal leaves form a clique joined completely to it. The graph needs at least $`3+h-2=h+1`$ colors even before common fillers. This is the clique threshold of the unfilled construction. The gap persists with any fillers. The test applies even when all host edges occur in some perfect matching.

## A general certificate ceiling for the coloring requirement

Suppose a graph on $w$ vertices has its edge indicators given by constants or literals of the inputs of $B$ independent copies of a nonconstant increasing Boolean seed. Require a $t$-clique whenever some copy wins, and a $`(t-1)`$-coloring whenever all lose. Allow arbitrary repetitions and either polarity. Write $R$ for the number of coordinatewise maximal losing words of one seed. Then
```math
R^B\le (t-1)^w\,2^p. \qquad (7)
```
Here $`p=0`$ for literals. More generally, for each coloring its monochromatic edge tests may use wires computed by a union of at most $p$ distinct binary gates including ancestors, with any number of unary NOTs. The bound concerns these auxiliary tests. Actual projection circuits would pay for **all** physical gates, including NOTs.

For each coloring require every monochromatic pair to be absent. This conjunction is a sound negative certificate. The [reverse gate expansion](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/barrier.md#how-much-can-one-term-save) makes it a union of at most $`2^p`$ cubes. Process gates in reverse order, merging requests, flipping NOTs and splitting at most twice per distinct AND or OR. One such cube contains at most one product of maximal losers. Otherwise it contains their bitwise union, which wins in a differing block. All $`R^B`$ products must be covered, proving (7). This is a cover argument. Colorings may overlap, so one cannot sum their indicators as an exact signed representation without further work.

If the seed has at most polynomially many bits in $w$ and superpolynomial monotone size, then $`\log_2 R=\omega(\log w)`$. Indeed, one positive clause per maximal loser, ORing the bits it lacks, gives a positive CNF with size at most the number of bits times $R$. Consequently $`B=o(w)`$ for $`p=O(w\log w)`$. In particular a literal projection that needs $`2^q`$ individually hard copies in this promise cannot reach $`q\ge\log_2 w-O(1)`$. The ceiling makes no assertion about general clique-only projections or arbitrary circuit lower bounds.
