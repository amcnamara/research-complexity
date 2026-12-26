# Gains inside the components responsible for noncontainment

For every fixed $`r\ge1`$ and $`C\gt0`$, the [simultaneous obstruction (7)](footprint.md) occurs with **both** graphs of degrees $`r,r+1`$ and every component of bounded order. For $`r=1`$ the components are all paths. Both degree classes have linear size on both sides. Possible gains include a linear number of target edges and a quadratic number of source nonedges. Here the only possible gains in the retained family come from joining paths in the very packing that is impossible globally.

This example has logarithmically many pins, both subset cutoffs as in (7) and a price cutoff proportional to the number of edge inputs. A larger positive price is unresolved here. In contrast, [the connected examples](footprint.md) and [the other example with lower minimum degree one](pairs.md) have direct polynomial separators.

## Six stars

Use the fifteen edges of the complete graph on $`\{0,\ldots,5\}`$ as types. Fix fifteen distinct positive lengths $`a_e`$ and a long length $L$ such that

```math
2\min_e a_e\gt\max_e a_e,\qquad
4\max_e a_e\lt L\lt 6\min_e a_e . \qquad (15)
```

The only multisets of five types with lengths summing to $L$ are the six stars, one at each vertex. In particular $`\sum_e a_e=3L`$ since each type belongs to two stars.

Here is one reproducible choice. Use $`L=5\,000\,000`$, and add these offsets in lexicographic edge order to $`1\,000\,000`$.

```text
 47948  -23425   36440  -23110  -37853
  6683   28742   21305 -104678  -42561
-33240   92543  -18782   -3839   53827
```

[The check](stars.py) tries all $`\binom{19}5=11\,628`$ multisets, allowing repetitions. Here is also an existence proof independent of those numbers. Use rational offsets summing to zero on each star. The linear form of a multiset vanishes identically on that space only if its multiplicity vector is in the row span of the unsigned incidence matrix. Such a vector has entries $`\lambda_i+\lambda_j`$ for types $`ij`$. Deleting at most five support edges leaves a connected graph or an isolated vertex and a connected remainder, since separating two or three vertices costs at least eight edges. The remaining graph has at least ten edges, hence has an odd cycle by the bipartite bound of nine. Alternating around it forces all coefficients $`\lambda_i`$ in its component to vanish. The only possibility at weight five is a star around the isolated vertex. The same reasoning excludes the difference of any two distinct coordinate vectors from the row span. Avoid these finitely many proper hyperplanes, scale to integral offsets, and use a sufficiently large common baseline with $L$ five times that baseline.

For antecedents see [Rizzi, IWOCA 2015, first page](https://nms.kcl.ac.uk/iwoca/problems/Rizzi2015.pdf#page=1) on tight stars with half weights and [Caprara and coauthors, section 2.1, Proposition 1](https://doi.org/10.1007/s10107-014-0791-z) on encoding perfect matchings by exact sums. The extra requirements here concern repetitions, the residual weights after arbitrary reservations, and a graph orbit separation problem. No priority claim for the packing idea.

## Templates

Take arbitrarily large odd $m$. For an integer $`h\ge\max(1,12r/C)`$ put $`M=2^{hm}`$. A component of length $j$ is the Cartesian product of the path of order $j$ with the clique of order $r$, with indices matched between consecutive fibres. Use the following multiplicities.

| Component | Source $A$ | Target $B$ |
|---|---|---|
| Each short type $e$ | $`M+m`$ | $M$ |
| Long | $M$ | $`M+3m`$ |

Each component is connected with $`2r`$ vertices of degree $r$ at its ends and every other vertex of degree $`r+1`$. Each component costs $r$ edges less than the degree sum at constant degree $`r+1`$ would give after halving. Thus [in our notation](height.md)

```math
n=r(4M+3m)L,\qquad d=12rm\le C\log_2 N,\qquad
g=2d,\qquad E=0 . \qquad (16)
```

The inequality holds for all large $m$. Both fixed templates have ordinary polynomial recognition by bounded degree.

A containment would pack each target component with whole source components, since these are connected and all vertices are used. By (15) a short target must receive exactly its own type. Each long source fills an entire long target. The remaining $`3m`$ long targets each require exactly five short sources, hence one star. If $`t_i`$ stars with centre $i$ are used, then

```math
t_i+t_j=m\quad\text{for every type }ij . \qquad (17)
```

A triangle forces $`2t_i=m`$, impossible. Conversely for even $m$ the equal half counts give a containment by placing each star in successive intervals of fibres. In the odd case one cannot discard the short components and use the common long ones to witness noncontainment by themselves.

## Reservations and extension bijections

Take $`k=\lfloor m/4\rfloor`$. Retain a partial bijection of at most $k$ pins when there is the following witness on just the target components touched by the pins. Assign to each such component a disjoint collection of whole source components. Use equal short or equal long assignments, or fill a long component with a star of short components. A star is placed in any order on consecutive intervals of fibres. Each source component may be reversed and use its own permutation of the $r$ indices throughout its interval. Require the pins to agree with these placements. On forgetting pins discard any placement that becomes untouched. This gives restriction closure, forward preservation and no high to low match.

Fix one witness at a state with space for another pin. On already assigned components use that witness for all unpinned vertices. On unused components provisionally give all short targets equal sources, and give all long sources equal targets. These assignments fit. Indeed write $`s_i`$ for the number of reserved stars centred at $i$, and put

```math
x_i=m/2-s_i,\qquad T=3m-\sum_i s_i=\sum_i x_i,\qquad
m-s_i-s_j=x_i+x_j . \qquad (18)
```

Every $`x_i`$ is positive. The unassigned sources of short type $`ij`$ number $`x_i+x_j`$ and exactly $T$ long targets remain.

On each of these long targets separately put the distribution on full placements which chooses centre $i$ with probability $`x_i/T`$, then a uniform remaining source of each required type. A fixed order, orientation and index matching suffice. Each target position receives total mass one. Each vertex of an unassigned source of type $`ij`$ is used with total mass

```math
T\frac{x_i+x_j}{T}\frac{1}{x_i+x_j}=1 . \qquad (19)
```

Use the corresponding vertex marginals, without requiring simultaneous placements across targets. Together with the fixed assignments this gives a matrix on free vertices with both margins one. Any set of rows has at least as many neighbouring columns by summing the mass, so Hall's theorem gives a single bijection in the support.

For any one new pair of this bijection there is a witnessing placement on the touched component. It uses no source occupied by earlier reservations. Keep this placement and all the earlier reservations. All other provisional choices may be forgotten. This is exactly the individual extension condition even on repeated rounds. A joint integral star assignment would violate (17).

## Simultaneous gains and prices

Gains on the pins are a subset of the joins between consecutive short components in the reserved stars. They form a matching because every interval has at least two fibres. With $l$ gains and $p$ promotions on the pins, $`2l\le k`$ and $`p\le k`$. Both $`d-l`$ and $`g-p`$ are of order $`\log n`$.

At any retained state one can reserve a new star on any untouched long target, supplying any one remaining short component of each of its types. There are at least $`M-k`$ such targets and at least $`M+m-5k`$ unused sources of any one short type. Consider the star at zero with types $`01,02`$ first. Its first join supplies a possible target edge and, with only one pin, a possible promotion. Any pair of unused sources of these two types supplies an endpoint pair for a possible source gain. The ordering and permutations can be chosen afresh for each such choice. Pin only the endpoints required. This gives $`\Omega(n)`$ distinct target positions of each kind and $`\Omega(n^2)`$ source pairs whenever the respective one or two places are free. For every fixed $r,C$ choose $h$ once. Then some $`\gamma\gt0`$ suffices for all the strict binomial inequalities in (7), by $`\binom ab\ge(a/b)^b`$. Restrict $k$ to $`\lfloor\alpha\log_2 n\rfloor`$ for a sufficiently small fixed $`\alpha\gt0`$ if desired.

For the price use [the exchange bound (8)](footprint.md#why-many-input-wires-are-needed) with $`D=r+1`$ and $`\delta=1/(100rL)`$, changing how the preliminary positions are filled. Complete every reservation, using at most $`krL=o(n)`$ positions. For each remaining high degree label of the inspected set $W$, place an entire common long component identically on the two sides, filling any other positions of that component with unused labels. Skip labels that have already been filled. There are at most $`\delta n/(8(D+1))`$ such labels, fewer than $`M-k`$ for large $m$. These placements use fewer than half the labels altogether. All edges within the prescribed positions are ordered and no remaining source vertex is adjacent to any of them. The exchange proof now applies verbatim to the rest. It follows that every retained price exceeds $`\lfloor\beta N\rfloor`$ for some common $`\beta\gt0`$.

This finishes (7) on a single family for each choice of parameters. The large multiplicities of common components make the gains numerous. Cancelling equal components is valid when reasoning about a packing. Using such a cancellation in a positive circuit on unknown physical labels would require a separate construction.

## Checks

[Stars.lean](Stars.lean) proves the contradiction from three equations in (17), the residual identities and positivity used in (18), and Hall's cardinality inequality from equal margins after clearing denominators. Its four declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. In addition to the exact-length check, [stars.py](stars.py) checks 2,705 multisets of reserved stars, 40,575 unit margins and 154 degree and edge counts. The graph arguments, passage from placements to vertex marginals, Hall application, prices and asymptotics are hand proofs.
