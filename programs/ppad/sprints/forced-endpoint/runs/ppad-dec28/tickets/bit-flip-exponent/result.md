# One shared flip word with a power saving

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**Yes. One can take $`\epsilon=1/3`$.** Let $`p=\lceil\log_2 S\rceil`$. In the [possibly empty named box model](https://github.com/amcnamara/research-complexity/blob/f18a852f990c31afe9810170d1ee4c42db4d22d8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-perimeter-savings/result.md#promise), there is a deterministic graph with at most

```math
e=O\!\left(\frac{S^2}{p^{4/3}}\right)
```

distinct answers requiring correction on every promised input. This includes all components. The graph uses no label probes at setup, $`O(p)`$ for a complete raw check, and $`O(1)`$ more for a proposed flip. Only one word can ever succeed on a given board. No supplied triangle, count report or access to gate descriptions is needed.

The [previous perimeter bound](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/bounds.md#perimeter-pairing) was $`O(S^2/p)`$. The new step is to pair genuine surplus terminals of different blocks using sampled counts at several scales. A bad estimate can leave an extra genuine terminal unmatched. It cannot create an answer in an empty box. The [isolated-pair calculation](scales.md) gives a matching lower example for this particular graph. The [earlier candidate lower bound](https://github.com/amcnamara/research-complexity/blob/f18a852f990c31afe9810170d1ee4c42db4d22d8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-perimeter-savings/result.md) for arbitrary graphs is $`\Omega(S^2/(p^{3/2}(\log p)^2))`$. The upper proof here is independent of that lower bound.

[Routing and count](routing.md) · [Sampling](sampling.md) · [Examples](scales.md) · [Costs](costs.md) · [Evidence](evidence.md)

## Promise and sign convention

Divide the $`2tS`$ by $`tS`$ unit grid into aligned boxes of side $S$, a multiple of $`36`$, with $`t\ge 2`$. The two halves meet at horizontal coordinate $`tS`$. Use southwest to northeast diagonals. Exterior labels are $2$ except for $`0,1`$ at $`(tS-1,0),(tS,0)`$. Around a box read its perimeter counterclockwise. An entrance reads $`01`$ and an exit $`10`$. Call them ports, counting exterior ports too.

The charge of a box is the number of entrances less the number of exits. It is also the signed sum of its full triangles. Indeed, on a full triangle the cyclic counterclockwise orders $`012,102`$ give signed edge sums $`+1,-1`$. On any other triangle the contributions cancel or are absent. Opposite readings of each interior edge cancel on adding. This works on every union of blocks used below.

Require at most three ports per box and nonzero charge in every box containing a full triangle. Within each half all nonzero charges agree in sign. Only a designated box $X$ can have a mixed triple. It may also be empty, including the case of one entrance and one exit. No occupation bit is given. A box with zero charge is empty of full triangles, so every block inside it has zero charge as well. This last implication is essential.

The right and left totals are $`z,1-z`$ by the exterior boundary. The decision is $`[z\gt 0]`$, red for one and blue for zero. For an occupied box with half indicator $H$ equal to one on the right and charge $q$, the decision is

```math
H\mathbin{\oplus}[q\lt0].
```

On the right the sign is that of $z$. On the left the charge has the sign of $`1-z\ne0`$ and $z$ is integral. This rule allows arbitrary cancellation of opposite full faces within the box.

## Constructing the graph

Use the [mutual proposal conventions](../../../../../../CONTROL.md). A loop has both incidences. The distinguished source has no incoming incidence and a mutual outgoing incidence. Every other vertex with exactly one incidence is an answer. At each answer the initial vote XOR existence of a successful word must be the decision. There is no promise of correctness on a board violating the geometric hypotheses.

### Block terminals and direct arcs

In every box cut blocks of side $`b=\Theta(p)`$, allowing short final intervals. A binary edge reading $`01`$ or $`10`$ on a block wall gives one terminal **on that block's side**. Across an interior block wall insert the arc from its exit to its entrance. On the original box perimeter reserve the corresponding incidence for the joins below. These are the wall incidences.

Use [the partial matching](routing.md#partial-matching-by-rank) for the other incidences. First pair opposite entries of each block perimeter in rank order. Then pair additional surplus terminals inside a group of blocks. Each pair gives one arc from an entrance to an exit. Here is why a large group is affordable.

* For $n$ of order $`p^{1/3}`$ a group consists of $n$ by $n$ blocks. Split each leaf's actual surplus units evenly, up to one, into $`h=n^2`$ channels. Use their exact signs.
* For a fixed channel a quadtree junction pairs directed slots by rank. Its parent interface represents a signed estimate of the region's charge divided by $h$. Estimate it directly from the region perimeter using [fixed affine samples](sampling.md). For padded perimeter $`N_i`$ and sample fraction $`1/T_i`$ the absolute errors summed over channels are at most $`h+2N_i\sqrt{T_i/h}`$ by (1).
* A surplus terminal follows one channel through the tree until it reaches another terminal or an unmatched slot. Keep only direct arcs between two actual terminals. The signed slots ensure that each such route goes up and then down and is reproducible from both ends. Only $`O(p)`$ label reads are needed along the entire route by [the geometric query sum](routing.md#queries-for-a-specified-terminal).
* Every genuine terminal still unmatched reaches a different unmatched slot. At a junction, true child charges add to the true parent charge. Consequently the number of unmatched slots is bounded by the total absolute error at incident interfaces, plus the actual net charge at the root in absolute value. In the sum, each error appears at most twice. [Equations (2)–(5)](routing.md#total-number-left) give at most $`O(n^4)`$ unmatched terminals per group and $`O(S^2/p^{4/3})`$ per box.

Every terminal has exactly one wall incidence once the joins are made. It has the complementary incidence precisely if matched. In a neutral box all terminals are paired already at the first stage. This remains true when some internal estimates are nonzero. In a portless box the charge vanishes, so no copy of that box will be needed.

### Box joins and the source

Use [the nonempty subset copies](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port). For each box take a copy of its terminals and internal arcs for every nonempty subset of its actual ports. Represent a subset by its strictly increasing perimeter positions in counterclockwise order from the southwest corner. Reverse all internal arcs in copies of even size, including both the matching arcs and the interior wall joins.

At each box port $u$ complete the reserved wall incidence in the copy with subset $D$ as follows.

1. If $`D=\{u\}`$, join to the singleton on the opposite side, from exit to entrance. At the unique exterior inlet insert an arc from the distinguished source instead.
2. Otherwise join at $u$ to the same terminal in the copy with subset $`D\mathbin{\triangle}\{u\}`$. This operation toggles membership of $u$. Both subsets are nonempty, they have opposite parity and the toggle is involutive. Supply the wall incidence entering the terminal for an original entrance in an odd copy or an original exit in an even copy. In the other two cases the wall incidence leaves it.

Every wall incidence is now supplied exactly once. The two orientations in each toggle are complementary, as are the two in each singleton join. The graph has at most one incoming and one outgoing arc at every vertex. Set a missing proposal to self, leave unused codes looping and give the source predecessor self. The inlet singleton has predecessor the source, whose successor is this different code. These maps realize exactly the required mutual incidences. The only answers are the unmatched genuine terminals in every copy, regardless of whether their components contain the source.

## Vote and common word

Vote by $H$ XOR the exit indicator of the **first port in the subset**, using its original direction before any copy reversal. At an answer the box has nonzero charge. Outside a mixed triple, its ports must therefore all have the same direction. In a mixed triple the charge has the majority sign.

The only possible word is the strictly sorted triple of actual perimeter positions at $X$. Given a candidate, require the answer box to be $X$, all positions to be in range, distinct, sorted and genuine, the signs to be mixed, and the first subset port to be the minority among the three. This needs at most six further vertex labels. The cap makes the successful list unique over the **entire input**, including across copies and components. The corrected vote is the charge rule on every answer. The verifier tests a proposed word. The construction need not find a word or decide its existence during setup.

In a mixed triple at most four subsets have the minority port first, since they must contain it. Only those copies of $X$ require any correction. Multiplying the per-box bound by four gives the claimed result. The proof uses no relation between verifiers on different boards, no correctness assumption on inadmissible layouts and no information about the number of corrections elsewhere.
