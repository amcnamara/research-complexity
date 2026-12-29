# How far does the older certificate argument reach?

[At issue in the assigned comparison](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md) · [Two premise tests](controls.md) · [Lean](Overlap.lean) · [Finite checks](glue.py)

**Intermediate implication.** It would suffice for a qualitative obstruction if every mixed graph with exactly seven other endpoints forbade simultaneous acceptance of opposite colours. Exact-three correctness places no such restriction. This test isolates how far one can weaken a global restriction on the number of witnesses by using compatibility of certificates. It assumes no coverage on one-path graphs and gives a square-root scale.

This is a deduction for this comparison. The counting step uses the conflict between certificates in [Drucker, §2.3, Theorem 4 and its proof](https://arxiv.org/pdf/0808.2662v3#page=9) and the honest history condition in the [earlier verifier argument](https://github.com/amcnamara/research-complexity/blob/4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2/branches/first-read-colors-for-adaptive-verifier-witnesses.md). Neither source states the graph completion below.

## Statement

Use $`M=2^k`$ vertices, with two equal colour classes given by the first bit. A normalized graph has reciprocal nonself edges, self proposals at missing ports and a genuine blue source zero. Count endpoints other than zero. One row returns both proposals. A certificate is a partial table of rows with a declared colour. For each normalized graph with exactly three endpoints of one colour suppose we have at least one certificate of that colour obtained by restricting that graph to at most $d$ rows. Use only certificates obtained on those promised graphs.

Put $`w=3(d+1)`$. If

```math
w(w+1)\le M/2-5 ,
```

then some normalized **mixed** graph with exactly seven endpoints besides zero extends both a red and a blue certificate.

For deterministic tests of names, take the observed rows of accepting runs, including input-dependent setup, all verification and colour decoding. Agreement on the rows reproduces each adaptive run by induction. A single name has a deterministic label on acceptance, so the two accepted names on this mixed graph must differ. Thus excluding opposite labels there forces $`d=\Omega(\sqrt M)`$, even allowing multiple names of one colour. The premise concerns acceptance on this extra domain. A reduction with a promise on its input may behave freely there.

## Find two compatible observations

Take promised graphs starting with $`0\to1`$. For each certificate pin its original rows and row zero. Enlarge it for comparison by including also the rows of both neighbours named by **each pinned row**. Record these rows from the same promised graph. The size is at most $w$. There is no further recursion. Only the pins must be preserved in the final graph.

Consider an evolving partial table. Start the path $`0\to1`$ with its tip unread. A fresh request for the tip extends the path to a fresh unused vertex and reports the two incident path proposals at the old tip. A fresh request outside the path gives two self proposals. Zero always has its prescribed row. Repeated requests keep their replies. Every vertex used so far belongs to the requested set, zero or the current unread tip.

After $`j\le M/2-5`$ distinct requests at least $`M/2-j-2\ge3`$ unused vertices of **each** colour remain. To complete to a promised graph of either colour, extend the tip to one fresh vertex of that colour, stop there and add a detached arrow between two other fresh vertices of the same colour. Give all missing proposals the self value. This preserves the whole partial table.

Take $`w+1`$ successive red completions, choosing an enlarged certificate on each. After each choice request every row of that enlargement from the evolving table. The certificate itself comes from the completion **before** these requests. The number of distinct requests stays at most $`w(w+1)`$. Take a final blue completion with an enlarged blue certificate.

If each red enlargement disagreed with the blue one on a common row, that row would have to be fresh in its red round. All older requested rows agree with the final completion. This would require $`w+1`$ distinct rows of the blue enlargement. Therefore some red and blue enlargements agree wherever both are defined.

## Complete the pins, then count the ends

Take all nonself arrows incident to a pin in the corresponding graph, dropping duplicates. Their union has at most one incoming and one outgoing arrow at every vertex. A conflict over a port would give two different values for the row of that vertex, which occurs in both enlargements. Likewise an added arrow cannot fill a port that is pinned as missing. Hence the union with self defaults already respects the original pins, including the strict source.

Let $`a,b`$ count sources and sinks **at pinned vertices**, including zero. Each graph supplied zero, at most one other source and at most two sinks among its pins. Consequently $`1\le a\le3`$ and $`0\le b\le4`$. If $`x,y`$ count sources and sinks outside the pins, then $`a+x=b+y`$ by degree balance. Add an arrow from each unpinned sink to a distinct unpinned source until one side runs out. The two sets are disjoint and each such arrow uses only free ports. The remaining counts on both sides equal $`t=\max(a,b)`$.

Add $`4-t`$ disjoint arrows, each from a fresh blue vertex to a fresh red one. There are at least $`M/2-2w\ge3`$ free vertices of each colour outside both enlargements. If no padding was needed then $`b=4`$ and the two pinned sink pairs already supply both colours. In all cases the resulting graph is mixed and has four sources including zero and four sinks. It preserves the pinned rows of both certificates.

## Why seven appears

Take names to be unordered pairs of distinct nonzero sinks with equal first bit, checked in two rows on normalized graphs. Report that bit. On every promised triple exactly one name accepts. To have names of opposite colours requires four sinks, hence at least seven other endpoints. This makes seven necessary for this particular conclusion about **opposite** labels under the stated hypotheses. It gives no optimality claim for uniqueness alone or for the query exponent. The pair test has no accepting name on a one-sink control. The assigned candidate uses coverage there and needs no upper bound on mixed graphs.

## Verification boundary

[Overlap.lean](Overlap.lean) proves compatibility for histories longer than the last row list given agreement on old addresses. It also checks the endpoint arithmetic. Both declarations report `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. Construction of the history, consistency of ports, padding and the argument about opposite labels are by hand.

[glue.py](glue.py) tests two explicit 32-vertex graphs using the row conventions in [interfaces.py](interfaces.py). It varies the pins over every subset of the nonzero active vertices plus one inactive vertex on each side, keeping zero pinned. Of 65,536 pairs, 7,104 agree on the enlarged intersections. All complete as claimed, covering all 15 possible pairs $`(a,b)`$. Enlargement rejects 20,544 further pairs that pass the comparison on pins alone. For example, rows $6$ and $19$ can both demand predecessor $2$ with different required successors there. The test concerns completion of compatible pins. These small dimensions do not meet the asymptotic width inequality.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution
python3 -B "$d/glue.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
```
