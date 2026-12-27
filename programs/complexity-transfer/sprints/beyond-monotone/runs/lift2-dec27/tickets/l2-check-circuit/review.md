# CHECK of negation bounds on the closed vertex promise

**All three claims are confirmed under the external inputs below.** Fix $`\Delta\ge3`$ and $`\alpha\gt0`$. For integer $`k\ge0`$ put $`r=2^k`$. A separator accepts the upward closure of every two-address row and rejects the downward closure of every column. It may answer arbitrarily elsewhere. Inputs, constants, wires, depth and fan-out are free. Count each binary AND, binary OR and unary NOT once, including shared producers and input complements.

| Scope | Verdict | External mathematical inputs |
|---|---|---|
| Every simple undirected host of order $`v\ge2`$, maximum degree at most $`\Delta`$, edge expansion at least $`\alpha`$, any public odd charge | $`C_k\ge2^{av/(r\log_2 v)}`$ for $`v/(r\log_2 v)\ge b`$, uniformly in $k$ | Fixed-alphabet Index lifting, connected rational degree obstruction and expander minor universality |
| One arbitrary shared NOT on every such host | $`C_1\ge2^{av/(2\log_2 v)}`$ eventually, with no support restriction | Same inputs |
| For every sufficiently large order $v$ and each $k$ with $`v/r\ge b_0`$, a simple four-regular graph with one charged vertex | $`C_k\ge2^{a_0v/r}`$ and expansion at least $`\eta`$. The graph may depend on $k$. | Same lifting and degree results. No minor theorem needed. |

Here $a,b$ depend only on $`\Delta,\alpha`$. The other three constants are absolute and positive. There are $`P=\sum_w 2^{d_w}`$ ports, exactly $16v$ in the last row.

## Scope and independence

I checked the [parent result](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/results/l2-global.json) and all seven evidence files at the linked `l2-global` closing revision `467830140a56f863779f8974894887f7a23b3aee`. All eight digests match. The verdict covers the assigned circuit bounds. It gives no same-host polynomial comparison on arbitrary expanders.

I had reviewed [the earlier rectangle bound](https://github.com/amcnamara/research-complexity/blob/57edd0c1c5b663d3f2c4e0790afdc01cb016b1be/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check/review.md) and seen the sprint overview before freezing. My frozen challenge used a threshold producer, arbitrary completions on the gap, dependent NOTs and odd host orders. Before opening the proof I derived a simultaneous partial AND restriction and checked its semantic extraction in Lean. The [independent method and adverse tests](descent.md) explain the overlap with the supervisor's packing argument. The parent instead embeds a disjunction with one shared charge tree. The threshold example also appears in the parent. No priority claim follows from this comparison.

## Checking the two closures

Let $D$ be the connected cubic source with one edge subdivided, charged only at the new vertex $z$. Each edge has $q$ addresses. Its positive words contain a row, its negative words are contained in a column. The zero word is negative. A row contained in a column would satisfy every parity equation, impossible after summing the equations. These statements apply to the binary host too.

In the [parent projection](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#projecting-the-blocks), each of the $r$ blocks has a center per source port. A center permits $000$ always and $111$ exactly when that port is enabled. The three wires correspond to the incident data labels, with a charge wire added at $z$. A separate tree pair connects all occurrences of each data cell. One charge tree serves all blocks. Nonroot tree vertices allow precisely even tuples, the charge root precisely odd ones.

* **Positive, other blocks arbitrary.** In one block with a row, connect matching centers through the data trees of their selected addresses. Mark the charge path to the selected center over $z$. Each matching center sees three ones. All other centers, including all unused blocks, see three zeros. Only the charge root has odd tree parity. This supplies one complete guest row.
* **All negative, unrelated witnesses.** Fix an independent dominating column in each block. Put $(0,b)$ on each occurrence of its data bit $b$ and $(0,1)$ on charge wires. Each ordinary tree vertex has one common label on every incident wire, so even tuples satisfy its equation. Odd tuples satisfy the charge root. At $111$ a center has the correct data parity by domination, and the extra one cancels the charge at $z$. This checks all enabled ports simultaneously, including those outside any row.

The [minor step](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#from-a-minor-to-a-projection-on-host-ports) preserves these statements. A tree in each branch set with at most three attachments admits a median with disjoint arms, allowing zero lengths at repeated attachments. For two attachments take an endpoint. At representatives copy the guest tuple, at interior points require equal path addresses, and everywhere require unused addresses zero. Repeat each witnessing row down the paths. For a column repeat both cells down the paths, with zeros elsewhere. The difference of the desired and transported charges has even total. Root a spanning tree of the connected host and use its subtree sums on the parent edges. Toggling both cells by this fixed mask adjusts every vertex equation, including unused vertices. The circuit substitution consists only of constants and single source inputs.

I also checked why [the stronger span identity](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/span.md#the-image-misses-the-gap) is compatible with source words in the gap. A column exists exactly when the enabled rows of the linear system admit a functional zero on those rows and one on the target. If there is no such functional, an enabled subset sums to the target. Activate its centers in one block. Each connected data tree pair now needs an even number of attachment ones, and the charge tree an odd number. The coordinate sums give precisely these parities. Solving internal edges upward realizes the required local tuples. This explains the extra positive cases in the replay. Only the two promise implications above are needed for the assigned inequalities.

## NOT gates and shared inputs

For two halves of the projected OR take the first physical NOT and let $g$ be its input. This wire is monotone. If a negative first half $d$ forces $g(d,0)=1$, then $g(d,y)=1$ for all $y$. Fix the first half to $d$ and all uses of the NOT to zero. Otherwise fix the second half to zero, replace all uses of the NOT by one and OR the resulting answer with $g(x,0)$. Every negative has producer zero. A positive with producer zero retains its correct output and a positive with producer one is accepted directly.

With **one** NOT there is no need to append this OR. Increasing the cut value to one cannot lower the output. This monotonicity argument is confined to the last deletion. With later NOTs the extra gate can be necessary. The producer can remain in the same physical network. The argument chooses one restriction for the whole retained promise without requiring the producer to separate the raw images. For instance the [threshold control](descent.md#adverse-examples) reverses a large product and fails on sparse columns.

For $h$ actual NOT gates and $B$ binary gates, discard surplus blocks by setting them to zero, leaving $`2^h`$. Halving at each deletion leaves a monotone one-block separator of size $`M\le B+\max(h-1,0)\le B+h`$. If a deletion makes other NOTs unnecessary, they can remain unused until removed. For $h=0$ keep one block. This is the partial-promise application of [Cruz, TR26-361, December 5 draft, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2). I checked the indexed text and the argument directly. No extra assumption on total functions is needed.

In the output cone of a monotone circuit with $M$ binary gates there are at most $M+1$ different leaves, constants included. The connected cone has at most $2M$ operand edges. For each physical node take the rectangle on which it evaluates to one on the raw row and zero on the raw column. The root is full. At OR the row supplies a child. At AND the column does. Constants give empty rectangles. At an input the name of its vertex decodes the address match and parity failure. Thus the source has a physical rectangle DAG of size $`s\le2M+1`$, including all reused leaves.

As a cross-check, take a **disjoint union** of $r$ copies of the one-block binary guest instead of sharing the charge tree. The same size bound holds and each copy separately has the monotone source lower bound. Disjoint subdivisions feed [the partial AND lemma](descent.md#a-fixed-projection), so its one-path extraction also gives $`s\le 2(B+h)+1`$. Here each bad block may choose its own charge correction and every block uses exactly the same fixed port substitution on both sides.

## Constants and graph quantifiers

I use the following external inputs, previously examined in [the historical CHECK](https://github.com/amcnamara/research-complexity/blob/57edd0c1c5b663d3f2c4e0790afdc01cb016b1be/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check/review.md#external-inputs-and-the-physical-size-parameter). McGuire's December 26, 2026 [fixed-alphabet lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) with [the stated witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [connected Tseitin obstruction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) use the same [vertex output and DAG model](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and polynomial calculus over the rationals. These are external Lean results at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. I checked the applications without rebuilding that project. For arbitrary hosts I also use the existence assertion of [Chuzhoy and Nimavat, v2, Theorem 1.1, January 29, 2019](https://arxiv.org/pdf/1901.09349v2#page=3). With $`\min(\alpha,1/2)`$ and $`\Delta`$ this allows every simple guest whose vertices **plus edges** number at most $`\gamma v/\log_2 v`$ for a fixed $`\gamma\gt0`$.

Set $`q=2^{32784}`$ and $`\beta=1/4096`$. Use a connected simple cubic source of order $t$ before subdivision with every middle cut at least $`\beta t`$. For large multiples of six this follows from [the cycle and matching count](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#check-of-the-pinned-argument), also implied by the independent count below. After subdivision each middle shore still has between $t/3$ and $2t/3$ old vertices, and its boundary cannot decrease. Apply the reduction to a minimum separator. The external degree bound requires $`3\cdot256\lceil\log_2(2s)\rceil\ge\beta t`$. Hence

```math
\log_2(2C_k+1)\gt \beta t/768-2.
```

Take $T$ large enough for the source count and at least $`6144/\beta`$. For $`t\ge T`$ the inequality forces $`C_k\ge1`$. Since $`2C_k+1\lt4C_k`$, we have $`\log_2 C_k\gt\beta t/1536`$.

There are $`r(tq^3+q^2)`$ centers and three times as many leaves. The full binary trees use at most twice the leaf count in vertices. All degrees are at most three. Distinct leaf links and separate tree pairs make the guest simple. Vertices plus edges thus cost at most $`35rtq^3`$.

* **All hosts.** Put $`R=v/(r\log_2 v)`$ and $`t=6\lfloor\gamma R/(210q^3)\rfloor`$. For $`R\ge b=70q^3T/\gamma`$ we have $`\gamma R/(70q^3)\le t\le\gamma R/(35q^3)`$. The minor fits (increase $b$ to absorb any order threshold, since $`R\le v`$), and $`a=\beta\gamma/(107520q^3)`$ works. The constants are independent of $k$, even when $R$ stays bounded above.
* **Chosen hosts.** Put $`R_0=v/r`$ and $`t=6\lfloor R_0/(600q^3)\rfloor`$. For $`R_0\ge b_0=200q^3T`$ we have $`R_0/(200q^3)\le t\le R_0/(100q^3)`$. Thus $`a_0=\beta/(307200q^3)`$ works if the completion below is available. This argument chooses a new graph for each allowed pair of parameters.

### Completing the chosen graph

I checked [the regular completion](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/span.md#a-polynomial-same-host-comparison-for-a-family-of-controls) also at odd host orders. If the guest order has the wrong parity, subdivide one edge. The adjusted order is $`n\le14rtq^3+1\le0.14v+1`$. The degree deficits sum to an even number $`d\le4n`$ because each edge accounts for two incidences. The cubic core has even order $N=v-n$. Use distinct core vertices for all the new edges. The residual number $`N-d\ge0.30v-5`$ is even and eventually at least twelve, uniformly in $k$. Split those vertices into two equal halves. In the bipartite complement every vertex sees at least half of the other side. A nonempty set of size at most half has at least that many neighbors, and a larger set sees everyone. A perfect matching by Hall's theorem fills the remaining degrees without duplicating edges.

Give each guest vertex one distinct core neighbor among its new neighbors. On any cut of size $b'$ in edges, a side with $j$ core vertices has at most $`2j+b'`$ vertices, including the guests whose chosen neighbor lies across the cut. Apply this to both sides. Core expansion $`\delta`$ yields host expansion at least $`\eta=\delta/(2+\delta)`$. The single charge may be placed anywhere. These graphs have the required subdivision regardless of the unused core edges.

### Independent count for the core

The pinned argument fixes a matching. I instead fix a Hamilton cycle and take a uniform matching on even $N$. For $`1\le s\le N/2`$ at most $`2(\mathrm e N/(\delta s))^{\delta s}`$ shores have at most $`\delta s`$ cycle crossings. Specify the first membership bit and the transition positions. For $`0\lt u\le n`$ the estimate $`\sum_{i\le u}\binom ni\le(\mathrm e n/u)^u`$ follows by weighting the binomial expansion by powers of $u/n$.

For a fixed such shore, specify at most $`\delta s`$ vertices matched out of it in at most $`(\mathrm e/\delta)^{\delta s}`$ ways. The other $p$ vertices must be paired internally. This is impossible for odd $p$. For even $p$ successive exposures give factors $`(p-2i-1)/(N-2i-1)\le s/N`$. Thus the probability of any bad shore of this size is at most

```math
2\left[(\mathrm e^2/\delta^2)^\delta
  (s/N)^{(1-3\delta)/2}\right]^s .
```

For $`\delta=1/128`$ the bracket is at most $`2^{-89/256}\lt1`$ even at $s/N=1/2$, using $`\mathrm e\lt4`$. It tends to zero at each fixed $s$. A geometric tail proves convergence of the sum to zero. To check simplicity, the number of sets of $j$ disjoint cycle edges is asymptotic to $`N^j/j!`$ for fixed $j$, and each occurs in the matching with probability $`1/((N-1)(N-3)\cdots(N-2j+1))`$. The Bonferroni lower bound through $j=3$ for no coincidences tends to $1/3$. This supplies a simple expanding core for **every** sufficiently large even order. It also supplies the source since $`\delta/3\gt\beta`$.

## Verification and decision

I replayed [the parent's checks](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/evidence.md#replay-from-the-checkout-root) on files compared byte for byte to `git show` at the pin. Both Python scripts and both Lean files passed. The 44,444 continuation triples and 65,536 pairs of path words are finite controls. The parent Lean proofs cover the one-NOT restriction and the span certificates, conditional on their interpretation in the graph. My [separate proof](Trace.lean) covers arbitrarily many nested decisions at the semantic level. Its [companion](descent.md) identifies the hand steps. These tests do not certify graph existence, the external development or the complete asymptotic theorem in Lean.

Reproduce from the root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit
python3 -B -Werror "$d/probe.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Trace.lean")
```

I compared the local program index, semantic results, the [previous deletion comparison](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-041346-closeout.md), Cruz and [Kardeş v1](https://arxiv.org/pdf/2612.00464v1#page=4). The partial academic index includes S2AG CS of November 10, 2026, Crossref from July and arXiv through December 25. Searches on arXiv 2612.00464 and its DOI gave five OpenAlex citation hits but no S2AG corpus match. Some local vectors were stale. Priority remains open.

**Decision on `circuit`.** The one-NOT case retains the monotone lower exponent on all stated hosts. The larger exponent on the chosen family uses freedom to build the host around the guest. A linear exponent for arbitrary hosts, or a polynomial same-host conversion at one NOT, requires further evidence. No conclusion on unrestricted circuit size follows.
