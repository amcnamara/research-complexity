# Two forbidden predecessors and two forbidden successors

**PREFIX · candidate for circuit.** The disjoint interval score still determines the loss up to absolute factors. Let $E$ be the prescribed missing direct NOT paths in one order. Both its indegree and outdegree are at most two. In a lexicographically ordered word list every drop between any two words must have an earlier gain on an allowed path. Write $N$ for the maximum length at $k$ positions and $`e_I`$ for the number of missing arcs internal to $I$. Then

```math
 \lambda=k-\log_2N,\qquad
 F=\max_{\text{disjoint } I}\sum_I\log_2(1+e_I),\qquad
                     F/30\le\lambda\le96F .
```

[The proof](proof.md) gives two counterexamples to checking edge layers separately. In one, **both original matching colors agree** on a forbidden pair. Instead, color the sources so two potential gains forbidden at the same drop receive distinct colors. Protect each source only up to its earliest forbidden receiver. Four masked matching checks on the same word suffice because the earlier matching construction excludes a sole gain even if its own receiver never drops. This is a structural list result with no lower-bound premises.

## What loss can change the saving?

On the [fixed ordered split host](../../../../SPRINT.md#one-fixed-comparison), let $P=16v$, $`\ell=\log_2P`$ and $`L=\log_2\ell`$. Keep the singleton charge, zero error on both full closures and the physical gate accounting. For $n$ prescribed endpoints in relative order with $`0\le n\le P/2`$ the [physical consequence](decision.md) is

```math
  K_b(E;P)=\max\{n,\ell-L+\lambda\}+O_b(1)
```

at the literal $`P^8`$ and every fixed $`b\gt15/4`$, on all sufficiently large orders. Every other forward pair can be witnessed on one raw chain. The lower side retains induced packing, full fixed-alphabet Index lifting and connected rational Tseitin degree. The upper uses none of those inputs.

* If $F=o(L)$, then $`n\le2|E|\lt 2^{F+1}=\ell^{o(1)}`$, so position count cannot force the midpoint either. There is a full separator at $`\ell-L+o(L)`$ NOTs even with exactly these omissions. The restricted **penalty** over the unrestricted endpoint diverges precisely when $F$ diverges, and has order $F$ in that regime. One long cyclic block with $`r=\lfloor 2^{\sqrt L}\rfloor`$ sources and $r$ receivers as in [the first test](proof.md#why-separate-edge-tests-fail) gives penalty $`\Theta(\sqrt L)`$.
* Each fixed positive degree gives $`F\le30s+O_b(1)`$ for every such set of unhit pairs on the **same extracted residual chain** when $`k\le\ell-L+s`$. Here $`m=\Theta_b(P/\ell)`$, $j=k$, $`\alpha=1`$, $`W\le2^{-F/30}`$ with zero conditioning cost. In particular $`F\ge15L`$ forces the lower midpoint and $`F\ge30L`$ forces $`\ell-O_b(1)`$, with smaller diverging gains for every diverging $F$. These are sufficient thresholds.
* A family with exact constants uses $t$ consecutive disjoint triples, omitting all three forward arcs of each triple. Then $F=2t$. Taking triples attains this and splitting any interval at triple boundaries can only increase the product. Within one triple the only legal lists are inclusion chains, of length at most four. Conditioning on preceding blocks gives at most $`4^t`$ words on the endpoints. The Cartesian product of chains of length four is legal since any gain in an earlier block is allowed at all later blocks. Thus $`\lambda=t`$. With $`t=\lfloor L/2\rfloor`$ or $`t=\lfloor L\rfloor`$ the restricted optimum attains the midpoint or $`\ell+O_b(1)`$ respectively. Taking $`t=\lfloor L-\sqrt L\rfloor`$ leaves a smaller unbounded saving of $`\sqrt L+O_b(1)`$ at the same degree.
* The unrestricted full binary selector escapes all positive direct omission requirements, with $`\ell-L+O_b(1)`$ NOTs. There is no universal lower midpoint at eight even along a subsequence. A restriction present only on a subsequence yields only that restricted conclusion there. The possible extension to $`b\gt3`$ in [the application](decision.md#full-separator-and-prices) uses an additional unreviewed span proposal. No further degree conclusion is needed here.

## Dependencies and literature

The antecedents are the [prescribed matching theorem](../l3-prescribed-loss/integer.md) at `b22fa6a6993fef673f17360684cd4ac3f332fa49`, [its physical application](../l3-prescribed-loss/application.md) at `75d865c44b96e2e608046921faf798bffad78fe4` and the [hour-eight graph interface](../../reports/2026-12-29-073129-hour-eight.md#new-supervisor-deduction-for-circuit-reuse-and-compare) at `44723d65cd9cb9815afb3f1f991731e3470677bf`. The cost at degrees above $15/4$ uses [the reviewed positive test](../l3-review-sharing/review.md) at `32caac989876363cf7284d1ffa17d79a2432ab55`. The masked first-gain proof, the counterexamples, the extension of the [simultaneous witness](../l3-prescribed-loss/witness.md) to overlapping endpoints and the resulting specialization are deductions here.

I searched the program index and cumulative history for missing predecessors, ordered matchings, two gains and omitted arcs. The latter retrieved the [previous omission tests](../l3-omitted-arcs/evidence.md) and unrelated uses of arcs. The cumulative index flagged stale local data and DOI vectors. Academic title queries included strong coloring of hypergraphs and inversion complexity. Two relevant comparisons are as follows.

* [Agnarsson and Halldórsson, Strong Colorings of Hypergraphs, introduction](https://math.gmu.edu/~geir/33510248.pdf#page=1) describes the classical requirement that vertices sharing a hyperedge have distinct colors. Here the hyperedges are the sets of forbidden predecessors and additional pairs joining each source to its earliest receiver. The four-color greedy step is elementary. The list guarantee uses the specific masked matching argument.
* [Gunby, He, Narayanan and Spiro, Antichain Codes, Theorem 1.1](https://arxiv.org/pdf/2212.08406#page=2) assumes both an antichain and a Hamming distance bound. Even the optimal list on a complete missing triple is a chain, with adjacent words at distance one.

For `10.1007/978-3-540-31833-0_21` the offline graph showed zero outgoing and eight incoming S2 entries, with no preprint identifier in that result. For `2212.08406` and `10.1112/blms.12909` it linked one outgoing S2 entry, zero incoming S2 entries and one incoming Crossref link. Coverage is partial, with S2AG CS v2 of 10 November 2026 and citing years from 2020, arXiv snapshot 316 updated through 25 December and Crossref to arXiv from July 2026. Priority and other editions remain open.

## Reproducibility

Run from the checkout root with the adjacent mathlib build. The scripts use the [earlier packing implementation](../l3-prescribed-loss/packing.py) at `25a2a9f5b6e61e4f24f98fce80187b95a4efbbb6` and [physical selector replay](../l3-omitted-arcs/selector.py) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`.

```sh
set -e
s=programs/complexity-transfer/sprints/shared-negation
b=$s/runs/lift3-dec28
t=$b/tickets/l3-two-missing
python3 -B "$t/check.py"
python3 -B "$t/paths.py"
python3 -B "$t/verify.py"
python3 -B "$s/control.py"
python3 -B "$b/tickets/l3-packed-drops/check.py"
python3 -B "$b/reports/allowed_arcs.py"
python3 -B "$b/reports/stem.py"
python3 -B "$b/tickets/l3-review-width/verify.py"
python3 -B "$b/tickets/l3-review-sharing/verify.py"
node graph/github_math.cjs "$t"/*.md
```

**Formal boundary.** [Joint.lean](Joint.lean) proves `Graph.twoMissing` with no given coloring. Each outgoing set has at most two elements and is covered by the specified incoming sets of size at most two. For any positive integer prefix budget $V$ with $`V(a)(1+s_{[a,b)})\le V(b)`$, where $s$ counts starts whose earliest receiver is internal, it constructs a set $T$ with $`2^k\le V(k)^{96}|T|`$. Its `Protect` conclusion excludes a first gain with every gain before the receiver forbidden there, even without a drop. Take the maximum disjoint product through each prefix for $V$. Appending a block gives the hypothesis since $`s_I\le e_I`$. This interpretation, the greedy matching extraction for the lower inequality, and the physical consequences are written arguments. [verify.py](verify.py) checks this file and six matching dependencies including the matching lower theorem with trust zero, warnings fatal and 43 axiom reports using only subsets of `propext`, `Classical.choice` and `Quot.sound`.

**Computational boundary.** [check.py](check.py) gives the two counterexamples. On the small 12-position test all 64 joint classes of starts were singletons. The 32-position nested case instead checked 440,320 within-class comparisons. A 16-source cycle gave 98,304 comparisons including 32,768 with gains in multiple colors. Layout tests ran to 512 sources. [paths.py](paths.py) exhausted 5,288 ordered graphs through six positions, including 477 with a site of both degrees two, and checked 203,352 raw weights. At 32 positions with 100 rows, all 464 allowed pairs on the cycle and all 479 on the nested example had hits and exactly those direct paths. Through the padding flags these took 99,792 and 98,468 gates. The full host uses the reviewed receiver.

The descending sequence, packed drops, graph and stem controls passed. The two width review drivers matched 18 and 20 pinned hashes and checked 49 and 27 axiom reports respectively. These replays supply no independent verdict on this extension.

**Remaining decision.** The factor estimate does not give an additive approximation to $`\lambda`$. With only an indegree bound, one source can share receivers with arbitrarily many others and the four-color argument no longer follows. The present claim keeps both degree bounds.
