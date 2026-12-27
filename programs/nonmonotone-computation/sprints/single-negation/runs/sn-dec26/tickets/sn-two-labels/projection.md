# Dropping the label bound in a small source

**A limit of the lists.** If the right proof can add unboundedly many labels, even a linear source of linear width can force exponentially many entries in the [specified lists (6)–(8)](proof.md#applying-the-family-test-to-an-actual-prime). Projecting each right witness to two of its columns suffices in the very same example. This separates the methods. The underlying increasing bit is cheap.

## What may be projected?

Retain the primes $`U_i,V_j`$, right families $`Q_i`$ and table bits of the proof. Define

```math
J(q)=\{j:q\in V_j\},\qquad
D(p)=\{j:V_j\subseteq K(p,\,\cdot\,)\}.
```

For each $`q\in Q_i`$ one may select any set $`H_i(q)\subseteq J(q)`$ meeting $`D(p)`$ for **every** $`p\in U_i`$. Such a set always exists because the full list meets each of these sets by actual right-slice decomposition. An enabled $q$ makes all selected bits true. Conversely, for any enabled $`p\in U_i`$, if all selected bits are true then a position in $`H_i(q)\cap D(p)`$ supplies an enabled right proof accepted with $p$. Thus (7) with the projected conjunctions is sound on all words and complete before shortening the lists.

This gives a second use of [degree-bounded selection](proof.md#extensions-and-the-first-missing-implication). Write $`Y(X)=\{j:r_j(X)=1\}`$. Suppose for each minimal true word $W$ of the query some active $i$ has a projected conjunction true and at most $k$ distinct positive values of

```math
|H_i(q)\setminus Y(W)|,\qquad q\in Q_i.
```

Over the at most $w$ right positions, keep a rational basis of the incidence vectors through degree $k$ for each family of projections. The polynomial in the proof, with $`Y(W)`$ as the present set, preserves a true projected conjunction. Every retained conjunction is sound when gated by its left bit. Positivity extends completeness to supersets. The additional binary gates are bounded by

```math
w\left( w\sum_{j=0}^k\binom{w}{j}+2\right).
```

For example, projected sets of size two meet the degree condition regardless of the raw support size. This hypothesis asks for hits against **all** proofs of the left prime. Checking one left representative would leave a gap in soundness. No universal bound on the required projections is assumed.

## A growing block control

Use $`t\ge1`$ independent blocks of the [four-position construction](examples.md#a-source-with-a-forced-miss), with one copy per position and no common block. This is the simpler identity comparison in place of the permuted classes of the [earlier selected tests](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/examples.md). Each side requires two of four bits in every block. A proof chooses exactly two per block. The two data sides have disjoint raw labels. Use one probe tag per data bit, one main tag, and one physical product $`V=L\land R`$. Keep the main and probe branches of $`D_0`$ and the guard form of the four-position construction, with the following changes.

* For the main tag the guard now requires two common positions in **every** block. Thus $`K(p,q)`$ accepts exactly when the choices differ in some block.
* Each probe checks for two other bits on its own side within its named block. Thus the accepting probe column requires that named position.

In the private positive completion, the main branch requires the main tag, both side outputs and the existence of a block with two different enabled pairs. A probe requires its tag, its side output and the indicated data bit. Use private copies of the side circuits shared among these completion tests. All these requirements are positive. For the main branch, choices in other blocks are independent. For a probe, a true side output lets a present named bit be included in an enabled choice. This completion therefore computes the upward closure of the accepted supports. As before, combine it with the guard and $`D_0`$ to give a total increasing output with one NOT. The raw input count is $`16t+1`$ and the joint binary count is $`O(t)`$ since a four-position block uses only constantly many gates.

The width is $`4t`$. At each side, the primes are the named-position columns. In a main context they combine by union over positions outside the opposite proof. Each of the $`6^t`$ distinct rows is prime by incomparability on probes. Both sides are forced to use columns at this width. A product of any two prime columns contains an equal sequence, since the one required position on each side can be included simultaneously, even in the same block. Hence there is a miss at $V$.

Here are details for the internal products. Combine blocks on each side by a binary tree of ANDs. At every subtree of complete blocks, columns are empty, full, named-position requirements or unions of such requirements. Fixing the other blocks either already creates a difference or leaves the test of a difference within the subtree. A probe elsewhere gives a constant, a probe within supplies the corresponding named position. These position columns are incomparable, and their union is full. Each prime at an internal AND therefore factors as a position on one child times the full set on the other. Decompose that full set into child primes. Within a block an OR of the six ANDs of distinct input pairs works with row leaves and columns at all binary gates. Its restricted columns are generated by the same four probes. The prefix recurrence used in the checks also works. It uses columns for its internal gates and forms each conjunction with a raw leaf as a row child. A restricted probe tests one position inside or a constant determined outside. A main context either accepts all or asks for some position outside the opposite block pair. The nonempty restrictions are therefore generated by the inside probes and possibly the full column. In a partial prefix with at least one chosen position, full is already their union. The remaining branches have the same passing tables as in the single block. There is just one missed query.

## Why every full entry is needed

Identify proofs with their chosen positions tagged by block, temporarily forgetting which side they came from. For a named left position $i$ the right family $`Q_i`$ is exactly the sequences omitting $i$. Its size is $`3\cdot6^{t-1}`$. Fix any such $q$. Form $p$ by changing one of the two positions of $q$ in the block of $i$ to $i$. On exactly these data bits there is just one enabled proof on each side and $`K(p,q)=1`$. The only active left prime with $q$ in its list is the one for $i$. Every full right list $`J(q')`$ has size $`2t`$, and on this word the active right positions are exactly $`J(q)`$. Thus neither a different raw support nor a different full conjunction in (8) can substitute for $q$.

Consequently all $`12t\cdot6^{t-1}`$ incidences are necessary if we just delete entries and keep either of the two original tests. Even the number of distinct right supports needed is $`6^t`$. Every accepted right proof adds $`2t`$ raw labels. For each of the minimal words just constructed the right supports in the unique covering family have all deficits from zero through $`2t-1`$. The block omitting $i$ can lose zero or one position relative to $q$, every other block zero, one or two independently. Hence the weaker distinct-deficit test on raw supports also has no fixed bound here.

**Projection restores linear cost.** For $`q\in Q_i`$ keep only its two right positions in the block of $i$. Every $`p\in U_i`$ must omit at least one of these positions, since it includes $i$. That position's column is contained in $`K(p,\,\cdot\,)`$, proving the required hit. There are three distinct projections per left prime. OR the $`12t`$ conjunctions of three prime bits at cost at most $`36t`$ binary gates beyond the child tables. Equivalently, each triple is a [selected test](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) at threshold three. A rejecting rectangle forces equality of the two sequences throughout, so no rejecting union contains such a triple. This control shows why large lists cannot establish a negative answer about deletion.

[blocks.py](blocks.py) recomputes the matrices and checks the projected answer on all 256 and 65,536 data words for one and two blocks using the prefix implementation. It checks witnesses for every full entry and the deficit ranges through six blocks. At six blocks the two counts are 559,872 full incidences and 72 projected triples. The proof for all block counts is by hand.
