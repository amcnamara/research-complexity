# Leaving a small graph free inside a product restriction

A fixed external atom selects one deterministic circuit. If many such atoms are known in advance we can force their transcripts to be constant on one smaller graph. The issue for mixing with the remaining law is to do this **without inspecting the other live bits**. This is needed for a signed estimate from the remaining guards. Here is a sufficient restriction.

## Statement

Use $`N=\binom V2`$, a pool of $`B=\lfloor V/4\rfloor`$ vertices and $`L=\binom B2`$ pool edges. Fix all inputs outside the pool by constants. A transcript consists of the successive answers of at most $`C\log_2 N`$ adaptive tests. At each earlier answer prefix the next test is a positive depth-two AND and OR circuit with unbounded fan-in. Its description can be a DNF or a CNF. Assume polynomial total description size over all prefixes and over the designated collection of transcripts. The constants and degree are fixed. The observations after the tests play no role in this lemma.

Fix any $`0\lt\delta\lt1`$. Designate up to $`N^{1-\delta}`$ such transcripts. Draw independent pool bits $X$ at any fixed bias $`p\in[1/8,1/4]`$. Independently take a product mask $M$ with retention $`\theta=c/\lceil\log_2 N\rceil`$ and a uniform set $S$ of $v$ pool vertices, where $`2\le v\le V^\beta`$, $`0\lt\beta\lt\delta/4`$. Write $`E(S)`$ for its edges. Freeze the values of $X$ only outside

```math
M\cup E(S).
```

For a sufficiently small fixed $`c\gt0`$, with probability $`1-o(1)`$ **every** designated transcript is independent of the positions in $`E(S)`$ for **all** settings of the other live bits. The error is uniform in $p$. Denote this event by $G$. It is determined by $S$, the mask outside $`E(S)`$ and the revealed bits. It does not use any mask decisions on $`E(S)`$.

It is important here to let all graph edges stay free even when absent from the product mask. Requiring the whole smaller graph to lie in the product mask would be far too costly. The proof counts the first term to encounter an edge of that graph.

## Width and ordinary tree size

Write a CNF as the negation of a DNF of negative literals, reversing the answer in the analysis. Drop repeated literals, contradictions and constants in the usual way. All terms have distinct positions. Select an integer $`w=\lceil C_0\log_2 N\rceil`$ with $`C_0`$ sufficiently large for the polynomial bound. Any term longer than $w$ is falsified by a revealed position except with negligible total error. In fact select $w$ of its edges beforehand. For half or more to be in $`E(S)`$ requires at least $`\sqrt w`$ vertices. A union bound over subsets gives at most $`2^w(v/B)^{\sqrt w}`$. Otherwise at least half the selected edges are outside the planted set. Each is independently fixed to a falsifying bit with probability at least $`1/16`$ for $`\theta\le1/2`$. The remaining bound is $`(15/16)^{w/2}`$. Take $`C_0`$ large enough to get a joint error at most $`N^{-8}`$. Delete long terms for the counting argument. For an ordinary product restriction the same deletion works without the planted-set term.

On the product mask alone, use the following ordered decision tree to evaluate each transcript. At each DNF find the **first term not falsified**. If none exists, return false. If that term is already satisfied, return true. Otherwise query all of its live unqueried bits in a fixed order, without stopping inside the block. Repeat, retaining all answers through later tests. Even if a later term is already satisfied, keep this order. Call an encounter with a first nonfalsified term a visit, including a satisfied term.

For the maximum number $D$ of queries on a branch and at most $q$ tests on each path the adaptive switching estimate is

```math
\Pr(D\ge t)\le4^q\sum_{j=t}^{t+w-1}(128\theta w)^j,\qquad t\ge1.
\qquad (1)
```

This is [LIMIT at dc9018452, (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path) with the ordered scan stated explicitly. The same encoding works. Stop at the end of the block reaching $t$, so there are $j$ distinct queries. Set each queried variable to satisfy its first block. Record the $q$ test answers on an extension, the counts of query blocks per test and the ordered positions, ends and path values within blocks. There are at most $`4^q(8w)^j`$ records. At a nonempty block every earlier term was already falsified by originally fixed bits or restored path values. Thus the first fully satisfied term identifies that block in the image. Restore its path values and continue, skipping tests with zero query blocks. Unsetting the recorded variables recovers the original mask. Each changed position costs a mass ratio at most $`16\theta`$. In particular (1) does not require a shortcut past a pending term to a later satisfied one.

There are at most $`(D+q)2^D`$ visits over the ordinary tree, since each branch uses at most $D$ nonempty query blocks and at most $q$ visits returning true without queries. For any fixed $`\xi\gt0`$ we may choose $c$ small enough to make

```math
\mathbb E[(D+q)2^D]\le N^\xi .
\qquad (2)
```

Indeed use the trivial bound through $`t_0=\lfloor(\xi/2)\log_2 N\rfloor`$ and (1) for each larger value. Writing $`u=128\theta w`$, the tail is at most $`4^q\sum_{j\gt t_0}(j+q)(2u)^j/(1-u)`$, which tends to zero for a sufficiently small fixed upper bound on $u$ since $`4^q\le N^{2C}`$. The same choice can ensure $`u\le1/32`$. In that case (1) also gives $`\mathbb E D=O(q)`$ for $`q\ge1`$ and a tail at most $`N^{-8}`$ above a suitable constant times $`\log N`$.

## First contact with the free graph

Now start with an ordinary partial assignment $`\rho`$ (stars on $M$) and **also unset** all positions in $`E(S)`$. If the transcript can depend on a position of $`E(S)`$, some branch of the ordered tree has a first selected term touching that set. Earlier selected terms on this branch are disjoint from it. Choose one such first contact deterministically. Let $A$ be the set of all $a$ edges in its intersection, $`1\le a\le w`$.

Form an ordinary image restriction $`\rho'`$ from the **original** $`\rho`$ by fixing exactly $A$ to satisfy the literals there, including those already satisfied. All other original coordinates are retained. Record a visit in the tree for $`\rho'`$ and the set of $a$ positions in its term.

**Why the visit exists.** Prior to the contact, each rejected term had a falsifying bit outside $`E(S)`$, since the internal bits were unassigned and never queried. Earlier selected terms are disjoint from the internal bits, so the same query blocks, values and test answers can be followed in the image. In the contact test the same argument preserves every preceding rejection. The selected term remains nonfalsified. It is visited even when it is now fully satisfied. This last case explains why the order convention matters. The visit can be identified by the query path to it and its location on the path, counting a shared visit just once.

**Accounting.** At fixed image, visit and marked term positions the actual edge set $A$ is determined. A source must agree with the image off $A$. Summing over **all** its possible original values including stars on $A$ costs at most $`16^a`$ times the image mass, because each prescribed satisfying constant has probability at least $`1/16`$. Also $S$ must contain every endpoint of $A$. The original $S$ law is independent of the partial assignment. We may therefore sum over possible $S$ at this record at cost at most $`(v/B)^{r(a)}`$, where $r(a)$ is the least integer $r$ with $`\binom r2\ge a`$. This uses a sum over the preimages of the record, without assuming independence of the actual selected term and the plant.

By (2) the failure bound per short transcript is at most

```math
N^\xi\sum_{a=1}^{w}\binom wa 16^a(v/B)^{r(a)}
=O\left(N^\xi w(v/B)^2\right).
\qquad (3)
```

For $`a\ge2`$, $`r(a)-2\ge\sqrt a/2`$ by the pair count. After removing $`(v/B)^2`$ the log of each such summand is at most $`a\log(16w)-(\sqrt a/2)\log(B/v)`$, uniformly at most $`-\Omega(\sqrt a\log V)`$ since $`w=O(\log V)`$. Taking $`\xi=\delta/4`$ and union bounding over the designated transcripts gives $`O(N^{-\delta+\xi+\beta}\log N)+N^{-8}=o(1)`$. This proves the statement.

## Checks

Run from the ticket directory. The sibling Mathlib checkout is pinned at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3 -B mask.py
sourceFile="$PWD/Mask.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```

[The finite replay](mask.py) uses all three-state masks on six edge positions, all two- and three-vertex plants on four vertices, and twenty seeded two-test trees. In 145,800 cases it checks 103,662 first contacts, 20,196 with multiple planted edges in the term and 43,743 at the second test. [Mask.lean](Mask.lean) checks stability of the first open term under refinement and finite summation by record. Its two reports use at most `propext`, `Classical.choice` and `Quot.sound`. The branch replay argument, estimates and asymptotics remain hand proofs.
