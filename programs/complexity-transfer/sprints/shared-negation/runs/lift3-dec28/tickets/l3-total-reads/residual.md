# Parity tests entirely inside the disagreement

Use the [ordered split experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. All labels, anchor conventions, split trees, sockets, request order and matching are fixed. The charge $c$ is one at the first core vertex and zero elsewhere. The host is connected, simple, four-regular and has fixed positive edge expansion. Its $v$ rows have sixteen ports apiece, $P=16v$. A port enables a binary tuple on the incident edges. Keep the full upward closure $U$ of coherent assignments and downward closure $V$ of common two-entry edge table columns with these demands.

Use the **actual** [reviewed pair](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#what-the-raw-ports-certify) with the [specified regional tests](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#two-outputs-for-the-whole-list). In every region $B$, the test $`f_B`$ requires a simultaneous choice from the affine hulls at its rows agreeing on internal edges, with boundary edges free. A unit test $`g_{B,a}`$ requires the hull at $a$ and the difference spaces at the other rows, agreeing on internal edges and zero on all boundary edges. In particular

```math
 F_+=\bigwedge_B f_B,\qquad F_-=\bigwedge_a\bigvee_{B\ni a}g_{B,a},\qquad
 Z=\{x:(F_-(x),F_+(x))=(0,1)\}.
```

The regions have at most $`H\log_2 P`$ ports each for a fixed $H$. The construction below makes **each individual regional output** constant, including those for regions that intersect only a small part of a test. It works for any such list covering all vertices. The two one-sided guarantees alone would not specify this residual.

## A common placement

Take any two central weights $`4v\le w\lt w+g\le12v`$. Set $`n=4\lfloor v^{1/4}/4\rfloor`$ and $`J=\lceil v^{1/8}\rceil`$. Choose $T$ perfect matchings on the same $n$ positions, with $`2\le T\le(\log_2 P)^{O(1)}`$. A repeated edge of two matchings has two separate occurrences. For each occurrence $e$ introduce one independent information bit $`x_e`$. There are $N=Tn/2$ such bits. In addition to the $n$ ordinary parity terminals use **one common parity terminal**. Their values are

```math
 u_i(x)=\bigoplus_{e\ni i}x_e,\qquad h(x)=\bigoplus_e x_e.
```

Each information bit therefore has three destinations, the two endpoints and the common terminal. These are constraints on test inputs to the unchanged host. No bit or operation is supplied free to a circuit.

Use the [earlier binary trees and long routes](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/placement.md#terminals-and-wires). Each information leaf feeds a trivalent equality tree to its three destinations. Each parity leaf, including the common one, sits at the output of a binary XOR tree whose inputs are the corresponding copies. At **every** leaf, including information leaves, add one private edge to a new degree-one vertex. The combined graph is simple, subcubic and has $O(Tn)$ vertices.

Route every edge by a host path with at least $J+1$ internal vertices, disjoint except at the specified endpoints. In [the no-deletion argument](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/placement.md#why-the-whole-graph-fits), the segment count is now $M=O(TnJ)$. The probability of any meeting of nonincident segments is at most $`O(M^2\log^2 v/v)=o(1)`$. The earlier avoidance estimate applies before trimming. Thus all routes fit on $o(v)$ rows even with the common tree and new edges. Fix this **one** routing before looking at proofs.

Enable the following tuples, keeping all unused coordinates zero on the routes.

* Equality vertices offer the two constant triples and XOR vertices the four even triples. Ordinary internal path vertices offer the two equal pairs.
* Each private path has every edge bit **forced to one** at both ends of every edge. Its internal vertices and far endpoint have a single tuple.
* A leaf has the incident private bit one and the other used bit given by the relevant information or parity value. In a mixed test it may instead have either singleton or both options. No empty leaf is needed.

Start exterior rows with their zero tuple and pad only there to weight $w$. The all-singleton leaf tests given by $x$ are in $U$. All internal values extend by evaluation of the indicated trees, with one along private paths and zero off the routing. We will use mixed tests with at most $g$ doubled leaves. Pad them further to $w+g$ by adding exterior ports only. This is possible since the initial unpadded price is $v+o(v)$ and the available maximum is $16v-o(v)$.

### What the regional tests see

Every observation of at most $J$ whole rows of any mixed test agrees with a positive of exactly the same weight. Choose one enabled value at each information leaf, compute the trees and choose one allowed value at each parity leaf. Where an output differs, change an unobserved internal relay on its last wire by replacing one tuple with the necessary transition. There are more than $J$ such relays per wire, with disjoint interiors. All repairs preserve row sizes, unused coordinates and private paths. This proves $`f_B=1`$ on every test, since a coherent assignment supplies the required internal choices.

For **each** unit test with anchor on a private path, including the leaf, take any incident private edge. Its bit in the anchor hull is one. A boundary edge would have to be zero. On an internal edge the other endpoint's difference space has only zero on that coordinate. Either case is impossible. Thus $`g_{B,a}=0`$ for all these anchors. At every other row the zero tuple is present and every difference space contains zero, so the zero assignment gives $`g_{B,a}=1`$. This fixes the entire regional answer vector and puts all tests in $Z$. In the repaired positives even if some relay loses its zero tuple the private edge still forces $`F_-=0`$, so these positives also lie in $Z$.

Without the private paths, the all-zero coherent test could give a unit everywhere. A local obstruction on such a positive would say nothing about a circuit required to decide only on $Z$.

### Additional conjuncts

Permit extra checks that must accept $`U\cap Z`$ and are ANDed with the main answer. Any rejection forced on the residual at the given weight by values on at most $J$ rows is impossible here, by the repairs. This includes adaptive observations with such rejection witnesses. One can also specify before routing a polynomial list of sets of at least $J$ rows, each partitioned into groups of bounded size. A rejection witnessed by the absence of an entirely full group in one such set is impossible after [the earlier full-group padding](https://github.com/amcnamara/research-complexity/blob/8ca6c8c7c21d59eb055601c5376cb350d1c1b347/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#avoiding-the-prescribed-sets). Indeed the same segment bound applies, leaving at least half the groups free in each set. On the exterior, making rows full independently with probability $1/20$ hits a whole group in each set with probability tending to one and uses at most $v/10$ such rows with probability at least half. There is room before padding to $w$. The listed outputs can be treated as high here. Any other use of their internal gates must be justified separately.

## The negative test

Add any selection of parity equations over the binary field. If the selected parity leaves and all information leaves with surviving coefficient are pinned to single values with odd total, the mask is in $`V\cap Z`$. A doubled information leaf is harmless when its coefficient cancels.

For this, put slope one on all wires of the selected XOR trees and zero on the others. Propagate backwards at equality vertices by adding child slopes on the stem. Keep slopes constant along paths and put zero slopes on all private and unused edges. Every enabled tuple has fixed local slope sum, zero away from leaves and equal at the leaves to the stated contributions. Write $b$ for the resulting odd vector. By leaf elimination on a spanning tree choose offsets $`p_f`$ with incidence sums $b+c$, possible because the total is even. On edge $f$ use the two table entries $`p_f+s_f a`$ for addresses $`a\in\{0,1\}`$ and the assigned slope $`s_f`$. This common table column contains the entire mask, including the exterior padding. The regional argument already put it in $Z$. In particular reversing one ordinary parity leaf on a coherent singleton test forces rejection at weight $w$.
