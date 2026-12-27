# Forcing many inspections on the zero input

Use the [same exact decision and inspection model](adaptive.md). The following change to **any** exact decider costs less than $5N$ additional ordinary gates and forces

```math
D\ \ge\ (1-o(1))\sqrt{N n\log_2 n}.
```

Every valid inspection tree for this same circuit uses at least $N$ different wires across its live paths. Both assertions include raw inputs, intermediate signals and the final output among the permissible questions.

## A family on which the original circuit can be silenced

Let $F$ accept all words of weight at most $t$. This holds for the square MCSP threshold, for sufficiently large $n$, with

```math
w=\lfloor\log_2 n\rfloor,\qquad h=\lceil n/w\rceil,\qquad
t=\left\lfloor\frac{n^2-4h2^w}{h}\right\rfloor\sim n\log_2 n .
```

As in the [earlier sparse-ball calculation](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md), split each address into $h$ blocks and build all equalities on each block using prefix ANDs on literals. A block of length $u$ costs at most $`u+\sum_{j=2}^u 2^j\le4\cdot 2^w`$ including negations. Testing up to $t$ chosen addresses by conjunctions and disjoining the hits costs at most $th$ further gates. Zero uses one constant. The setup is $`o(n^2)`$.

Partition the $N$ coordinates into $t$ buckets each consisting of $q$ nonempty groups, where $`q\ge2`$ and $`tq\le N`$. Balance bucket sizes to within one and likewise group sizes. Let $A$ consist of words with at most one 1 per bucket. Every word in $A$ is accepted.

1. Build a binary tree within each group. At each internal node output both the OR and the AND of the activities of the two children. The OR is the activity passed upwards. A singleton has its raw bit as activity. An AND is a collision.
2. Within each bucket compute one AND for each unordered pair of **group** activities. Add these results to the collisions. Do not build ORs of activities of different groups.
3. Let $G$ be the OR of all collisions. Feed $`x_i\land G`$ in place of every use of input $`x_i`$ in the old decider, including a possible output designation. Use one shared mask per raw input.

A pair of ones in one group is detected at its lowest common ancestor. Ones in different groups of one bucket trigger a pair AND. Each collision requires such a pair, so $`G=0`$ exactly on $A$. There the masked input is zero and gives the right decision. Elsewhere the masked input is the original input.

The $`N-tq`$ internal nodes cost two gates each. There are $`t\binom q2`$ additional ANDs and $`N-tq+t\binom q2-1`$ ORs to aggregate collisions. Including the $N$ masks, the added size is exactly

```math
4N+t(q^2-4q)-1 .
```

This counts a particular implementation with no simplification, arbitrary fan-out and independent original gates. Balanced trees add $`O(\log N)`$ depth. Set $`q=\lfloor\sqrt{N/t}\rfloor`$ to get the claimed size and $`tq\ge\sqrt{Nt}-t`$. At the opposite extreme $`t=1,\ q=N`$ gives $`N^2-1`$ extra gates and forces $`D=N`$.

## Every possible observation

Restrict to $A$. All collisions and their ORs are zero. All masks are zero. Every gate of the original circuit sees the evaluation at zero and therefore has constant value. The only varying signals are raw inputs and activities within single groups. Their sets of leaves are laminar, meaning that any two are disjoint or one contains the other.

**One path.** Pick one unit input per group. Each query on the zero path can disagree with zero on at most one representative. Every representative is accepted and must diverge from the zero path somewhere. Thus even an adaptive tree has depth at least $tq$. This argument allows inspection of every gate in the guard.

On $A$ alone the depth is between $tq$ and $`t(q+\lceil\log_2 \lceil N/(tq)\rceil\rceil)`$ for height-balanced trees. Read the group activities in each bucket and, if any is active, descend by inspecting one child per level. The upper estimate here applies only to $A$. The [general upper bound](adaptive.md) applies to the full accepted set.

**All paths.** Label a wire by the coordinates whose unit inputs change that wire relative to zero. These labels are the subtree sets above, including singleton leaves, or the empty set. For any $d$ fixed inspections, the answer pattern of a unit input is determined by the smallest inspected label containing it, with one additional pattern for having no such label. Equal labels give the same change pattern, even when an orientation relative to zero is needed. Hence there are at most $`d+1`$ patterns on zero and all unit inputs together. Separating them requires $`d\ge N`$.

The distinct query names used on paths of accepted inputs in a successful adaptive tree form a fixed separating set. Two accepted inputs agreeing on those names would follow the same path. Hence their union also needs at least $N$ names, tight by reading all raw bits. In particular, there is no general conversion from small depth to comparable fixed width on the same DAG.

**Lists.** On the subfamily with exactly one 1 in each bucket, $`d_i`$ fixed queries localized to bucket $i$ give at most $`d_i+1`$ patterns there. Ignore constants. As $`\sum_i d_i\le d`$, the product has at most $`(1+d/t)^t`$ patterns by arithmetic and geometric means. There are at least $`(N/t-1)^t`$ inputs. Some fixed observation therefore has at least

```math
\left(\frac{N-t}{d+t}\right)^t
```

compatible accepted inputs, **for every** selection of the $d$ wires. This gives a worst-case list obstruction on the very circuit forcing the large adaptive depth. The earlier fixed-wire examples with cheaper masks did not imply a large adaptive depth. The pair tests here prevent binary search across groups using their activities.

## Scope of sharpness

At $`S=O(N)`$ the ratio between the general upper bound and this lower bound is $`O(\sqrt n)`$. In the question's $`Nn^{O(1)}`$ regime the exponent $1/2$ of $N$ is sharp **conditional on the existence of a decider at that scale**. There is no such existence claim for ordinary exact MCSP here. The operation is unconditional for any starting size and does not preserve exact size minimality.

An unconditional comparison for sparse predicates uses $A$ itself as the accepted set. Just output $`\neg G`$. This drops all masks and the old circuit, still costs $`O(N)`$ and retains both lower bounds, since their proof uses only $A$. Alternatively compute collisions with one balanced binary activity tree per bucket and output the negation of their disjunction. This linear-size realization of the **same** predicate permits $`O(t\log(2N/t))`$ inspections by descent. Thus the choice of implementation can matter even when log cardinality has the same order as for the MCSP comparison, namely $`\Theta(tn)`$ for these parameters.

## Checks and their boundaries

[Taps.lean](Taps.lean) imports [Inspect.lean](Inspect.lean). The theorem `groupDepth` proves the path bound from the single-representative change condition, and `fixedWidth` proves the fixed bound from laminar labels. They use the same Boolean words and tree definition as the [upper bound verification](formal.md). The construction, characterization of every wire, union over paths, list bound and specialization to MCSP are hand arguments. Both Lean axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

[controls.py](controls.py) checks the cost and mask input on every word of five small circuits with 4 to 12 inputs, including uneven groups. It checks all raw and internal labels, their behavior on $A$, and 5,440 subsets of distinct nonempty labels over the four smallest circuits. It checks the numerical parameter choice at every $n$ from 64 through 2048. It also exhausts all choices of binary relations on three edges of a four-vertex path, star or triangle with an isolated vertex. Deduplicating solution sets within each graph gives 1,627 nonsingleton sets and 33,737 nonsingleton cells specified by fixing coordinates, counting different specifications. The majority inequality and all 301,872 trials of the splice over references, tied farthest words and actual words pass. These are small controls. Neither check searches for MCSP deciders.

Replay from the repository root with

```sh
T=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive
python3 -B "$T/controls.py"
cache=$(mktemp -d)
(cd lean && src="../$T" &&
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -R "$src" -o "$cache/Inspect.olean" "$src/Inspect.lean" &&
  LEAN_PATH="$cache" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$src/Taps.lean")
```
