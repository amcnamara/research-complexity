# Balanced observations · evidence and scope

**Locality candidate.** The [branch proof](branches.md) establishes separation near a common literal on every attainable affine branch of the balanced exterior. It fixes exact paid De Morgan size $`s=n^2`$ throughout. The [joint cost](cost.md) uses a separate graph extraction result. The [oracle comparison](oracle.md) gives the failing pin inequality, a matched realization of the premise, and a decision redesign forcing $`B-1`$ raw observations per covered block for every partition of the specified type. There is no inference about minimum ordinary deciders without the interface premise.

## Testing the proposed random pairing

The [supervisor's pairing lemma and finite test](../../reports/2026-12-27-065444-pairs.md) at `94ad70ff028e66100b821b1f757b7ce66018f807` provide the frequent-color choice, complementary orientations and a constant probability bound. The [direct construction](branches.md#choose-and-transport-disjoint-pairs) instead separates the pivot prefixes by signatures, puts just the needed pairs in their blocks and uses a few fixed balancing edits. This preserves the full rank on every copy. The following calculation checks the proposed random alternative and gives the exact two-edge law.

On the suffix space $`\mathbb F_2^m`$, draw a uniform surjective linear map $H$ to $`\mathbb F_2^2`$. Set $`\delta=(0,1)`$. For each of the two possible first output bits choose an independent uniform translation from $`H^{-1}(\delta)`$. Each translation exchanges the two cells with that first bit. This gives a perfect matching. A single edge is hit with probability $`1/(B-1)`$ by symmetry. Let $`(u,v),(w,z)`$ be disjoint edges, and put

```math
 A=u+v,\quad D=w+z,\quad C=u+w,\quad
 \rho=(1-1/B)(1-2/B).
```

Here $`\rho`$ is the probability that two independent uniform binary rows have rank two. For the two prescribed edges the exact probability is

```math
 \Pr[\text{both edges}]=
 \begin{cases}
  1/(2B^2\rho)& A\ne D,\\[0pt]
  1/(2B\rho)& A=D .
 \end{cases}
 \qquad (14)
```

* If $`A\ne D`$, then $`A,D,C`$ are independent since $`C\in\{0,A,D,A+D\}`$ would identify two endpoints. Require $`HA=HD=\delta`$ and $`HC\notin\{0,\delta\}`$. These conditions are necessary since one translation cannot implement distinct differences. Under unconditional rows they have probability $`1/32`$ and imply rank two. The two translations then succeed with probability $`16/B^2`$. Divide by $`\rho`$ for conditioning.
* If $`A=D`$, the vectors $A$ and $C$ are independent. The event $`HA=\delta`$ with $`HC\notin\{0,\delta\}`$ has probability $`1/8`$, again with factor $`16/B^2`$. For $`HA=\delta`$ and $`HC\in\{0,\delta\}`$ the probability before restricting rank is also $`1/8`$. Subtract $`1/(2B)`$ for rank one, since the first row must vanish and the second take value one on $A$. In this case only one translation is needed, of probability $`4/B`$. The combined numerator is $`2/B^2+(1/8-1/(2B))4/B=1/(2B)`$.

For two fixed non-anchor endpoints of a basis in the same block, sum (14) over ordered distinct partners of the most frequent color. The events are disjoint. For $`B\ge8`$ this gives at least $`(B/4)(B/4-1)/(2B^2\rho)\ge 1/64`$. For two distinct pivot blocks a random prefix parity distinguishes them with probability one half. Choose two independent matchings by that parity. Conditional on distinguishing, each endpoint finds an anchor with probability at least one quarter independently. This gives at least $`1/32`$ overall. One pivot direction alone has probability at least one quarter.

Reserve coordinates keeping pivot blocks off the copy family as in the branch proof. The transported columns can vary with the copy. Linearity of expectation gives **one fixed choice** of the parity and matchings retaining rank on at least $`d/64`$ copies. Use only these labels in the walk graph. All $d$ blocks still have their representative-controlled patterns, so no circuit recognizing the retained list is needed. Off the family orient every matched pair by reading $X$ at the endpoint with second cell bit zero and complementing the value at the other endpoint. After choosing the maps, computing the parity, two linear maps, translated address and sign costs $`O(n+m)`$ gates. Every block remains balanced. Restricted to the retained labels, (4)–(6) apply with at least $`d/64`$ labels, changing the logarithm in (7) by at most $`6k`$. Choosing a fresh matching per step would not justify this transfer.

## Reproduction

Run from the repository root.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-balanced
python3 -B "$ticket/checks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Balanced.lean")
node graph/github_math.cjs "$ticket"/*.md
```

[Finite checks](checks.py) ran with Python 3.14.0. The toy sizes test combinatorial steps only. No MCSP oracle or inner circuit search is used.

* The random law test enumerated all full rank maps for $`B=4,8,16,32,64,128`$ and counted compatible translations for representatives of the single, parallel and nonparallel edge cases where possible. At $`B=128`$ the respective counts were 129024, 65536 and 512 out of 16386048. These match (14). This complements the supervisor's enumeration over every edge pair at the smaller sizes.
* For four colors the disjoint basis test covered all 35, 84 and 165 column multisets at lengths four, six and eight. It checked the most frequent anchor, orientation images and compensation against the full middle layer whenever a basis existed. At four the multiset of all distinct columns fails, with middle-layer counts $`(0,2,2,2)`$. This is also why the four-color sharpness example in (11) requires sufficiently large layers. All 6435 multisets of eight columns in $`\mathbb F_2^3`$ admitted a disjoint basis.
* On 100 seeded instances with $`h=6`$, $`B=8`$ and prefix integer 21, all pivot orientations were compared to the exact attainable image for each copy with the other parameters fixed. There were 160 rank-zero copies, 84 of rank one, 160 of rank two in one pivot block and 66 of rank two spanning two pivot blocks. All preserved the local test under a representative toggle. The walk transfer itself uses the [previous proof and formal coverage](../mag-oracle-two/checks.md) at `99bd581b7e04babdd915afc102d954994301ec46`.
* The two-bit rank example was checked on all strings of lengths four, eight, twelve and sixteen, including the small exception above. With three blocks of eight free coordinates on the middle product, 343000 inputs gave 41944 images. The largest fiber had size $`16=4^{3-1}`$.
* The guard test uses seven address bits and five free suffix coordinates. Across all 21 coordinate partitions, four prefixes each, five positive suffix literals and 496 omitted pairs, all 208320 comparisons preserved every block weight and gave identical guard outputs with substitution enabled. Negative literals are covered by complement symmetry. This tests the guard and raw observations, independently of the asymptotic inner witness budget.

[Lean](Balanced.lean) uses Std in Lean 4.19.0. The outcome list enumerates both orientations at every pair, with all other contributions fixed. `attainable` proves exactly the translate of the span of pair differences, `count` gives $`2^r`$ entries for $r$ pairs, and `once` proves absence of duplicates for independent differences. This is the conditional uniformity step in (4) once the transported basis is supplied. The printed axioms were

```text
BalancedPairs.span_add     Quot.sound
BalancedPairs.attainable   propext, Quot.sound
BalancedPairs.count        propext
BalancedPairs.once         propext, Quot.sound
```

The matching existence and transport, charged circuit counts, distribution, asymptotic endpoint argument, extraction, joint sharpness and oracle comparisons remain hand arguments here. This is a candidate handback without an independent verdict.

## Evidence boundaries and next test

The exterior observation in the [CHARGE formulation](../mag-charge-weight/balanced.md) at `7b2cbf9854271d1232fcd9d66137f87698d3d3b1` is constant on the balanced slice. Only the balanced fixing carries over directly. The [previous cheap distribution (12)](../mag-oracle-two/range.md#a-cheaper-distribution) uses the determinant isolation idea in [Forbes, Saptharishi and Shpilka, Lemma 3.10](https://www.cs.tau.ac.il/~shpilka/publications/ForbesSS13.pdf#page=16) and the hashing organization in [Fredman, Komlós and Szemerédi, Section 2](https://www.cs.princeton.edu/courses/archive/fall09/cos521/Handouts/storingasparse.pdf#page=2). It supplies the fixed-event probability and the gate cost as a joint claim. [Zhang v1, Section 4.4](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) enters via CHARGE's capped adaptation only. No review of that graph input alone would verify the affine transfer.

Index and literature searches compared balanced blocks, independent matchings, fixed-weight affine images and Boolean slices. The local historical index reported staleness, and the academic index has partial coverage. [Filmus, Kindler, Mossel and Wimmer, v3, Theorem 1.1](https://arxiv.org/pdf/1504.01689v3#page=3) compares distributions of bounded-degree harmonic polynomials under influence and variance hypotheses. Here the tests can be full-support binary parities and require exact image preservation. No transfer from that comparison is used. Priority remains open.

A distinct next test would allow one quadratic exterior observation on the balanced slice. The same conditional toggle is still reversible, but legal lists could impose quadratic equations on the starting vector. One would need either a sufficiently cheap distribution for these events or an explicit branch collision. This is separate from forcing the interface in a small ordinary decider.
