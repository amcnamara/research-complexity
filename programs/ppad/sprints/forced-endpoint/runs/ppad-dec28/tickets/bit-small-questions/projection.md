# A short existential predicate for a large group of triangles

[Sixth review, supplied-address convention](https://github.com/amcnamara/research-complexity/blob/e516bde31158f815c9eabb21a07f730138772f69/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-083248-hour-06.md) · [Walk identities](Walks.lean) · [Synthetic checks](intervals.py)

**Claim.** In the [fixed exterior](https://github.com/amcnamara/research-complexity/blob/753594f11ee5f76d3a1fabbbca022f6ff172b737/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md#problem), let $N$ be the printed bit length and $g$ the number of binary gates of the labeller. Use the raw coordinate bits occurring in gate inputs or either output index. Write $`h_x,h_y`$ for the numbers used on the two axes, $`h=h_x+h_y\le2g+2`$, and put

```math
 p=\lceil\log_2(N+2)\rceil,\qquad u=h+10+2p,\qquad M=2^u .
```

There is a collection of at most $M$ classes of full triangles with the following properties.

1. Each class has one vote. Members within a class are distinct actual triangles. Classes may overlap.
2. The union misses equally many triangles of either vote.
3. For **any fixed** requested vote and positive exponent $a$ supplied at construction time, the existence of a class with that vote and at least $`2^a`$ members is the satisfiability of a predicate with $`O(g+1)`$ binary gates and $`O(g+1)`$ input bits. This predicate is produced in deterministic time polynomial in $N$ and the bit length of $a$.

The class collection serves every threshold. Only the circuit for property 3 depends on the threshold. In particular the exponent may be of order $N$. No circuit comparator of that width is needed. The main step is to remove Cartesian products that cancel exactly, leaving only **one** multiplicity to test.

## Sectors and projections

Use the $2W$ by $W$ rectangle of unit cells. Its diagonal goes from southwest to northeast. Split the cell columns at $`0,1,W-2,W-1,W,W+1,2W-1,2W`$, and rows at $`0,1,W-1,W`$. Use half-open intervals. Each of the at most 21 sectors has a fixed half and fixed flags for exterior labels at its four corners, including the two exceptions on the bottom. An exterior sector has at least one axis consisting of a single step.

On each axis take the projection $`P(z)`$ formed by retaining the used bits of integer $z$ in order of significance and packing them consecutively, numbered from zero. A step means a cell coordinate $z$ and the transition $`P(z)\to P(z+1)`$. It has an **occurrence**, even if other steps have identical projections. A pair of projected steps determines the four labels in a given sector. The two triangles are treated separately.

A projected walk satisfies $`P(z+1)\le P(z)+1`$. Indeed, if the first zero of $z$ is used, the used trailing ones reset and that bit increments the rank by one in total. If it is unused only the resets are seen.

## Keep one occurrence per forward rank

For a nonempty interval of steps $`[A,B)`$, consider its endpoint **vertices** $`A,B`$. Take the highest differing bit of these two integers. Let $`c,c+1`$ be the adjacent vertices at the corresponding change from the low to the high half of their common prefix interval. Retain step $c$. The vertex $c$ has all lower bits one, while $`c+1`$ has all lower bits zero. Therefore $`P(A)\le P(c)`$ and $`P(c+1)\le P(B)`$.

On $`[A,c)`$ keep one occurrence of each forward step $`z\to z+1`$ of **ranks** with $`P(A)\le z\lt P(c)`$. On $`[c+1,B)`$ do the same for $`P(c+1)\le z\lt P(B)`$. Every requested step exists by the unit bound on increases. The two lists and the connector count occurrences separately. We can fix the first such occurrence for the proof. The predicate only needs to know that an occurrence exists.

Write $R$ for the retained physical steps of this axis. On an axis with $m$ used bits, $`|R|\le 2(2^m-1)+1`$. Its projected support is specified by two constant rank intervals with an increment and one constant pair. This costs $`O(m+1)`$ binary gates by ordinary bitwise comparison and carry propagation. Include the direct singleton when the interval has only one step. For every function $`\phi`$ from projected ranks to integers the discarded steps $`D=[A,B)\setminus R`$ obey

```math
 \sum_{z\in D}\big(\phi(P(z+1))-\phi(P(z))\big)=0 .
```

Indeed on each side of the connector the retained steps telescope to the same endpoint difference as all physical steps. [Walks.lean](Walks.lean) proves the crossing, distinct choices, telescoping complement and disjoint union statements given the increase and endpoint inequalities.

## Why it is safe to drop products

In a sector keep the union

```math
 (R_x\times\text{all row steps})\ \cup (\text{all column steps}\times R_y).
```

A singleton interval loses nothing. Thus a discarded product $`D_x\times D_y`$ has no exterior exceptions. In the interior the label of a vertex is a function of the two projected ranks.

Give a directed edge flux one on $01$, minus one on $10$ and zero otherwise. Its sum on a counterclockwise triangle is precisely the signed indicator of being full. This is the planar oriented counting identity, as in [Friedl, Ivanyos, Santha and Verhoeven, v1, Theorem 2](https://arxiv.org/pdf/quant-ph/0505185v1#page=6). On a cell the diagonals cancel. For the projected horizontal step $`x\to x'`$ and vertical step $`y\to y'`$, the result is

```math
 H(x,x',y)-H(x,x',y')+V(y,y',x')-V(y,y',x),
```

where $`H,V`$ give the flux along the horizontal and vertical directions of increasing physical coordinate. Sum the horizontal difference over discarded vertical steps for each horizontal step. It vanishes by the preceding potential identity. Sum the vertical difference in the opposite order. It also vanishes. This is `product_zero` in [Walks.lean](Walks.lean). Within a fixed half the difference between the two vote counts is this signed sum up to a fixed sign. Hence the omitted full triangles split equally between the two votes. This argument permits nonconsecutive discarded steps.

## Count the other axis by dyadic blocks

Consider one of the two products that were kept. Fix a retained occurrence on the first axis of that product. For the other axis let $I$ be its set of $m$ used positions, lowest position zero. Decompose the step indices $`[A,B)`$ into disjoint blocks. This time compare $A$ and $`B-1`$, since we are covering **step indices**. Put each of these two indices in a singleton, once if equal. If they differ, take their highest differing bit $k$.

* For each $`v\lt k`$ where $A$ has a zero, take the numbers agreeing with $A$ above $v$, with bit $v$ set to one and the $v$ lower positions free.
* For each $`v\lt k`$ where $`B-1`$ has a one, take the numbers agreeing with $`B-1`$ above $v$, with bit $v$ set to zero and the $v$ lower positions free.

The highest disagreement with the appropriate endpoint assigns every other step to exactly one block. Each block has one last step, which is treated separately. For the other steps take $`t\lt v`$ trailing ones and fix the used bits strictly between $t$ and $v$. Below $t$ the projection changes from ones to zeros. At $t$ it changes from zero to one if that position is used. Above $t$ the bits are unchanged. The two projections are therefore fixed. With

```math
 Z(r)=|\{i:0\le i\lt r,\ i\notin I\}|,
```

the number of distinct steps in this group is exactly

```math
 2^{Z(v)-Z(t+1)} .
```

Here each unused position strictly between $t$ and $v$ can vary independently. For each retained occurrence, group and triangle index, keep the class if full. Each has a single vote. Singleton steps contribute only classes of size one. Within each product the classes are disjoint. Between products use the union for coverage, never sum sizes to claim distinct physical occurrences.

There are at most $`2(N+1)`$ blocks including the singletons, at most $`N+1`$ types per block including its last step, and at most $`2^m`$ choices of used middle bits. With the retained axis count, the 21 sectors, two choices of product and two triangle indices this gives at most $`336(N+1)^2 2^h\le M`$ classes.

## Testing a threshold without long binary weights

Because $`a\ge1`$ all singleton groups can be omitted from the **test**. Fix the endpoint template of the block. Group allowed pivots $v$ by their order relative to $I$, using separate categories for the used positions themselves and for each gap before, between or after them. Do the same for the carry positions $t$. There are at most $`2m+1`$ choices on each list.

Keep only the **largest** allowed $v$ per category and the **smallest** possible $t$ per category. Moving to these representatives preserves the two projected steps, with the same free middle values. The forced high template is unchanged on the used bits, since equality with a used pivot is preserved. The same holds for the carry change. The exponent can only increase. Conversely every representative passing the threshold is a real block and carry, since $`Z(v)-Z(t+1)\ge a\gt0`$ forces $`t\lt v`$. This proves existence equivalence even when two positions originally lay in the same unused gap.

For these two sorted lists build the following circuit.

1. Use one bit per representative, enforcing exactly one selected in each list. A running OR and a repeated-hit flag suffice. Compute prefix and suffix ORs of both lists. They give all comparisons to fixed used positions. Equality with a used position is a direct wire or false.
2. For each $v$ compute at **construction time** the last index in the sorted carry list satisfying $`Z(t+1)\le Z(v)-a`$. This is a prefix by monotonicity. Feed the OR for that prefix to an AND with the selector for $v$, using zero for an empty prefix. OR over $v$. The entire test costs linear size. The indices only choose wires.
3. At each used position use its comparison flags to choose the prescribed lower pair, the middle common free bit, or the fixed upper template with its pivot flipped. Use one free bit per used position, ignoring it where forced.

The [finite gate control](intervals.py) implements these steps in at most $`28m+14`$ binary operations per template with signs free. Signs could also be absorbed into the consumer tables. The retained-axis test is linear too. Four copies of the original labeller suffice to obtain the corners from these projected inputs. All raw wires actually read are provided. Exterior overrides, orientation, fullness and vote use constant additional cost. Take an OR over the constant number of choices of sector, product, triangle index and endpoint template. This proves property 3. Preprocessing may inspect the entire header, use the entire width of an integer and sort positions. None of that becomes an extra uncharged test of existential bits.

## Controls and limits

[intervals.py](intervals.py) checks all 18,042 intervals and position masks for one to five coordinate bits. It matches 15,784 repeated projected pairs at their maximum class multiplicities by independent physical enumeration and the two representative lists. Among 10,000 selector evaluations through 1,025 raw bits, 610 were valid positive certificates. The largest sampled circuit for those two selectors and projected steps had 844 gates. In 216 synthetic grids, the discarded products contained 30,476 full faces and each product balanced. The two retained products overlapped on 11,672 full faces. These are controls for the combinatorics, including small widths outside the box promise.

[Walks.lean](Walks.lean) also checks the numerical implication used for level growth with a charged number of lost faces. Its five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The projections from raw bits, the label-to-flux equation, the dyadic cover, the gate construction and asymptotic costs are hand arguments. Replay from the checkout using Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions
python3 -B -Werror "$d/intervals.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walks.lean")
```
