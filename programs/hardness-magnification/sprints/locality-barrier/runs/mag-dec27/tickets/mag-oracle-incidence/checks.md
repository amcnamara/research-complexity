# Incidence tradeoff, dependencies and tests

**Locality candidate.** Use exact MCSP at $`s=n^2`$ with paid De Morgan witnesses, $`N=2^n`$, $`L=N/B`$ prefix blocks of power-of-two length $`B=\Theta(n^4\log n)`$, $`t=\lfloor n^2/32\rfloor`$, $`T=tL`$ and $`H=T\log_2(B/t)`$. Demand exact decision and fixed lists of actual local wires giving the projection index or absence in every block. With arbitrary binary ordinary gates, $`S\le 2N+o(N)`$ and total list width $`d=o(N)`$, **yes**, $`Q=o(H)`$ one-bit queries suffice. Maximum arity is $`O(B)`$, query nesting $`O(n/\log n)`$ and total query pins $`O(QB)`$. All estimates below count shared gates once.

## Findings by assumption

1. [Construction, (1)–(7)](incidence.md), `bc19100059a6b24fb5176e7b0ce732dbb5e0c7b1`. With $`\lceil B/D\rceil`$ incidence vertices per block for $`D\to\infty`$, $`D\le\sqrt n`$, the price is $`Q=O(T\log D)`$. The distant-pair bound covers every positive projection. A second ordinary map preserves its distinct incidence values, and the first merge takes order $`\sqrt n`$ blocks. Choose $`D=n^{o(1)}`$ diverging at any desired slow rate.
2. [Obstruction, (8)–(15)](trails.md), `7e6556bb9ced89eda5e9e6a24cc4de15a99db8f6`. If the ordinary information factors through a fixed incidence map with $`O(N/D)`$ vertices plus the actual answers, the matching lower bound is $`Q=\Omega(T\log D)`$ for the above range. A graph crossing the blocks is allowed. A dense collection of capped subsets or an encoding of colored Euler tours forces one large parity class. This bound needs only the sparse product inside the projections.
3. [Affine circuits, (16)–(18)](affine.md), `6c17e7567a0669f377b6354591e1d4d4e2b4e986`. At $`S\le2N+o(N)`$, arbitrary reuse and $`o(N)`$ non-affine ordinary gates still force $`Q/T\to\infty`$. The reduction uses a triangular change of variables with at most three raw effects per selected variable. The generalized incidence argument enforces overlapping block caps.
4. [Limited reuse, (19)–(20)](reuse.md), same revision. Under the hour-five definition of $E$, $`E=o(N)`$ forces $`Q/T\to\infty`$ at this ordinary size even for arbitrary binary functions. The construction has $`E=o(N)`$. For $`D=\lceil\log n\rceil`$ it gives $`Q=O(T\log\log n)`$ using XOR. The [supervisor's separate estimate (1)](../../reports/2026-12-27-082444-hour-05.md#what-reuse-costs-for-a-full-projection) at `e51036c7313338191ccf580de48195489f2ee0e5` gives $`Q\ge(1-o(1))Ls\log_2 s`$ for $`O(N)`$ paid De Morgan gates and $`E=o(N)`$ with the full projection requirement. The resulting basis comparison depends on that candidate and these hypotheses.

Thus $`Q=O(T)`$ is obstructed in the proposed incidence method. For an unrestricted binary implementation at the specified ordinary price, such a budget would require **both** a linear number of non-affine gates and a linear number of counted pins. Whether those two resources jointly suffice is a distinct next test. No bound here forces the projection information in a small decision circuit.

## Two details about the tradeoff

For $`\sqrt n\le D\le B`$, take $`\min(D/2,B/t)`$ as the degree parameter of (8) for $`L\lceil B/D\rceil`$ vertices. The logarithm is $`\Theta(\log n)`$, so $`Q=\Omega(H)`$. A matching order follows by including the incidence parities and asking for the full live projection code or failure as separate query bits. In this case the parities can be ignored by the decoder. The [MERGE projection tree](../mag-merge/decision.md#smaller-oracle-interface) supplies exact decision at the same order. Thus (1) and (8) give the order throughout the diverging range for this fixed incidence information model.

For comparison, impose the **extra** requirements that the first groups partition the blocks into sets of size at most $`O(D)`$ and that the complete projection index or failure for every group is obtained solely from the oracle answer string. This describes the direct full-index first merge before residue compression. There are $`\Omega(L/D)`$ groups. In each, choose a designated block and vary any word of weight $t$ there **repeated on every block of that group**. The group pattern is live by the repeating suffix witness. Different groups can be chosen independently on a full input, so their indices alone require $`\Omega((L/D)\log_2\binom Bt)=\Omega(H/D)`$ answer bits. The input need not itself be accepted. Taking the maximum with (8) and using the direct upper variant after (7) gives

```math
 Q=\Theta(T\log D+H/D),\qquad D\to\infty,\quad D\le\sqrt n .
 \qquad (21)
```

The best order in this direct variant is $`\Theta(T\log\log n)`$, attained at $`D=\lceil\log n\rceil`$. For $`D\le\sqrt{\log n}`$ the second term already exceeds this order, and for larger $D$ the first is at least a constant times it. The $`H/D`$ term is tied to the extra group requirements. It cannot be charged after the second map in (6) permits many more children.

## Reproduction

Run from the repository root.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-incidence
python3 -B "$ticket/checks.py"
python3 -B "$ticket/structure.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Incidence.lean")
node graph/github_math.cjs "$ticket"/*.md
```

[Probability, oracle and trail controls](checks.py) ran under Python 3.14.0.

* Exact finite distributions checked 77 even draw counts across two to eight bins. There were 159 integer parameter checks of the union-bound margins. Replaying the supervisor's complete graphs on five, seven and eight vertices at caps two, three and four gave respective maximum parity class sizes 4, 36 and 267. On a ten-cycle, the only nonempty even edge set is the full cycle. The two alternating dense patterns collide despite complete separation at every distance below ten. This is an adverse control for an argument using short differences alone.
* A fixed toy catalog of 42 positive tables included dense patterns and absent words sharing a parity class with a live word. Of 65,536 inputs, 55,536 failed at a leaf, 9,324 at the first join and 634 only at the root. All decisions and local data were exact. This test uses a finite catalog, with no evaluation of the actual MCSP predicate.
* A directed multigraph with parallel arcs and loops had 96 rooted Euler tours. With short pieces and overlapping group caps, 3,474 legal colored tuples used 792 different piece records. The largest allowed parity class had 45 members. The largest multiplicity with fixed record and color sets was eight. The test verified endpoints, both directions of reconstruction, order counts and the designated-endpoint estimate. These toy parameters exercise the identities independently of the asymptotic coloring bound.

[Structural controls](structure.py) tested 500 signed XOR DAGs with two formal sources. In 276 the finite choice of thresholds left selected variables. The checks included 168 repeated-successor instances, 201 private merges, 30 raw expressions with nonzero incoming corrections, 110 excess inputs in parity classes and 3,432 formal evaluations. On 250 formulas with one formal leaf the allocation and forcing tests gave 28,658 nonempty background cases with up to three simultaneous changes. All 196,040 comparisons preserved the required root. These are seeded tests of the reductions.

[Lean 4.19.0 with Std](Incidence.lean) checks parts of the lower bounds. `ColoredTrail.replay` recovers a list from a fixed piece schedule and the per-key exit queues. Keys can contain a vertex and color, and reversal exchanges exits and entrances. `telescopes` cancels internal endpoint parities. `OwnerChange.injective` and `transfer` prove the triangular injection and difference identity given a causal incoming map, with linearity and the common-pin recurrence for transfer. `LeafAssignment` proves the occurrence allocation with an arbitrary preferred side at every node, including distinctness when leaves are labeled by distinct occurrences. Printed axioms were as follows.

```text
ColoredTrail.replay         propext
ColoredTrail.telescopes     propext
OwnerChange.injective       propext, Quot.sound
OwnerChange.transfer        propext, Quot.sound
LeafAssignment.allocation   none
LeafAssignment.preference   propext
LeafAssignment.distinct     propext, Quot.sound
```

The random maps, asymptotic estimates, Euler counting and coloring, extraction of the affine topology, forcing argument, gate budgets and MCSP applications remain hand proofs. No independent verdict is claimed.

## Scope and sources

The supervisor supplied the random endpoint proposal, the initial complete-graph tests and the comparison at the hour-five pin count. The [SYNTH menu comparison](../mag-synth-switch/oracle.md) at `0cb90ec227992e1216126c6cfc5903a43d3a5377` counts all paid answers in its pure counting bound. [CHARGE](../mag-charge-monotone/oracle.md) at `585c9bfd025500feb349bab56011342729926efd` provided the affine hash background control. [The eligible source count](../mag-charge-semantic/cost.md) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19` is the predecessor of (17). The [independent review of that capped cut](../mag-check-cap/review.md) at `ea153363ac3a2d9434405ecfdfe2cf52a7269195` concerns a different statement.

[Chen et al., arXiv v1, Definition 62 and Proposition 63, last item](https://arxiv.org/pdf/1911.08297v1#page=51) give the query count, locality and path convention and the MCSP benchmark. We price the particular exact threshold, local outputs and total pins directly. [Zhang, December 20, 2026, v1](https://zenodo.org/records/25438060) uses vertex parities and further routing in Sections 5–6 and single-exit compression in Section 4. This is an external preprint, with no independent audit assumed here. [Li, October 25, 2026, Theorem 1](https://zenodo.org/records/24054918) gives a fiber-corrected counting comparison for truth-table quotients at different thresholds. Here the maximum class bound follows from a fixed incidence hypothesis and caps, and the inner threshold stays fixed. [The BEST theorem](https://darijgrinberg.gitlab.io/t/22s/lec16.pdf#page=9) supplies the classical last-exit comparison, with the needed lower estimate proved in the text.

Searches included sparse injection, vertex parities, even subgraphs, Eulerian tours and ordering multiplicity. The historical graph reported staleness. Academic lookup has partial CS coverage through November 10, 2026 and selected arXiv updates through December 25. Neither the index nor the paper comparisons establish priority.
