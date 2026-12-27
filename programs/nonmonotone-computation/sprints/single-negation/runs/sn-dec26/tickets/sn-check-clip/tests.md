# Checks of the graph and both label constructions

[The independent derivation](independent.md) and [Rank.lean](Rank.lean) were published at `9b439f873da10e45bc7bc9a380c89ca3210c8951` before I inspected the parent argument. I also ran the raw cube, graph and gap checks in [tests.py](tests.py) before inspecting it. I added the public truth columns, cross-edge failure, [pair.py](pair.py) and [Edges.lean](Edges.lean) after disclosure.

## Graph statements

In [Edges.lean](Edges.lean), words are predicates on coordinates and the two shores may be arbitrary types. `below` proves that any accepting edge has accepting join for the underlying increasing bit. `placement` proves rejection when both shores are supported on the marked endpoints, each individual value rejects, and all joins across distinct marked indices connected by edges reject. The proof allows constant and repeated marks. It assumes the displayed support implications, which follow from the disjoint endpoints in the question. `insert` proves that replacing both endpoints of one edge by the same variable word computes the bit exactly on that word. It assumes a rejecting start and that every vertex opposite either endpoint along an edge has value zero. Isolation from occupied edges and zero elsewhere imply these hypotheses. No enumeration of the graph, induced matching bound or label construction is formalized there.

`below` uses no axioms. The two other reports use only `propext`, `Classical.choice` and `Quot.sound`.

## Finite models

Both programs use $`n=k=2`$, four cells per block, two blocks and four slots per cell. They exercise all four nonconstant increasing seeds on two bits and both possible splits. The parameters and label alphabets are **reduced for testing**. Neither program obtains a bound at large $n$ from experiments.

Each program tabulates every one of the 65,536 raw inputs to **one** block and all its 524,288 directed single-bit increases. The block summary retains the weight, both readouts, a collision flag and the set of possible decodings over all occupied pairs of cells. An empty set means no enabled pair in a collision-free block. On a collision the first test already passes. The declared outputs factor exactly through two summaries, including when labels disagree. Crossing every resulting increase with every summary of the opposite block therefore tests order on the full $`2^{32}`$-word model. The programs evaluate Boolean semantics. They do not build the charged gate DAGs.

**Direct neighbor messages.** In [tests.py](tests.py) the four chunks of a two-bit message $`(a,b)`$ contain $`a,b,a\oplus b`$ and the reversed pair, respectively. The first three are padded. Every pair has a specified linear inverse on all symbols. With and without a conflict the program checks both clip identities and monotonicity of all three outputs. It uses 108 classes and 325 images of directed increases, giving 561,600 comparisons with the other block. Swapping blocks is checked directly. It also checks single-block projections and compatible pairs.

Two deliberate faults violate the construction. Use the first coordinate as $f$, with data words written as sets of indices.

* At $`p=2`$, give the first block $`\{1\}`$ and address data $`\{2\}`$. Add a second block with $`\{2\}`$ and empty address data. The low word accepts. Omitting the mismatch term makes the larger word reject exactly at the tie.
* At $`p=1`$ use just one block carrying $`\{2\}`$ and address data $`\{1\}`$. Dropping the requirement that the target be active makes this rejected singleton code accept.

**Graph restrictions.** The same program covers all 128 bipartite graphs on two shores of size three with two specified disjoint designated edges. It tries all marked subsets, all false data and every ordered extension by induced edges isolated from the marks. For a nonempty extension it tries every false prefix in the chosen block with fixed zero addresses, then all four values at the last insertion. It also checks all orders of induced marked subsets before filling the remaining marks. It obtains 18,432 rejecting placements, 23,040 marked insertion rows and 61,128 extension rows, including 34,440 with an undesignated final edge. A separate check of 512 pairs of address and mark choices on two public bits verifies the wiring, allowing constants and repeated bits.

As a control, take AND, two disjoint edges and one cross. Put the same block with fixed addresses on the two edges with data $`\{1\}`$ and $`\{2\}`$. Each diagonal rejects. The cross join is a full accepting code and its upper clip fires at either split. This defeats the insertion argument with disjointness alone.

For inversion budgets from one through six the arithmetic check covers 2,667 strict gaps and 114 equalities with both lengths positive and at most the cap. At equality exactly the proposed cutoff rank can belong to both intervals. These are interval tests only.

**The pinned two-sided test.** [pair.py](pair.py) checks the semantics of [the paired decoder](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits) on the reduced alphabet. For two two-bit strings $a,b$ take the four symbols

```math
a,\quad b,\quad a\oplus b,\quad a\oplus J(b)
```

where $J$ fixes zero and cycles the three nonzero values in numerical order. The script checks injectivity of all six pairs by tabulation. Each decoder test adds one possible four-bit decoding per block and checks both containments and both rejections. There are 585 classes and 2,328 images of increases. The script checks 2,737,800 output triples over pairs of classes, seeds and splits, and the 576 corresponding compatible false joins over all translated labels. The two sides of the decoder are ordered, so the program checks all increases on rows and columns separately.

**Dependence control.** For the path on three blocks let each data word be an independent uniform maximal rejection of AND. For the pinned rule use a separate four-bit random vector for each incident edge. Place both outer blocks on the translated side. The frequency table on the ends factors exactly over all 2,048 draws. For the direct messages in the independent proof, each nonempty outer code reveals the center's data from its two live cells. The unconditional table over eight draws does **not** factor. Conditional on the center's data it does. This is why the direct proof first fixes all data outside the selected matching without putting their codes into the partial assignment. This weaker conditional statement suffices for the assigned inequality.

## Reproduction

Run from the repository root.

```sh
python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-clip/tests.py
python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-clip/pair.py
dir="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-clip"
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean -t0 -DwarningAsError=true -j 2 --root="$dir" "$dir/Edges.lean"
```
