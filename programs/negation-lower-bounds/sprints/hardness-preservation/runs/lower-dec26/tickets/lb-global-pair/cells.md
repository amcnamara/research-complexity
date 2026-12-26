# Separate irregular orbits using degree information and a marked clique

**GLOBAL · candidate.** Suppose either one of the two native graphs has at most $a$ vertices of any given degree. At $`0\le d=Z-Y\le C\log_2 N`$, one polynomial bound suffices for all such pairs at fixed $a,C$. This holds whichever graph has the multiplicity bound. The more general test below uses common vertex colours and only has to mark the endpoints of certain edges of one clique. It also isolates a case that reduces to ordinary separation at equal counts even with large colour classes.

## Exact information in a positive circuit

Write $A$ for the native yes graph with $Y$ edges and $B$ for the native no graph with $Z$ edges. They have $v$ vertices, $`N=\binom v2`$, $`k=\lceil v/2\rceil`$. A test receives an arbitrary labelling of one of these graphs. We may use arbitrary depth and sharing in binary AND and OR gates. We say a bit is available in both signs when two positive wires carry its value and its complement on the two promises. Ordinary computations on such bits cost at most twice their binary size by propagating both signs. No accuracy off the orbits is used.

Consider a list of positive wires, equivariant under the vertex permutations in question, whose sum takes fixed values on the two promises. If the first value is larger, threshold it to separate. If both values equal $c$, each wire becomes available in both signs by testing whether the **other** wires have sum at least $c$. This includes $`c=0`$. We use this [fixed-count observation](flag.md#equal-weights) on many different lists. Compare [the earlier positive labels](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/labels.md) and [the use of matching block counts](https://github.com/amcnamara/research-complexity/blob/33c4c7a58ada7b8c78f9846fb5d3a37fa62c77dd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md). Here the identical counts come from the pair itself.

Start with all vertices of one colour. Given colours of equal multiplicities on $A,B$, available in both signs, use all lists indexed by colours $i,j$ and thresholds $`1\le q\lt v`$. The list has one entry for each vertex $x$,

```math
[x\text{ has colour }i]\ \land\space
[\#\{y:\ xy\text{ present and }y\text{ has colour }j\}\ge q].
\qquad (8)
```

Take every ordered colour pair, including equal colours. If no list separates immediately, its second count minus its first is nonnegative. These differences sum to $2d$ over **all** the lists in the round, by counting both ends of every edge. Thus at most $2d$ lists have unequal counts. Refine the colours by all bits of (8) with equal counts. The new profiles are available in both signs. Only the at most $2v$ profiles actually occurring on the two templates need be tested for equality with a vertex's profile. If the profile multiplicities differ, some profile is more frequent on $A$ and separates. Otherwise the resulting colour names are common and their multiplicities agree.

One round suffices for the degree claim. More rounds up to stabilization are allowed. Each strict refinement increases the number of nonempty classes. There are at most $v$ rounds including a final stationary round. Unary prefix thresholds, omission tests and profile comparisons cost only a fixed polynomial. For example, the $`O(v^3)`$ lists per round each use $v$ entries at $`O(v^2)`$ gates per entry, including the separate omission thresholds, and comparing all realized profiles takes $`O(v^5)`$ additional gates per round. An $`O(v^8)`$ allowance suffices throughout the preparation including the edge tests below.

## Mask only cells where more edges occur

Fix any of the obtained common colourings. A cell is all unordered vertex pairs of a specified unordered colour pair, allowing equal colours. Sum the indicators of present edges in each cell. There is an immediate separator if any total decreases. If all differences are nonnegative their sum is $d$, so at most $d$ cells have positive difference. Mask these entire cells by replacing their edges by zero. In every other cell, apply the fixed-count observation to the bits for edge presence **and** membership in that cell. Hence the masked graph, retaining vertex colours, is available in both signs on both promises. Both masked graphs have the same edge count. All masks depend just on the common colour names.

Fix one $k$-clique $K$ in $A$. Mark in it all endpoints of pairs inside $K$ that lie in masked cells. Let $P$ denote that marked set. Write $`m_i`$ for each colour multiplicity and $`p_i`$ for the number marked in it. Use

```math
L=\prod_i\binom{m_i}{p_i},\qquad h=\max_i m_i .
\qquad (9)
```

On the actual input enumerate these $L$ choices of a candidate $T$ by **ranks within colours** in the given vertex order. Ranks and the membership bits of each choice are computed on the colour wires in both signs. For each choice require two tests.

1. In the original input every pair in $T$ must be an edge. Use one OR of the edge and the two endpoint nonmembership wires per pair, then AND.
2. In the masked graph, add membership in $T$ to the vertex colours. Test ordinary colour-preserving isomorphism to the masked template $A$ marked by $P$.

Take the OR over choices. Every relabelling of $A$ passes using the transported marks. A passing choice on $B$ would give a permutation from the masked $A$ carrying $P$ to $T$. Every pair of $K$ outside the mask is then present. Every masked pair needed in $K$ has both endpoints in $P$, so the first test supplies the missing edges. This yields a $k$-clique in $B$, a contradiction. The argument uses one witness from the known template. It requires no computation of that witness on an arbitrary input.

By [Babai, Corollary 1.1.4, p. 5](https://arxiv.org/pdf/1512.03547#page=5), vertex-coloured graph isomorphism has time polynomial in the order and quasipolynomial in the largest colour multiplicity. Only graphs of multiplicity at most $h$ reach the test on the promises. Ordinary circuit simulation for this time bound and the two signs of every supplied input therefore give total positive size

```math
L\,v^{O(1)}\exp\!\left((\log(2+h))^{O(1)}\right).
\qquad (10)
```

In particular polynomial $L$ and polylogarithmic $h$ suffice. For bounded multiplicities alone one may also use the classical bounded-colour result [covered by Luks, PDF p. 21, item (i)](https://ix.cs.uoregon.edu/~luks/iso.pdf#page=21). The isomorphism input is an ordinary decision bound. The circuit has no prescribed symmetry on gates.

One may individualize a fixed number of vertices at the start. For a prescribed tuple of distinct input labels and each ordered pair of possible template preimages give those vertices corresponding singleton colours, restricting the two promises to those preimages. If the method works for all such pairs, AND over negative preimages at each positive preimage and OR over positive preimages. Each positive labelling has its own passing row, and each negative labelling has a failing column throughout. This costs a polynomial at every fixed tuple length, with no recognition gate for a preimage.

## The degree bound

With one initial colour, let $D$ be the set of thresholds in (8) having unequal counts. Define

```math
I=\bigcup_{q\in D}\{q-1,q\},\qquad |I|\le 4d .
\qquad (11)
```

Every degree outside $I$ is fixed exactly by the retained bits. Indeed its neighbouring thresholds, when in range, have equal counts and determine it. If two different degrees agree in all retained bits then every threshold between them is in $D$, and both degrees lie in $I$. Thus membership in $I$ is a union of common colour classes. If either graph has multiplicity at most $a$ per degree, the total number of vertices in that union is at most $4ad$ on **both** graphs. Every other class has size at most $a$.

No masked cell can touch an exact-degree class. The degree sum on the class agrees. It counts the internal edge total twice and the other incident cell totals once, all differences nonnegative. This remains true on refinement since exact degrees remain exact. Thus $`L\le2^{4ad}`$ and $`h\le\max(a,4ad)`$. Equation (10) proves the claim for fixed $a,C$. Alternatively compare just the induced graphs outside $I$ with vertex colours augmented by adjacency to every marked vertex as a set, meaning one bit for adjacency to all of them. To use this last variant, mark **all** members of $K$ in the classes in $I$. The exterior clique vertices all have this bit, and a matching exterior graph plus a clique on the marks gives the required clique. This variant needs only bounded colour multiplicity in the exterior test.

## Removing the colour multiplicity condition at a stated price

Let $s$ bound ordinary circuit size for every **fixed pair** of nonisomorphic graphs at orders up to $`O(v^2)`$ as in [the equal-count question](flag.md#equal-weights). For polynomial $L$ one may replace (10) by $`L^2 v^{O(1)}(1+s)`$, irrespective of $h$.

For the second test one must accept one marked template. Among all $L$ potential markings of template $B$, only choices forming a clique need be rejected. Each corresponding marked masked graph is nonisomorphic to the first by the transfer argument. Encode colours into ordinary graphs by attaching private leaves as specified below. AND the ordinary pair tests for the resulting list, with the empty list accepted. Apply this circuit to each input choice on signed wires. The input ordering by ranks need not be equivariant because the enumeration includes all choices.

Use $`v+i`$ private leaves per vertex of colour $i$, numbering the colours from one. Original vertices have degree at least $v+1$, leaves degree one, and the number of neighbouring leaves recovers each original colour. The number of used colours is at most $2v$, with multiplicities common after marking. Thus the encoding has common order $`O(v^2)`$ and preserves and reflects coloured isomorphism. Its adjacency bits are computable on the signed colour and masked graph inputs at polynomial cost by assigning consecutive leaf ranges in vertex order. This is only an implication from a pair-specific ordinary bound. It does not assume a uniform isomorphism algorithm.

## Checks

[Cells.lean](Cells.lean) verifies the omission identity, the bound on the number of unequal thresholds and clique transport from a masked injection with the stipulated marks. Run from this directory using the [same mathlib command](flag.md#prior-and-checks) with `Cells.lean` and run `python3 -B cells.py`. All three declarations passed at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [The finite checks](cells.py) cover 2,555 ordered graph pairs through four vertices in nondecreasing edge order. They test the two incidence counts, profile comparisons, masks and endpoint bound. Another 124,468 checks transport marked endpoints under all permutations for all masks through five vertices. Neither the external isomorphism theorem nor the full circuits and asymptotics were formalized.
