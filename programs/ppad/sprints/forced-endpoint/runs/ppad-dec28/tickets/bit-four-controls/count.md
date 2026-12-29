# A lower bound allowing arbitrary nonlinear reuse after the masks

Consider any implementation of the [signed targets and products](controls.md) on this fixed ordered print. Also allow the common-colour or unique domain in full. Suppose it uses the following structure.

* Each data digit enters first through one dedicated binary gate with a control-only second operand. The gate is of AND type up to signs. Write its output, with signs absorbed in the wires, as $`w_i=a_i(c)\land z_i`$, where $c$ is the control word and $z_i$ is either orientation of the raw digit. The enabling functions can be arbitrary and different for every digit.
* Some $s$ bits $`Y(w)`$ suffice for the answer together with $c$. The circuit computing these bits from $w$ has arbitrary binary truth tables, signs, sharing, fan-out, depth, placement and connections across fields and maps. Its only inputs are $w$ and constants. The decoder sees the actual control word and these bits. We require no recovery in this decoder.

Count each physical gate once. For all large widths the total cost obeys

```math
G\ \ge\ 3M+\frac{M-135s}{330}-2s . \qquad (1)
```

In particular $`s=o(M)`$ gives $`(3+1/330-o(1))N`$. This excludes complete redesign **within this class** at leading coefficient three. The calculation ignores any additional cost of computing the $`a_i`$ or decoding. In the other direction a circuit of this form with $`G\le3M+o(M)`$ needs $`s\ge M/795-o(M)`$. We can even count a direct bypass of the mask as an enabled input with a free wire, subtracting one in (1) per such bypass. No shared gate must be charged for several uses.

## What one control word can force

Take up to four inputs. Set all the other $z$ bits to zero, so their masks give zero regardless of the control. On a singleton-target test of all the chosen inputs, **every one of their masks must be enabled**, since changing any target digit alone changes the answer. This holds for each of the different target words. It follows that $Y$ is injective on this particular subcube. If two masked inputs on it collide, take the target selecting the first, in the original digit orientations. The same control word requires different answers for the pair while giving the same readout. In particular, any cut separating the chosen inputs from the readout in the fixed mixing circuit has at least as many vertices as chosen inputs.

This deduction does not ask an arbitrary separator to produce sixteen different output values under one control. It uses exactly the fact that on this subcube the same $Y$ applies to every target. No corresponding injectivity has been assumed on larger sets.

## Count departures before assigning any functions to them

Retain the ancestors of the $s$ readout bits. Suppress unary gates and constants and add a terminal port for each remaining output, retaining distinct ports even for repeated outputs. Write $`s'\le s`$ for their number. Every masked input has a path to a terminal. Write $g$ for the retained mixing gate count and $e$ for the sum of outdegree minus one over nonterminals. Count wires with multiplicity. Counting at their two ends gives

```math
M+g+e=2g+s',\qquad g=M+e-s'.
```

Call a vertex with at least two outgoing wires a split. From each input follow its unique path until a split or a terminal, allowing the input itself to be the split. The stops are distinct by the two-input cut condition. Let $A$ be the first splits, each with its own input as owner. Put

```math
a=|A|\ge M-s',\qquad p=e-a\ge0.
```

Let $H$ consist of all other splits and the terminal ports, so $`h=|H|\le p+s'`$. A member of $A$ with at least three wires uses at least one unit of $p$. Together these members and the splits in $H$ have at most $`3p`$ outgoing wires. Indeed $`d\le3(d-2)`$ at the former and $`d\le2(d-1)`$ at the latter for outdegree $d$. Follow each outgoing wire of any split to the next split or terminal.

**At most $h$ two-wire members of $A$ have fewer than two distinct next stops in $H$.** They cannot have zero such stops. Otherwise choose the owner and the owners of its at most two next stops in $A$. The latter stops cut the paths of all chosen inputs, contradicting the cut condition for at most three. When two such members have the same single stop in $H$, take both owners and the owners of their next stops in $A$ outside the two. There are at most four chosen inputs, since each of the two has at most one outgoing wire left for a stop in $A$. The outside stops and that one stop in $H$ cut every path. A path through the two members eventually leaves them by acyclicity. This again loses a bit. The count adapts the [earlier enlargement of a cut by its owners](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/cut.md#counting-a-set-and-the-owners-of-its-exits-together) to sets of size only four.

There are at most $`h+3p`$ wires from splits whose next stop belongs to $A$. Discard from consideration as data edges the first splits receiving any such arrival, the at most $h$ exceptional two-wire members above and the at most $p$ higher-degree members of $A$. At most $`4p+2h`$ first splits have been discarded. Call the others retained inputs. Each is just its own input up to a wire sign. Indeed any additional input to its prefix would come from an earlier split or from another owner with the same first stop. Neither is possible.

Every retained input goes to two **distinct** destinations in $H$ with no split on either open path. There are at least

```math
M-s'-4p-2h\ \ge\ M-6p-3s
```

such inputs. The discarded inputs and gates remain present in the actual circuit. In particular they need not be set to zero in the product test.


## Reduce the remaining sharing to formulas with one external input

Expand each destination in $H$ backwards only to the preceding splits or raw inputs. This is a tree of gates, since any interior vertex with more than one consumer would already have been a split. At a terminal it can be just a wire. The leaves are the retained input occurrences and some external wires. The latter include every arriving wire from another split outside the retained inputs and any raw input whose first stop is a terminal. There are at most

```math
L=2(3p+2h)+3p+s'=9p+4h+s'
```

external leaves in total. Indeed at most $`3p+2h`$ discarded two-wire first splits supply two wires each. Higher-degree first splits and the other splits already have the $`3p`$ bound. External wires can depend on earlier destinations.

In each tree separate out every gate with external leaves in **both** child subtrees. There are at most as many such gates as external leaves, by the binary tree on those leaves after suppressing unary nodes. Treat the gate itself as a separate operation, its two incoming wires as results of lower formula pieces, and its outgoing wire as an external input to the piece above. This gives at most

```math
v\ \le\ h+2L\ \le\ 27p+11s
```

formula pieces, since each separation adds at most two. Each has at most one external input, called its seed. Otherwise two external inputs in the same piece would meet at one of the separated gates. The pieces and separate operations still evaluate in acyclic order. This is an analysis of existing wires, with no duplication cost.

Make the pieces vertices and each retained input an edge between its two occurrences. Ends are distinct because the original destinations differed. At most two edges can have the same pair of ends. Three such inputs would have a cut consisting just of the two piece outputs, impossible by injectivity. Keep one of each pair, then take a bipartite subgraph retaining at least half of the resulting edges, by averaging over two-colourings. Thus there is a simple bipartite graph with at least $`(M-6p-3s)/4`$ edges. Use these edges as variables. For the next test set all other masked inputs to zero. The seed of a piece remains an arbitrary incoming bit and may depend on earlier pieces.

## Blocking an occurrence and forcing affine dependence

Call an occurrence of an edge at a piece **blockable** if, with all other graph inputs there set to zero except possibly one other edge set to one, toggling this edge leaves the piece output unchanged for either value of the seed. The possible extra edge is its blocker. In particular a pure subtree, meaning one with no seed, that fails to transmit an isolated toggle makes that occurrence blockable without an extra edge.

At most $v$ edges have any blockable occurrence. To see this, charge each such edge to its opposite end. If two charges arrive at the same vertex, their two blockable ends are distinct and lie on the same side of the bipartition. Chosen blockers there are different from the charged edges and from one another. Set the blockers as prescribed and vary the two charged bits. The piece at each blocked end is insensitive to its direct toggle for any fixed seed, even when the seed can vary downstream of the common vertex. Therefore the common vertex output alone determines all effects on the readout. Formally, given two executions with the same common output, propagate equality in topological order. At blocked pieces equal incoming seeds suffice, at the common piece use the stipulated equality, and everywhere else all inputs agree. Among the four assignments some two give the same one-bit common output. This contradicts injectivity on the two charged edges and at most two blockers.

Remove the charged edges. In every piece, **any binary gate with remaining occurrences in both child subtrees is XOR up to signs**. One child subtree is pure, as there is at most one seed. A remaining occurrence in that child toggles its subtree output when varied alone, by absence of blocking. Hence both child output values are available there with at most one nonzero edge. If the gate were of AND type, setting that child to its forcing value would block a remaining occurrence in the opposite child for both seed values. The tree has no second occurrence of that same edge. This contradicts its retention. A degenerate gate ignoring an occupied child would also block a toggle.

Consequently, with the seed and all omitted leaves fixed **arbitrarily**, the piece output is affine over the binary field in its remaining occurrences. This follows up the tree. A gate with remaining occurrences in just one child acts as a unary function for fixed other inputs, and every gate combining two occupied children uses XOR up to signs. It is important that the zero settings used to find blockers are no longer required. This conclusion concerns the individual pieces with fixed seeds. The entire readout can still be nonlinear.

## A small set with too few pieces

The remaining graph has at most $`2v`$ edges. Otherwise delete vertices of degree at most two until a nonempty graph of minimum degree three remains. There are at most $M$ vertices in this graph by summing degrees, since it has at most $M$ edges. Grow a breadth-first tree from any root to distance $`q=\lceil\log_2(M+1)\rceil+1`$. There must be two distinct nontree edges in this ball. Indeed if there were at most one, level one would have at least three vertices and the sizes $`n_j`$ of later levels would satisfy

```math
n_{j+1}\ge 2n_j-t_j\quad(1\le j\lt q),\qquad \sum_j t_j\le2,
```

where $`t_j`$ counts nontree edge ends on level $j$. This would give $`n_q\ge 2^q\gt M`$. The tree paths to the four ends of two nontree edges, with the two edges added, give a connected set of at most $`4q+2\le D`$ edges with more edges than vertices. The last inequality holds for all sufficiently large widths.

Choose the printed product testing all fields containing these edges. This is at most $D$ fields. Start with **every raw digit one**. Each tested mask is enabled because the product depends on that digit. Fix every other digit, including omitted digits in those fields, at one. Evaluate each touched piece at its actual baseline seed and consider the linear part in just the chosen edge variables. There are fewer such one-bit rows than variables. A nonzero vector in their common kernel changes no piece output. Indeed evaluate again in topological order. All prior outputs and hence seeds agree, so the same local linear parts apply. Untouched pieces and the separate operations also keep their outputs. This induction handles arbitrary physical sharing and feedback into later pieces of the acyclic circuit.

Flip the raw digits of this vector. The masked values change by exactly that vector regardless of their individual orientations. The readout stays fixed but the product changes from one to zero, a contradiction. Merely finding a cycle would not give this dimension argument, since some coefficients could vanish.

## Total

At least $`(M-6p-3s)/4-v`$ edges survived, so

```math
M\le 6p+3s+12v\le330p+135s,\qquad
G\ge M+g\ge3M+p-2s.
```

These inequalities prove (1). The proof combines a cut on at most four inputs with a separate product test on a larger set. It never adds the costs of two circuits for different settings. The fixed dependence on the masked word is used at the small cut and blocker steps. An additional control signal flowing into the mixing gates can make their functions different between targets on the same four positions. The argument then gives no such injectivity without another premise.
