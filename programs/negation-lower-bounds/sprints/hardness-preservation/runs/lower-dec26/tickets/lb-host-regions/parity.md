# Dense parity constraints can be added to the regional tests

**HOST · family · combined lower bound.** Keep [the seed, strip and promises](reserve.md#target-and-model) and the same partition rules. Allow a polynomial OR. Each term can conjoin both kinds of conditions below in any number.

* A CNF with arbitrary one-region atoms, allowing many regions per clause.
* Arbitrary Boolean constraints on at most $`w=\lfloor\sqrt{\log_2\log_2 m}/8\rfloor`$ parities each, with no region restriction at all. Each constraint may use its own forms, overlapping freely. A signed literal uses one parity.

**Claim.** The [degree conclusion on the true alternatives](probes.md#consequences-for-the-region-graph) still holds for the first kind alone, ignoring the second kind entirely when drawing edges. In particular an OR of terms using only the second kind fails, even with unlimited joint rank and arbitrarily long parity supports. The OR also fails when combining the second kind with a first part of maximum region degree $`o(\log m)`$, including unrestricted conjunctions of predicates each confined to a region. The result covers every fixed parity width eventually. It does not cover every polynomial-width OR of parities inside a clause.

A parity of a subset of a single region is an allowed test of its count in [the source model](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data), since a region has fewer than $m$ positions. For example, a mixed clause of $w$ signed parity atoms from different regions gives just one constraint of the second kind. More generally any clause depending on a span of at most $w$ parity rows fits this part. We allow even the stronger arbitrary-parity model for the obstruction. The original polynomial description price counts all data and occurrences, including signed literals.

## Resolve dependent forms or expose many independent blocks

Use $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$ and $`h_0=64^{-w}`$ as in [the pattern bound](blocks.md). We work at sufficiently large lengths with $`w\ge1`$. For each term construct a tree depending only on the second kind. At a node, the answers to some independent parity rows have been fixed. On this affine subspace, write each remaining constraint in terms of a basis of its rows modulo the fixed rows, adjusting the answer table by the fixed responses. Discard constant-true constraints. Stop with rejection for a constant-false one, and with success when no constraint remains.

At stage $i$ starting at zero set

```math
 s_i=\left\lceil L\lambda^{1/8} 2^{(10w+10)i}\right\rceil .
```

Greedily take constraints whose residual bases together remain independent modulo the fixed rows. Each brings a nonempty block of at most $w$ rows.

1. If we reach $`s_i`$ constraints, stop at this node. For each chosen block record one forbidden answer pattern. An input reaching the node and passing the term must avoid every recorded pattern. Regard the chosen rows as actual forms on the whole input, incorporating any fixed offsets in the patterns. They are linearly independent even without taking the quotient.
2. Otherwise take a maximal such collection and query **all** its residual basis rows. Branch on their joint answer. In each branch the selected constraints are fixed. Every unselected constraint has lost at least one dimension by maximality, since its residual span met the selected span nontrivially.

Thus there are at most $w$ stages. Per path before stage $i$ the number of queried rows is bounded by $`Q_i=w\sum_{j\lt i}s_j`$. In particular, uniformly for $`0\le i\lt w`$,

```math
 Q_i=o(h_0s_i),\qquad L=o(h_0s_0),\qquad
 Q_w\le L\lambda^{2/5}=o(c)
 \qquad (1)
```

eventually. The first follows by summing the geometric progression, with ratio bounded after division by $`h_0`$ by $`O(w2^{-4w-10})`$. For the last one, the exponent of $`\lambda`$ in the upper bound for $`Q_w/L`$ is at most $`1/8+10/64+o(1)`$ since $`w^2\le\nu/64`$.

## Use the common draw

Take the draw in [the prediction proof](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions), with $K$ fixed by the same rule of $`P,S`$ as in [the pattern estimate](blocks.md#the-exact-draw-and-the-needed-estimate). At stage $i$ there are at most $`2^{Q_i}`$ nodes per term. At each node stopped by step 1 the recorded system has $`s_i`$ blocks and at most $`ws_i\le Q_w`$ rows, so the estimate applies. Use it **without** conditioning on reaching that node. Even after conditioning on the exact background size, the total probability that any of these systems avoids all its patterns is at most

```math
 (m+1)n^A\sum_{i=0}^{w-1}2^{Q_i}\exp(-h_0s_i/2)
 =2^{-\omega(L)}
```

for any fixed polynomial exponent $A$. Thus except on this event, any term accepting the chosen word must end at success after at most $`Q_w`$ queries. There is no claim that a typical word of the ambient slice has these properties conditional on being pivotal.

For each success path add to the prediction rules for its term, cut $U$, helper set $E$ and size $t$ the following extra advice and test. Guess the contributions from $U$ to the queried rows. Require those inside parities when selecting an option $Z$, along with all the shortened clauses of the first kind. Do not test the path outside $U$. For an accepting input and the **correct** path and advice, agreement inside and no change outside ensure exactly the same path, hence passage of every constraint of the second kind. This argument uses entries in the proof's menu. No extra signals are supplied to a circuit.

There are at most $`2^{2Q_w}`$ choices of path and advice per term. Including all $`U,E,t`$ and terms gives $`2^{o(c)}`$ rules by (1). Thus the probability of any successful prediction or any small-set failure is $`2^{-\Omega(c)}`$ by [the adaptive estimate](probes.md#proof-by-counting-paths). Finally the event of a valid image, good pool and $`W\cap P\subseteq B`$ there has probability at least

```math
 (1-o(1))\exp(-O(km^{-1/8}))=2^{-o(L)}.
```

It exceeds the sum of the two failure bounds. Choose a single draw on it avoiding both failures. For any accepting term and any $`U,E`$ in the given ranges, if every shortened clause passed, the advice rule would have at least the true option. Every different option would preserve the entire term on a required loser. Hence the rule would recover $`T=K\cap U`$ exactly, which the draw precludes. This proves the necessary condition on true alternatives, so the graph argument applies unchanged.

## Comparison

The [regional parity control](https://github.com/amcnamara/research-complexity/blob/81bfefb71cae060b8249c8c870de9579cd5cc3d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/result.md#a-control-on-extending-the-restriction-estimate) keeps full live degree on every eligible restriction. Here the query tree leaves the original parity rows intact and can even query a row of full support. The [earlier small-support result](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/clauses.md) permits unlimited parity width within a clause on much smaller supports. The new test permits unlimited support with a width bound. The [third-partition example](https://github.com/amcnamara/research-complexity/blob/3f00a7db6435793da7314d962ae85920e2b718ec/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/third-partition.md) concerns preservation of **all exact counts** by short exchanges. A residue set encoding an exact count need not have small parity width. Neither the independent block calculation nor the prediction step uses a sequence of fresh exchanges.

[Lower Bounds Beyond DNF of Parities, ITCS 2026, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.112/LIPIcs.ITCS.2026.112.html) concerns the characteristic function of the middle slice with a full-rank affine transformation per CNF. Here the target is partial on one slice. Different constraints of the **same** term may use unrelated transformations with arbitrary dependencies. The width reduction, [biased pattern estimate and finite checks](blocks.md#checks), and the same-draw application to the two promises supply the bound here. This tree argument and asymptotics are hand proofs. No independent verdict or priority claim.

Run `python3 -B parity.py` here. [The finite test](parity.py) checks 320 systems of seven input bits at three stopping thresholds, with varying widths, truth tables and dependent parities. It compares 122,880 evaluations with the original constraints, checks rank loss at each of 1,729 branching nodes and verifies the forbidden-pattern necessity at 234 early stops. At such stops the script uses direct evaluation for the comparison. The proof bounds those stops by probability.
