# Almost a full data word of phase information

**WIDTH · sharing · candidate.** On alternating two-edge prints the switch bound can use $`n-O(\log n)`$ bits in place of $`n/8`$, while forcing linear probes in the full print length on the same input. It counts the physical switch vertices with their order. There is a matching construction on the subfamily with occupancy at least $`n/2-d`$ for each fixed $`d\ge0`$. Both orders may vary arbitrarily there.

## Inputs and cost

Use the [two-edge calculation](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/face.md#complete-graph) and the [varying-order convention](https://github.com/amcnamara/research-complexity/blob/b842ebdff2423e9b1520be9531a0881a80110aa2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-simulation/redesign.md#the-fully-printed-family). Let $`n=2m`$ be a sufficiently large multiple of 24. Here $m$ counts sites of one parity. The vertex length is $`5n-1`$, the name width is $`w=\lceil\log_2(5n-1)\rceil`$, and the full print has $`N=2(5n-1)(2w+4)`$ bits. Each of two Hamiltonian orders alternates site parity. The list of consecutive pairs in order is printed as predecessor records, each with its two binary names sorted, site $i$ named by $`i+2`$ for $`1\le i\le n`$. Repetitions between paths are allowed. There are distinct table positions for $`x_1,\ldots,x_n`$ and the three colour bits $`a,b,c`$. Other fields are fixed.

Let $I$ assert that the sites with $`x_i=1`$ form an independent set of the two paths together. There is a source edge ending at colour $a$. Exactly if $I$ holds there is another edge from colour $c$ to colour $b$, attached to the first precisely for $`a=c`$. Thus for $`\neg I`$ the answer must be $a$, for $I$ and $`a=c`$ it must be $b$, and for $I$ and $`a\ne c`$ the answer is free separately on each print.

Use an acyclic nondeterministic branching program with a start and one accepting sink. Each arc tests a literal or a constant. An input is accepted exactly when some path passes. All bits are immediately available, arbitrary rereads are allowed and there are no random coins. Let $`S\ge2`$ be vertices, charge both vertices and arcs for total size, and count all traversed arcs in path length. A phase is a run testing only data or only wiring. Ignore fixed tests. The three colour sites may count as data throughout. If using a final complement by length, choose the pins below to make the raw positive inputs the same. All lower bounds allow arbitrary choices of accepting paths and arbitrary redesign.

## The shape at high occupancy

Pair consecutive slots numbered $`1,2`$ then $`3,4`$ and so on. On a single independent word each pair is $`10`$, $`01`$ or $`00`$. If the word has $`m-e`$ ones there are exactly $e$ empty pairs. In each stretch of consecutive nonempty pairs, all $`10`$ pairs precede all $`01`$ pairs. Otherwise an adjacent $`01,10`$ transition gives a conflict. Conversely any word of this form is independent. In particular at $`e=0`$ there is just one threshold. [Blocks.lean](Blocks.lean) checks the deficit identity and the shape in both directions for a stretch with no empty pair.

## Simultaneous lower bounds

Pin $`(a,b,c)=(0,1,0)`$, or $`(1,0,1)`$ if the program's final polarity is complemented. Every example below is promised. Raw acceptance must equal $I$. Set $`t=m/2`$. Consider words with exactly $t$ ones among the odd sites and $t$ among the even. For each such word choose a path starting at an odd site, putting selected odd sites and unselected even sites in the first $t$ pairs, and the other sites in the last $t$ pairs. Conditional on this order **only this word** among the chosen weight class is independent. Indeed the threshold has to be $t$ because it equals the number of selected odd sites. The second order can repeat this one. Consequently mixing the word of one example with the wiring of another forces rejection.

We can also insist on many sensitive blocks of actual name bits in these same examples. Take the largest power of two $`L=2^r\le n/64`$. Put

```math
 A=2L\left(\left\lfloor\frac{n+2}{2L}\right\rfloor-1\right),
 \qquad v_j=A+2j-2,\qquad 0\le j\lt L .
```

These even sites are above $`n-4L`$ and at most $n$. Their names have a common high part followed by the $r$ bits of $j$ and a low zero. Among the $`rL/2`$ edges of the binary cube on the indices, call an edge cut if its two sites have different occupancy. For uniform data from the weight class the cut probability for each edge is $`m/(2(m-1))`$. Hence at least one third of the words cut at least one fourth of the edges, by the mean and the maximum. Keep these words. Their number $M$ satisfies

```math
 M\ge \tfrac13\binom{m}{t}^2\ge \frac{2^n}{3(m+1)^2}.
 \qquad (1)
```

Within each half of the path put each bank site in an even slot with both adjacent odd sites smaller than every bank site. To do so allocate two consecutive pairs per bank site, using the first of their even slots. In each half we need at most $`2L`$ pairs and at most $`2L`$ low odd sites of the required type. Each type has $t$ odd sites, at most $`2L`$ in the top $`4L`$ positions by site number. Thus the placements fit. Fill the remaining slots arbitrarily respecting type. Use this order twice.

Exchange the locations of a cut edge's two bank sites on one path only. Both orders remain alternating permutations. A newly occupied even slot in the first half touches a selected odd site. Both bank locations have two smaller neighbours, so each exchange changes just one bit in each of four second names. For an edge in dimension $i$, numbering from zero, that bit is $`i+1`$ from the low end with least significant bit zero. These four-position blocks are pairwise disjoint over cube edges, because the position determines one location and dimension. Blocks on different paths are disjoint too. A passing path must test some bit of each block or it would still pass after the exchange. This gives $`\Omega(n\log n)=\Omega(N)`$ different wiring bits even counting each order separately. Changing any single unselected data site to one also forces rejection by the perfect matching on consecutive slots. Thus every passing path on every retained word reads at least $m$ distinct data sites as well.

Take $p$ to be the largest over these $M$ diagonal examples of the least phase count of an accepting path. In a fixed topological numbering choose one vertex between consecutive runs of each selected path, placing fixed arcs consistently to either side. These $j$ interior vertices are strictly increasing. The first side and the **set** of switches specify a rectangle. At each segment require a passing path between its named boundaries using only that side and constants. All these independent conditions can be concatenated. A rectangle cannot cover two diagonals since it would also cover their rejected cross. Therefore

```math
 M\le 2\sum_{j=0}^{p-1}\binom{S-2}{j}.
 \qquad (2)
```

This refines the [earlier estimate](https://github.com/amcnamara/research-complexity/blob/b842ebdff2423e9b1520be9531a0881a80110aa2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-simulation/redesign.md#a-necessary-alternation-bound). No layer assignment or length limit is used. At a diagonal attaining $p$ every accepting path simultaneously incurs the name, data and phase costs.

For $`u=p-1\ge1`$ one has $`u\le S-2`$. Bounding the sum by $`(e(S-2)/u)^u`$ by the binomial theorem gives

```math
 u\log_2(e(S-2)/u)\ge n-O(\log n).
 \qquad (3)
```

In particular $`S\ge n-O(\log n)`$ already by (2). For $`u=o(n)`$ the term $`u\log_2(en/u)`$ is $`o(n)`$. Splitting the logarithm in (3) then gives $`u\log_2(S/n)\ge (1-o(1))n`$. More generally $`p=\Omega(n/\log_2(1+S/n))`$, since for $u$ at least a small constant times $n$ the latter holds directly, and below that constant the split term is at most $`n/2`$. At $`S=O(N)`$ this gives $`\Omega(n/\log\log n)`$ phases. At $`S\le n^{c+o(1)}`$ for fixed $`c\gt1`$, it gives at least $`(1-o(1))n/((c-1)\log_2 n)`$ phases. Polynomial size with arbitrary exponent still permits the proposed phase order.

## A packet construction at bounded deficit

For any fixed $d$, use a branch that guesses up to $d$ empty pairs and one threshold per remaining stretch for each path. These data determine the predicted occupancy at **every slot**. They use $`O((d+1)\log n)`$ bits and polynomially many choices. Test the predicted words against the actual data a packet at a time. Choose a packet size $`1\le q\le n`$ and split the sites in natural numerical order into groups of at most $q$ sites.

1. Read all occupancy bits of a group and remember them.
2. For each of the two paths and each remembered site, guess its slot and verify that location using only wiring. For an interior slot, the site has to occur in both incident pair records, whose unique common site is the one in that slot. For an end slot the site has to occur in the end record and be absent from its neighbouring record. Two distinct Hamiltonian orders can be checked independently. Compare the predicted bit to the remembered value. Reject this branch on any failure.
3. Continue to the next group, keeping the guessed patterns unchanged.

On legal prints a verified slot is forced, even though the guesses need no stored permutation. Each slot verification costs $`O(w)`$ literal or choice arcs. Slot comparisons use the guessed pattern and the loop indices, which are encoded in the vertex. There are $`O(\lceil n/q\rceil)`$ phases and $`O(N)`$ arcs on a path. All states and arcs together cost at most $`2^q n^{O(d+1)}`$. Indeed there are polynomially many loop indices, guessed slots, and positions within a constant number of names, $`n^{O(d+1)}`$ patterns, and at most $`2^{q+1}`$ possible stored strings including partial ones. Branches for guesses may use binary trees and the corresponding choice bits. Stage and index order give an acyclic implementation. In particular $`q=\lfloor\log_2 n\rfloor`$ works in polynomial size.

Use this branch to accept when $`b=1`$ and the independence test succeeds. Separately, when $`a=1`$, accept upon guessing a pair with two occupied endpoints, decoding its two actual names and testing those two sites. This costs a constant number of phases and $`O(w)`$ length. With occupancy at least $`m-d`$ these branches compute the required answer, choosing the second colour on mixed inputs. They never accept incorrectly for that completion on any of the varying orders. For a single program correct also at smaller occupancies, include the [ordinary record scan](https://github.com/amcnamara/research-complexity/blob/b842ebdff2423e9b1520be9531a0881a80110aa2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-simulation/redesign.md#the-fully-printed-family) as a further alternative with the same chosen completion. This costs $`O(N)`$ path length and can require $`O(n)`$ phases. Only on the stated high-occupancy portion do the shorter witnesses above follow automatically. The gap on arbitrary independent words remains.

## Checks

Run [saturation.py](saturation.py) with Python 3 from this directory. The six-site exhaustive check includes 5,184 ordered path pairs with both starting parities. It compares independence and the threshold test on every word and deficit limit. These are small path tests, preceding padding to the printed lengths. The larger samples check sorted name changes and rejection after each exchange at $`n=264,528,1032,2064`$ and the exact balanced mean for banks of up to 16 sites. [Blocks.lean](Blocks.lean) passed with the pinned Lean 4.19.0 toolchain using `--trust=0 -j2 -DwarningAsError=true`. The five axiom reports use `propext` and optionally `Quot.sound`. The graph construction, rectangle count, placement argument, program costs and asymptotic bounds remain hand proofs.
