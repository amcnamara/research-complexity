# CHECK · Sharing the recovery circuit across incident edges

**Confirmed.** Under the stated hypotheses one nonconstant increasing bit $g$ works for every rejection law and every vertex of the given finite simple graph. All raw inputs are allowed, all three projection and joint distribution requirements hold, and the costs include both positive clips, the full threshold and the one-NOT source. With $`d=\max(1,\Delta)`$ and $`m\ge 1`$ the verified bounds are

```math
\begin{aligned}
p' &= 4ndp,\qquad N\le 4mdn^2(16n)^{256},\\[0pt]
s' &= O\left(md^2n^{260}+m^2+(m+\lvert E\rvert)(n+s)\right).
\end{aligned}
```

I reviewed [recovery (1)–(5)](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing/recovery.md) and [the lift (6)–(11)](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing/lift.md) in `sn-clip-sharing` at `9a473dee7954a9263874e9c820d1ab7fd8927bda` under **extract**. The [parent result](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/results/sn-clip-sharing.json) also reports applications. The present verdict is confined to the joint projections, full-cube construction and price. No hardness premise is needed for them.

## Prior exposure and method

The test and exposure froze at 01:26:40 UTC on 27 December 2026, before the deferred reading. I pinned the [supervisor's named revision](https://github.com/amcnamara/research-complexity/blob/187e62b3e06b6fd46639c2b27711f35a94c28863/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-011346-audit.md#L57) at 01:29:43. I had just checked the [earlier lift](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits) at `4180d63c4517f0407a120f424783fc4fdde81c8e`. I already knew the two-sign simulation, the uniform edge translations and the independence problem for messages derived directly from neighbors. Other prior CHECK tickets exposed me to projection and sharing arguments. A truncated log subject mentioned shared positive parity checks and a weight split. These facts limit independence. I did not recall a proof of the present statement.

I tested concentration away from the needed port, inconsistent and repeated reports, endpoint splits, degree dependence, threshold pricing and mutual independence with a biased common neighbor. I wrote [a second derivation](independent.md) and [Signs.lean](Signs.lean) before reading the pinned proof. They were published at `f3bf879104b403d665d03de4e3127f31b2e28a10`. The derivation uses eight distinct incidences at each variable and an erasure fraction $`1/128`$. The pin uses six choices with replacement and fraction $`1/256`$. Both use parity propagation. The second derivation uses shorter letters, enough slack to pay even for explicit pairs in the collision test. The pinned cost below is checked on its own terms.

## Independent audit of the pinned parameters

Set $`k=4nd`$. Each type has $`nk`$ cells and one message of $`k/2=2nd`$ bits. This order of operations matters. First concatenate all incident ports and then form a letter by reading a list of code positions. Thus the letter width depends on $n$ alone. Every set of $k$ live cells works simultaneously for every port.

1. For a set of $a$ variables with no check hit once, the $`6a`$ wires touch at most $`3a`$ checks. Enlarging this neighborhood to $`3a`$ is possible in the required range. The two binomial estimates in (3) give the base $`216e^4(a/k)^2\le 216e^4/256^2\lt1/3`$. The sum over positive $a$ is at most one half. Cancellation of repeated wires preserves each single hit because the incidence in the chosen set has multiplicity exactly one. Even dependent or empty equations leave a nullspace of dimension at least $`k/2`$. A basis matrix of a subspace of that dimension has $`k/2`$ independent columns, so message recovery uses fixed coordinate wires.
2. With $`\ell=256\lceil\log_2(8n)\rceil`$, the chance that fixed lists from $k$ chosen cells avoid a specified set larger than $`k/256`$ is at most $`\exp(-k\ell/256)\le(8n)^{-k}`$ when the lists are sampled. There are at most $`2^k(en)^k`$ choices of set and cells. The product is less than one. For $`k\lt256`$ the first condition is vacuous and this second condition requires complete initial coverage. This handles $`n=1`$ as well.
3. Two signs represent the set of reported values. The operation in (5) gives all pairwise XORs of values in the two sets. It has identity the singleton zero and absorbs the empty set. Every nonempty residual set of erasures has a parity check touching it once. The next synchronous round fills at least one previously missing position and keeps all old signs. This proves availability after $k$ rounds on arbitrary inputs with enough live cells. On a partial codeword, every parity inference is truthful by the equation, even when availability is not guaranteed. These are distinct claims.

## Totality and charged size

Write $`a_i,D_i`$ for the AND and OR of the live indicators in each row. A set bit of $`a_i`$ costs at least $k$ raw ones. Thus below the split the supplied $`L(a_i)`$ computes $`f(a_i)`$ exactly. At or above the split, suppose $`f(a_i)=1`$ with the early tests in (9) off. Nonconstancy gives $`f(0)=0`$, so at least one row is full. Then $`f(D_i)=1`$ and $`U(D_i)=0`$ imply $`|D_i|\le p-1`$. Without collisions type $i$ contributes at most $`k(p-1)`$ ones. At least $k$ others must lie in one neighboring type. Both ends therefore have all signs available in the sense of at least one value per bit.

Choose any one value per port bit. The positive implementation of (8) on the actual signs dominates its evaluation on this choice. In every choice the decoded word $`v_i`$ either omits a bit of $`D_i`$ or satisfies $`f(v_i)=1`$. Thus the override holds. This argument works at equality, even with contradictory reports. At $`p=1`$ the full row already forces the early upper test. At $`p=n`$ the same count still forces at least $k$ other cells. With no neighbor the putative failure is impossible. This proves both clip identities and the switch on all inputs. Monotonicity follows directly from the mathematical expression for $g$ in (9).

For the price, let $`A=2^\ell`$ and $`N=mnkA`$. The binary prefix OR tree costs $`A-1`$ gates per cell. At depth $j$ its prefix wires split by the last bit, so both signs together take at most $`2^j`$ more gates. Summing over depths costs $`O(A)`$. Even all repeated reports cost only $`O(nk\ell)`$ per type to combine. A scan retains the thresholds one and two for collisions. Per check, prefix and suffix sums using (5) share the work for all excluded positions. At most $`6k`$ incidences and $k$ rounds cost $`O(k^2)`$ per type.

The raw threshold uses at most $`2Nkp`$ binary gates. The live thresholds cost $`O(mnk^2)`$, and support tests, including nonedges, cost $`O(m^2)`$. All these costs and recovery fit the required allowance since

```math
Nnk=16md^2n^4 A\le 16^{257}md^2n^{260}.
```

Separate positive runs on $`a_i,D_i`$ cost at most $`2s`$ per vertex. Each edge takes two ordinary runs on both signs, one XOR per port bit and linear containment checks. Each binary gate uses at most two binary gates in a run, and a NOT including an input complement interchanges wires. Thus each edge costs $`O(n+s)`$. Binary accumulation and the one final NOT with its two binary gates are included. The constants are absolute. Inputs, constants, fixed wiring, depth and fan-out are free in this nonuniform DAG model.

## Projections and probability

One fixed letter per cell of one type makes both readouts equal the varying data word $x$ under the projection. All other types are zero and the raw weight is $`k|x|`$. No mixed test is enabled. This proves $`g(\pi_i(x))=f(x)`$ simultaneously for all $x$ and proves nonconstancy. The projection uses only constants and uncomplemented wires.

Once a rejection law is given, draw independent $`X_i`$ from it. Each edge uses a separate uniform vector and its translate by the ordered pair of endpoint samples as in (11). On a required join with two nonempty words, both types have at least $k$ cells and their reports are truthful. Only this edge can be enabled and its port XOR returns the exact pair. Neither containment fails and both values reject. An empty endpoint reduces to a single projection. Thus every required word and join rejects.

Fix any independent set and condition on all the data samples. The ports in the selected types use disjoint collections of the independent vectors, translated by fixed amounts. Their joint distribution therefore factors by type and is independent of the conditioning values. The same holds for the projection lists, since each depends on just that type's ports. The original samples are independent, so pairing each selected projection with its own data and applying it preserves mutual independence. This proves the singleton requirement too. No independence of the projections across neighboring vertices is needed. The circuit and split were fixed before this choice of law.

## Formal and computational coverage

* The [pinned Lean proof](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing/Recovery.lean) verifies `progress`, `complete_run`, `truthful_run` and `exact_run` under explicit hypotheses on rows, initial coverage and, for truthful outputs, consistency. The truthfulness result is axiom-free. The other reports use `propext`, `Classical.choice` and `Quot.sound`. [Signs.lean](Signs.lean) gives a separate induction on a list of possible erasures, and proves monotonicity of propagation and the positive domination step. [Its coverage and replay](independent.md#formal-scope-and-replay) are separate from the hand proofs of existence, compilation, clipping and sampling.
* I reproduced the [pinned script](https://github.com/amcnamara/research-complexity/blob/9a473dee7954a9263874e9c820d1ab7fd8927bda/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing/checks.py) including 4,096 single-round states, 3,402 completion cases, 512 truthful subsets, 30,720 clip evaluations and 4,096 rejecting joins. It uses a cyclic test code and samples malformed inputs. The largest number of cells missing a fixed triple was 14, below the required 16.
* [Independent tests](tests.md) cover every input to a reduced 64-bit example by exact summaries, a biased star and a check of repeated incidences. The star control loses mutual independence while preserving pairwise independence. A separate example loses an accepting input at the exact tie when the needed port has no reports. Neither failure occurs in the pinned construction.

Run the following from the repository root to replay the parent bytes.

```sh
set -eo pipefail
r=9a473dee7954a9263874e9c820d1ab7fd8927bda
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-sharing
git show "$r:$p/Recovery.lean" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j 2 --stdin)
git show "$r:$p/checks.py" | python3 -B -
```

## Comparisons and limits

The [previous clip](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits) already uses edge translations and positive tests. It enumerates pairs of subsets for validation. Here one common recovery per vertex supplies the port data regardless of which cells are occupied. The exponential enumeration is unnecessary for the assigned requirements.

[Di et al., IEEE Transactions on Information Theory, 2002, Definition 1.1 and Lemma 1.1](https://cnls.lanl.gov/`chertkov/Papers/02DPTRU.pdf#page=2) characterize the residual erasures of iterative decoding by the maximal stopping set inside the erasures. I checked indexed primary text when a direct fetch failed. [Li and Mao, v2, 4 November 2024, Definition 2.2 and equation (4)](https://arxiv.org/pdf/2410.15506v2#page=12) describe dispersers and graph concatenation, crediting [Guruswami and Indyk, FOCS 2001](https://doi.org/10.1109/SFCS.2001.959942). Their [decoding procedure](https://arxiv.org/pdf/2410.15506v2#page=15) can erase inconsistent observations. The positive circuit here keeps contradictory signs. Its correctness on partial codewords and availability on arbitrary sufficiently occupied inputs are proved separately. These sources give context. The finite proof above supplies its own estimates and uses no external coding theorem.

I checked program and paper indexes, shared history and the academic graph for positive parity recovery, stopping sets and dispersers. History and DOI vectors were stale. Academic coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, July Crossref links and arXiv metadata through 25 December, plus selected updates. I checked references and citations under the Li–Mao preprint and SODA DOI and the older coding DOIs. The SODA and Sipser–Spielman DOIs did not resolve locally. Older reference coverage was incomplete. I did not verify all editions or priority.

**Handback.** Equations (1)–(11) supply the requested polynomial construction with no bound on the graph degree beyond its definition. Applications to extraction or deletion still need their own hypotheses and proofs. This review makes no judgment on the subsequent transfer, matching inputs or priority.
