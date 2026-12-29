# The optimal excess at two banks is logarithmic

**Candidate for [lift and sharing](../../../../../../OBLIGATIONS.md).** At power-of-two lengths and $`g=2`$, [one shared controller](markers.md) attains $`d+O(\log d)`$ witnessed Boolean calls. The [previous lower bound](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md) gives $`d+\Omega(\log d)`$ for every redesign. Thus the additive order is determined. The leading constant of the logarithmic term remains open.

## What changed

The common colour is supplied on the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) or [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md). A correct answer requires a full-name hit on every agreeing print and every legal total rule. Fresh labels can have different witnesses. A repeated function must agree. There are $`L=n^2`$ ideal trials including outputs. The private dimension per role is $`a=n`$ or $`a=n-1`$, respectively, and $`d=a-\lfloor\log_2 L\rfloor`$.

| Construction | Available print positions | Maximum reads per execution | Witnessed calls sufficient |
| --- | --- | --- | --- |
| [Three banks](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/adaptive.md) | $`3\ell(d-1)`$ | $`\ell(d-1)`$ | $`d+12`$ |
| [Transfer per block](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/banks.md#transferring-the-implication) | $`2\ell(d-1)`$ | $`\ell(d-1)`$ | $`d+O(\sqrt d)`$ |
| [Delayed checks](markers.md#three-rounds-of-delay-suffice) | $`2\ell(d-1)`$ | $`\ell(d-1)`$ | $`d+O(\log d)`$ |

I had worked on all eight preceding selector questions. Before comparisons I predicted superlogarithmic excess from several reversals on one history. I first tested whether the two possible assignments of the preceding reversal to different helpers would preserve large enough sets for another. The test below breaks that reasoning. The matching construction then disproves the prediction.

The earlier transfer strategy paid for a check after every block. Longer blocks increased possible losses on a failed check. Here the ordinary data bits carry the check. On a tentative first-role word the label reconstructs which helper pairs have been ruled out by earlier replies. It sends a reserved all-ones block at those pairs. If the controller sees that block it can delete a pair permanently, even if the block was assembled from several witnesses. Suppressing every signal propagates the exclusions along disjoint pairs. Three quiet rounds suffice to certify an earlier round unless the true pair is isolated. The controller can afford a separate list for that case.

The [physical layout](markers.md#one-acyclic-implementation) charges preparation, prior reply dependencies, every label's private reconstruction, both input wires of each selector, and all decoding. At vertex width $m$ it uses $`G=O(d^3+dm+d\ell+Lm)`$ gates and pins outside the specified primitives, with $`O(G\log(N+G))`$ indexed bits for print length $`N=2m(2\lceil\log_2 m\rceil+4)`$. The per-path bound assumes selected reads. The full physical union is charged across paths. The procedure is deterministic and its upper proof even tolerates repeats with changing replies.

## Why joint reversals need not iterate

In the [earlier count](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#count-paths-with-one-changed-reply) the baseline uses the first role $A$ throughout. The two helpers are independent conditional on the first word and direct reads because the replies on that path impose no tests on the helpers. A slot is eligible for the count if **both** helpers can independently witness the opposite reply. That allows either helper to be replaced after the path is known.

Here is a test using no direct reads. Draw the private words $U,V$ in the other two roles independently and uniformly. Fix sets $S,T$ by requiring $k$ specified independent digits to be zero, with $`1\le k\lt a`$. Each has density $`z=2^{-k}`$. Use the following functions, with a different $`v_j\notin T`$ for each $`j\ge2`$.

| Function | First role | Second role | Third role |
| --- | --- | --- | --- |
| $`f_1`$ | $0$ | $`[U\in S]`$ | $`[V\in T]`$ |
| $`f_j`$, $`j\ge2`$ | $0$ | $`[U\notin S]`$ | $`[V\notin T\cup\{v_j\}]`$ |

All functions are distinct. Use a legal rule giving one at the first function whenever possible, and zero on later fresh functions, replaying repeats. The first reply is one on the event

```math
H=\{U\in S\}\cup\{V\in T\},\qquad \Pr(H)=2z-z^2 .
```

Each helper still has its full projection under $H$. But conditional on $H$, their respective probabilities of opposing zero at any later displayed function are

```math
\frac{1-z}{2-z},\qquad
\frac{1-z-2^{-a}}{2-z},
\qquad
\Pr(\text{both oppose zero}\mid H)=0 .
```

The unconditional joint probability was $`(1-z)(1-z-2^{-a})`$. Conditioning instead on **both** helpers witnessing the first reversal leaves the product $`S\times T`$, with only $`2^{a-k}`$ words per side. Now neither helper can oppose zero in any subsequent displayed slot. Choosing $`k=a-1`$ leaves two words on each side. Both versions prevent multiplying the earlier per-interval estimates. This example tests the conditional inference in isolation. The upper bound settles the full worst-case question.

## Scope of the implication

Providing a verified endpoint name already gives a hit. Hiding the witnesses loses uniqueness of the name even if the common bit is forced. In this experiment the bit alone is supplied. If it were unknown, a single witnessed first-bit question would recover it. Without witnessed questions or trials, the corresponding ordinary bit costs are $\ell$ and $`n\ell`$ as in the [compact and clock controls](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/evidence.md#resource-and-promise-controls). An unrestricted separator can report either bit on mixed instances. There is no demonstrated conversion from such a separator into a full-name selector preserving both access caps and the call budget. The matching order here concerns a structural experiment on the two synthetic families.

## Prior work and coverage

* [Chung, Graham and Leighton, pp. 2–3](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=2) use disjoint possibilities in the guessing-secrets game. [Micciancio and Segerlind, Section 4, Proposition 7](https://www.ias.edu/sites/default/files/math/csdm/03-04/dmicciancio_using_hypergraph_homomorphisms.pdf#page=6) query an edge to remove it or edges disjoint from it. The underlying deletion alternatives have that precedent. Here they are first applied privately for each hypothetical word and then made observable with bounded delay.
* [Ahlswede, Deppe and Lebedev, Section 2.2, pp. 8–9, Theorem 2](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/181.pdf#page=8) and [Deppe, Maringer and Lebedev, Section III, Theorem 6](https://arxiv.org/pdf/2007.10265#page=3) use a reserved string to signal deletion in a channel with feedback. This is a close precedent for excluding a marker from the data. Those rate statements charge channel errors. Here there can be arbitrarily many disagreements. The charge is to a permanent **public cell deletion**, and the distance bound proves why suppressed signals cannot hide an error indefinitely on an active pair.
* The lower input is the [finite single-change bound](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#count-paths-with-one-changed-reply) together with its [role estimate](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#arbitrary-layouts). See the [previous comparison](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/evidence.md#relation-to-prior-work) for one-lie volume, list decoding and the feedback converse.

Priority remains open. I checked the historical and program search results, the academic graph and primary statements for feedback markers, constrained blocks, the rubber method, guessing secrets, repeated reversals and changing witnesses. The historical graph reported staleness. Local coverage includes arXiv through 25 December 2026, partial Crossref links from July 2026 and S2AG computer science from 10 November 2026 with citing years from 2020 and abstracts from 2018. The 2020 preprint and conference DOI led to the same two citing and eleven reference entries. The 2006 ISIT DOI returned 19 citing and zero reference entries. The 2001 guessing-secrets DOI returned two citing and zero reference entries. Title searches did not resolve a separate arXiv edition of the original feedback paper or the hypergraph manuscript. The 25-page author version was used for the original marker comparison. Equivalence of other editions, older citations and alternate terminology remain coverage gaps.

## Reproduction and limitations

Run from the checkout root with the pinned Lean 4.19.0 toolchain.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Rounds.lean")
python3 -B -Werror "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
```

* [Rounds.lean](Rounds.lean) proves the distance bound, survival of the true cell on legal replies, exclusion on a public marker, and correctness of a round given three subsequent quiet rounds and survival. The four printed theorems use `propext`, `Classical.choice` and `Quot.sound`. The formal round uses a layout covering every active cell, code blocks containing a zero, and the specified private update. The implementation restricts stored exclusions to active cells, which suffices since only those cells can be anchors and all live neighbors are active.
* [replay.py](replay.py) checks all 65,535 nonempty grids, including 63,031 wide ones. It checks 81,408 legal local block cases, every payload up to fourteen bits and 402 instances of the conditioning count. It simulates 8,192 schedules with rules determined by the three current function values, a consistent subclass. Another 1,280 schedules allow fresh random choices on every bit including repeats. These simulations use private words and prefix coverage directly, with no physical gate synthesis.
* Two deliberately adverse tests use the enlarged changing-reply convention. In four schedules the true cell is $`(0,0)`$ and the surviving set is $`\{(0,0),(0,1),(0,2),(1,0),(2,1)\}`$. A discrepancy in the last data round excludes $`(0,1)`$. It reaches $`(1,0)`$ next and then $`(2,1)`$. Only the third following round forces a marker there. In eight more schedules the true cell is isolated, the decoded first word is deliberately wrong and the backup list covers the truth.
* The encoding and listing counts, global controller invariant, circuit accounting, lower-bound application and asymptotic conclusion are hand deductions. These are author checks. Independent review is open.

**Next decision.** For $`2\le g=o(d)`$ with $`2\ell(d+1-g)`$ available positions, can the excess be made $`O(g+\log d)`$? Directly restarting a logarithmic check after each of $`O(g)`$ deletions would multiply the two terms. A transfer to the [larger-prefix grouping](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/refinement.md) would have to keep accepted data valid through regrouping and price those restarts.
