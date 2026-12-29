# Inspecting half of a signed board print

**Decision for the alternative obligation.** The [published family](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md) admits a test with **zero certificate bits** at $`\lfloor N/2\rfloor`$ combined probes, for either proposed bit. Even discarding its internal answer gate and changing how the same boards are stored at the same lengths leaves a shortcut. After reading the dimensions, the test needs only vertex labels. Including the full geometry and supplied address, it costs at most $`\lfloor N/1536\rfloor`$ probes for all sufficiently large sizes. Its final perimeter audit keeps it sound on **every** promised opposite input. Its completeness is for this family.

Whether some different family forces $`2\log R-O(\log N)`$ certificate bits at half inspection is **open**. The earlier lower bound at $`2^{-68}N`$ stands. We give the quantitative obstructions to extending that proof, including one for arbitrary nonlinear encodings that aim to preserve its exact simulation.

| Information used on the previous family | Cost for large sizes | Scope |
|---|---|---|
| Dependencies of the last internal gate | Below $`\lfloor N/2\rfloor`$ printed bits | Uniform polynomial time on the template. The gate need not be truthful on general boards. |
| Known selector indices and a physical audit | At most $`\lfloor N/2^{32}\rfloor`$ combined probes | Sound on all legal boards, complete on the fixed family |
| Physical labels after dimensions, ignoring the data layout | At most $`\lfloor N/1536\rfloor`$ combined probes | Sound on all legal boards, complete on the same geometric family even under re-encoding |

The latter two statements allow unbounded computation between probes, just as in the lower bound. Giving a separate strategy for each proposed word does not change a zero-word shortcut. No guessed rank or terminal is needed.

## Problem and length

Use [the supplied signed box problem](https://github.com/amcnamara/research-complexity/blob/0891b35777fbaeb0070ab46fb7572ec47b7efce5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin/result.md#promise-and-length). All logarithms are binary. A labeller is printed as an indexed Boolean gate list with two outputs. The board has $`2W`$ by $W$ unit cells, $`W=tS`$, $`t\ge2`$, southwest-to-northeast diagonals and exterior label $2$ except for $`0,1`$ respectively at $`(W-1,0),(W,0)`$. A face with three different labels has sign $`+1`$ for cyclic order $`012`$ counterclockwise, otherwise $`-1`$. It votes by right-half indicator XOR negative-sign indicator. The supplied address may be **any** full face.

Partition into boxes of side $S$, a positive multiple of $`36`$ at most a fixed polynomial in the total print length $N$. Nonzero box charges, the signed sums of full faces, have one sign per literal half. Each box with a full face has a charged box in the same half within Chebyshev distance $R$, possibly itself. Require $`0\le R\le t-1`$ and $`R\le2^{(\log\log t)^2}`$. Opposite traversals of interior edges cancel. With step weight $`[01]-[10]`$, the board boundary has weight one. For right total $d$ the left total is $`1-d`$, the vote excess is $`2d-1`$ and the required bit is $`[d\gt0]`$. Use the preceding inverse-polynomial or fixed positive relative margin below unanimity. The shortcut also applies to the preceding near-unanimous examples. A dissenting face on a board meeting these promises still counts in the margin. Outside the box promise the test is unconstrained. No answer is imposed on mixed endpoint instances in the original problem.

A verifier gets a proposed bit and a binary word. On each promised input some word must accept the correct bit, and none may accept the wrong bit. Count each adaptively selected printed bit or requested vertex label, including preprocessing. Arbitrary rearrangements of information already read are free. The usual two-offset verifier uses $`2\lceil\log(2R+1)\rceil`$ bits to specify a charged box near the supplied one, then checks its perimeter. The issue is whether the **bit itself** can require that word length up to $`O(\log N)`$ in this model.

For clarity, a test below that is complete on a subfamily may reject both bits outside that subfamily. It does not give a total verifier for the entire promise. It can be added as a short branch to another verifier for the remaining inputs. Thus the covered examples cannot by themselves force long words.

For the [previous binary format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions), let $`\ell`$ be binary length, $`i=\ell(2W)+\ell(W)`$, $g$ the number of gates and $`\lambda=\lceil\log(i+g+2)\rceil`$. Put the geometry and the supplied address together in the cost $h$. Exactly

```math
 \begin{aligned}
 h&=2(\ell(S)+\ell(t)+\ell(R))+3+(i+1),\\[0pt]
 N&=h+i+g+2+g(4+2\lambda)+2\lambda .
 \end{aligned}
```

The counts are unary with separators. Each gate has a four-bit table and two indices of earlier wires. The final term includes both output references. From the dimensions we know the length $`i+1`$ of the supplied address at the end of the print. We charge the full address even when the test ignores it. Each test rejects on incompatible dimensions, an invalid query location or before an observation would exceed its budget. Only a successful audit on the real board can lead to acceptance in the two globally sound tests.

Use the [old parameters and gate count](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md#gate-count), with $j$ a sufficiently large power of two,

```math
 \begin{aligned}
 n&=2^j,\quad m=n^{1/4},\quad L=n^{3/4},\quad a=16j,\quad H=2^{16}m,\\[0pt]
 t&=2^n,\quad R=2^{j^2},\quad S=36,\quad i=2n+13,\quad J=t/(2R).
 \end{aligned}
```

All terminal votes agree. The isolated public pair adds two actual full faces and zero signed excess. The population is $`2J+3`$ with one dissent, so the relative margin is $`1-2/(2J+3)`$. The [same-half coverage and charge signs](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#what-stays-public-and-what-varies) are unchanged. The tests work even if a different eligible face is supplied.

Each table entry stores $`384La`$ raw bits. The [indexed lookup](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/storage.md#table-lookup-with-variable-wires) uses $`j/8`$ such bits per projection gate. Consequently

```math
 3\cdot2^{30}n=\frac{384LaH}{j/8}\le g\le2^{48}n,
 \qquad j+31\le\lambda\le2j,\qquad
 N\ge 6\cdot2^{30}n(j+31).
```

These inequalities concern the published implementation. A more compact encoding must pay for its actual length and should be tested against the general thresholds below.

## Reading just the final computation

For the first row of the table read the header, both counts, output indices and supplied face. Use a stack starting at the last gate with input coordinates set to zero. On the first visit to a gate read its truth table and both indices. Follow only arguments on which its truth table depends and reuse a value on every subsequent visit. The gate order is topological. This is a uniform polynomial-time procedure even if the controls were given arbitrary wire numbers. A test can stop at its observation cap on any unexpected input.

The [last gate](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md#gate-count) is a fixed projection from the recovered bit among the controls. All its essential ancestors are contained in the control computation, including its selector bank. The separate high-volume lookup has no path of dependencies into this value. The published bound is $`32n`$ control gates. Including the last gate, the number of observed bits is at most

```math
 h+i+g+2+2\lambda+(32n+1)(4+2\lambda)
 \ \lt\ \lfloor N/2\rfloor .
```

For example, the unary $g$ term costs a fraction at most $`1/(2\lambda)`$, the control gate records at most $`(32n+1)/g`$, and the remaining fraction tends to zero. No side calculation requires reading the lookup table. Evaluating this internal gate is **only** a template shortcut. Flipping its table while leaving the referenced labeller outputs untouched gives identical labels and the opposite internal prediction.

## A small branch with global soundness

With the public template one can instead read just the $`nj`$ low index bits of the $n$ [control selectors](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/storage.md#control-data). These determine the logical positions, signs, hub offsets and block data. The other varying index bits specify turns **between** hubs. Fill them provisionally with zeros. This changes no terminal, full face or charged box in the template. The [corridor construction](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#corridors) works for every choice of their words, including repeats. Pick a charged hub on the provisional board, by enumeration if necessary.

Verify the chosen box's real $`4S`$ perimeter labels. Reject on zero and otherwise test its half XOR the negative-charge bit. The [perimeter argument](greedy.md#authenticating-the-result) makes this sound on every promised board, irrespective of template membership. Reject if the provisional search fails. With fixed geometry and length on this family the selector positions are known. The test can pay $h$ to check the geometry and skip the unary counts and all other gate records. In any legal print $g$ is determined by $N$ and the geometry because the length formula increases strictly in $g$. Thus

```math
 h+nj+144\ \le\ \lfloor N/2^{32}\rfloor
```

for large $j$, using $`h=4n+2j^2+O(1)`$ and the lower bound on $N$. This argument does not use the last projection. The next one also removes the need to find the selector indices.

## Counting distinct edge data

For the third row, give the observer only the geometry and the family of possible boards. Ignore **all** gate records and both circuit outputs. Count the number of possible assignments of directed ports on the physical boxes.

* The [polynomial controls](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#seeds-and-address-cost) require at most $`16m(8j^2+8)+8m(2j^2+5)+2j^2+2`$ bits. This includes the geometry polynomial, the two field types via a single tagged polynomial, hidden position, mode and bit. The field choices and address conventions are fixed in the template. Allow $`B_0=400mj^2`$ bits.
* The only values of a logical entry used anywhere in the corridors are the first $`2L+1`$ words of $a$ bits each. The same entry may be used in many different corridors and directions. The edge displacement and assignment are already included in the control count. [All translated copies](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#what-stays-public-and-what-varies) of the second type are identical. Neither the number of repetitions nor the preimage count of a logical string multiplies this description length.

We therefore have at most $`2^B`$ possible port assignments with

```math
 B=B_0+(2L+1)aH
   =400mj^2+2^{21}nj+2^{20}mj.
```

It suffices to enumerate these possibilities with any multiplicities. The [four-port test](greedy.md#a-test-with-four-ports) needs at most $`2B+4`$ label observations to propose a box. Then audit the actual perimeter even on an apparent match. Including $h$, the cost is

```math
 \begin{aligned}
 h+2B+4+144
 &=2^{22}nj+2^{21}mj+800mj^2+4n+2j^2+O(1)\\[0pt]
 &\le 2^{22}n(j+31)\le N/1536 .
 \end{aligned}
```

The terms involving $m$ outside the leading term are $`o(n)`$. This proves the claimed integer cap. It holds under arbitrary changes to how these boards are encoded whenever the displayed lower bound on the total print length still holds. A strategy change in the verifier, including arbitrary preprocessing, cannot invalidate this particular upper bound. A new board family or a significantly smaller encoding could change the comparison.

Even without exploiting the port convention, these data specify all the labels, since the tiles, inlet and spare pair are fixed by their prescribed states. The [whole perimeter version](greedy.md#without-the-four-port-format) costs at most $`h+21B+144\le N/144`$ for large $j$. Both counts exploit the number of different label or port tables that can occur, irrespective of whether the circuit index fields expose them efficiently.

## Necessary conditions for a different lower bound

**After any preliminary inspection.** Fix one proposed side. Allow any deterministic first $p$ probes including the public dimensions, possibly mixing print and label observations. At each surviving transcript consider just the distinct port assignments of that side still possible. Suppose each list has at most $`2^B`$ entries and the same four-port convention. Give a word of $f$ bits to choose one of at most $`2^f`$ groups of size at most $`2^{\max(B-f,0)}`$. The partition can be different at each transcript. Apply the label test to that group and always check the real box. The result is sound even on opposite inputs that appear nowhere on the list. It is complete on the proposed side with budget

```math
 p+2\max(B-f,0)+4+4S .
```

Consequently at $`q=\lfloor N/2\rfloor`$, $`p+4+4S\le q`$, a lower bound of $`2\log R-O(\log N)`$ on that side in the nontrivial regime $`\log R/\log N\to\infty`$ requires, for **every** preliminary inspection tree, some leaf whose port count has logarithm at least

```math
 \frac{q-p-4-4S}{2}+2\log R-O(\log N).
```

Indeed the sufficient length is $`\max(0,B-\lfloor(q-p-4-4S)/2\rfloor)`$ when $B$ rounds up the maximum log count. With arbitrary label tables use cost $`p+\lfloor\alpha_{4S}\max(B-f,0)\rfloor+4S`$ and the corresponding coefficient from [the same lemma](greedy.md#without-the-four-port-format). These are necessary counts. Distinct assignments can still have the same easy witness.

**Splitting the print between controls and turns.** Even when the list at the root is large, consider two sets of bit positions in the rest of a print after reading $h$ bits. Reading the first set, of size $u$, suffices to propose a charged box on the family. Reading the second, of size $v$, leaves at most $`2^{B_0}`$ possible port assignments. There is no linearity or randomness assumption. Let $E$ count positions in both sets and $F$ count those in neither among the remaining $`N-h`$. Then $`u+v=N-h-F+E`$. The better of the two audited strategies costs at most

```math
 h+\min(u+4S,\ v+2B_0+4+4S)
 \ \le\ \frac{N+h-F+E+2B_0+4+8S}{2}.
```

Thus $`F-E\ge h+2B_0+4+8S`$ suffices for a zero-word shortcut at half inspection. In particular the unary gate count alone covers this slack in the old disjoint scheme. Merely repartitioning the remaining bits between these two roles cannot solve the problem as long as this inequality and the two decoding hypotheses hold.

**Exact simulation of direct probes.** A further constraint does not require a split. Suppose disjoint hidden positions are to give the same probability law on every choice of $q$ direct reads. For $D$ potentially variable printed bits, even nonlinear, nonuniform encodings obey

```math
 \big(2(q+1)-D\big)K\le2(q+1)
```

for $K$ such positions. At half inspection and $`D\le N`$ this gives at most $`N+1`$, far below the required $`r^2`$ distinct addresses of the old construction. See [the pair-difference proof](projection.md), which also shows how approximate equality escapes this particular obstruction on abstract strings. A separation based on some other handling of direct observations would need to pay for the information they reveal. Unequal projection laws by themselves supply no decision procedure.

These constraints leave open a denser representation with overlapping data and a proof that can tolerate some dependence of reads on the hidden address. On the upper-bound side, general circuits need not expose their answer or admit small lists at all inspection transcripts. Full polynomial-time verification remains open as well. The proofs here use no analytic degree assumption or complexity class separation.

## Evidence, prior work and next decision

**Exposure.** I wrote the [constant-fraction construction](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md), the earlier [two-offset bound](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md) and related radius and margin records. I proposed testing half inspection. The cheap control-only read on those examples was already known. Before comparison I expected a distance obstruction to exact common projections at half. The label-only argument and the extension to nonuniform common marginals were derived here. The resulting shortcut means that I would not carry the old hard family forward to this budget.

**Sources.** The [1988 halving argument, Theorem 1](https://ai.stanford.edu/~pabbeel/depth_qual/littlestone1988.pdf#page=6) controls mistakes. In the [previous plurality comparison](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md#why-arbitrary-label-trees-do-not-settle-the-printed-question) the estimate was $`4S(2N+1)`$ for hidden prints. Here the queries spent **before** each mistake are charged using residual disagreements, and the count uses distinct board data. The adjacency argument is based on the [Bierbrauer–Friedman bound and its generalizations](projection.md#comparison-and-checks). The approximate case is a comparison to random functions on subcubes, with no efficient print claimed.

[Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give signed boundary flow. [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for broad signed endpoint correspondence. No withdrawn analytic degree claim is used. The vote accounting here comes directly from the physical ports and the opposite pair.

**Search scope.** I used program, semantic and history searches on adaptive printed probes, candidate elimination, orthogonal arrays, hidden permutations and short certificates. Local history and some vectors were stale. I checked primary statements online and used the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) with arXiv 316 updated through 25 December 2026, July Crossref links and S2AG computer science from 10 November 2026 with citing years from 2020. In both citation directions, the two Littlestone entries under [one DOI](https://doi.org/10.1023/A:1022869011914) and [another](https://doi.org/10.1007/BF00116827) had 364 and 27 S2AG citing records respectively and no references. The [recent orthogonal array paper](https://doi.org/10.1007/s10623-025-01711-y) under both identifiers had 12 references and no citing records there. [Friedman](https://doi.org/10.1109/SFCS.1992.267760) had nine citing records and no references. [Bierbrauer](https://doi.org/10.1002/jcd.3180030304) lacked a linked corpus ID. No S2AG edges appeared under either identifier for [Reshef and Vadhan](https://doi.org/10.1002/rsa.20424) or [the signed flow result](https://doi.org/10.1007/s00224-008-9121-2), or under the recent signed correspondence preprint. These version and coverage gaps leave priority open.

**Verification.** The [finite-list argument](greedy.md#checks) and [projection argument](projection.md#comparison-and-checks) distinguish hand proofs from formal and finite tests. Seven Lean declarations have axiom reports using at most `propext`, `Classical.choice` and `Quot.sound`. The applications to gate counts, proper accounting for control and turn data, and the port interpretation remain hand arguments. This is a candidate without independent review.

[template.py](template.py) follows the dependencies in 64 [pinned small prints](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/indices.py), reading 815 to 903 of 5,611 bits, and verifies that no lookup data are read. Changing the final gate changes its reported bit alone, with unchanged labeller outputs. These controls concern the binary format only. Eighteen gate budgets and six hidden-address comparisons check the large-parameter arithmetic. Replay with the pinned commits and Lean dependencies available.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/check.sh
```

**Next decision.** For a new construction test whether a preliminary allocation of print and label reads can always reduce its remaining port count below the necessary threshold. A particularly useful case would share the same printed bits between terminal placement and turn generation and use more than $`N/4`$ bits of distinct port data. Neither the old division into two data sets nor an abstract partition of the binary cube answers this question.
