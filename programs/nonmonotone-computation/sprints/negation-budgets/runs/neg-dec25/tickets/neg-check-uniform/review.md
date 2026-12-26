# CHECK · One uniform language with fewer available negations

**Confirmed under the assigned premises.** The [pinned construction](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/result.md) gives one total increasing language in P. Its inputs are the $N$ independently selectable edges of a simple bipartite host of maximum degree three. Every input is essential. The predicate EVEN asks whether every component of the spanning subgraph has even order, counting isolated vertices.

Write $`L=\lfloor\log_2 N\rfloor`$, $`p=d=\lfloor\log_2 L\rfloor`$, $`K=2^p`$. The floor at $L$ leaves $`\lfloor\log_2\log_2 N\rfloor`$ unchanged. All three conclusions hold at **every sufficiently large length**, on the same bit.

| Circuit | Verified consequence |
|---|---|
| Exact source, emitted in deterministic logspace from unary length | Exactly $2p$ NOT gates and at most $2N$ gates including constants, hence at most $`N^2`$ |
| Exact deterministic target with at most $p$ NOTs | Minimum size $u$ satisfies $`\log_N u=\Theta(K/(p+1))`$ |
| Finite input-independent randomized target with at most $p$ NOTs | Same order, with success at least $2/3$ on every input and both caps on every positive-mass draw |

The upper order uses zero NOTs. Inputs and wires are free. Count binary AND and OR, unary NOT even on input wires, and the constants in the source. Targets can redesign the entire DAG with unrestricted depth and sharing. Giving them both constants for free changes the charged comparison by at most two gates.

**Provenance.** I pinned the default `neg-host-schedule` evidence at `0552027316f3ac3e913b41a2ffeab9e3912947dd` after the [assignment and approval](https://github.com/amcnamara/research-complexity/blob/cc66e5128cae3342fa249f785b9f649b13570476/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-075058-alignment.md#L7). All eleven hashes agree with the [review record](../../results/neg-check-uniform.json). I froze the adverse test at 08:00:40 UTC. I had checked twelve earlier tickets, including the [prefix host](https://github.com/amcnamara/research-complexity/blob/ce95b81ff65e3d700158bbdade1fbfa7e1dcb1d3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-prefix/review.md), parity, padding, ranks and growing budgets. I had seen torus and splitting methods, signed votes and the allocation. This was a statement-first review with substantial prior exposure.

## Can every edge change the answer?

Adding selected edges only merges components, preserving an all-even decomposition. The difficult direction of the test is relevance. An edge on a cycle need not be relevant in an arbitrary host. For example, attach a private leaf to every vertex of a four-cycle. Acceptance then requires all four leaf edges and is independent of the cycle edges.

I tested the [actual family](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md) by constructing permutations between its two shores. For state count $`s\ge1`$ and word length $`h\ge0`$ put

```math
R=s9^h,\qquad c=s(5R-4),\qquad
z=\left\lfloor\sqrt{e/(2^{s+h+1}c)}\right\rfloor .
```

Here $e$ is the bit allowance of one seed. Skip $z=0$. Each old shore has $`sz^2`$ labels. The $R$ slots combine all words of length $h$ over nine letters with all state increments modulo $s$. Besides identity, the letters are the two unit shears, their translated versions and the four inverse moves. Inverting a translated shear subtracts the whole added quantity, including the one. The program applies low digits first. [The external product](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Expander.lean#L54-L70) acts last letter first, so reverse the digit list when identifying words. This is a bijection on the enumerated lists.

Each old vertex has $R$ ports on its own shore and $R-1$ gaps on the other. Gap $i$ joins ports $i$ and $i+1$. Slot $j$ joins port $j$ to the opposite port with the same index at the permuted label. Even coincident moves use distinct pairs. A port has one external edge and at most two gap edges. There are $`(2R-1)sz^2`$ vertices per shore and $`(R+4(R-1))sz^2=cz^2`$ edges.

Fix slot $j$ globally. Match its ports across by that slot's permutation. At every old vertex match gap $i$ to port $i$ for $`i\lt j`$ and port $i+1$ otherwise. This is a bijection onto the unselected ports. Choosing the first and last slot covers both neighbors of every gap. Every external edge is used by its own slot. The case $R=1$ has no gaps. [Ports.lean](Ports.lean) proves the bijection and that the union of these matchings is exactly the split edge relation.

The shares $`2^{-s-h-1}`$ sum to one. All positive blocks occur in the generator's loops since $`2^{s+h+1}c\le e`$. Fill the remaining edge count with isolated pairs. Complete any matching witness across all other blocks, copies and final pairs. Selecting precisely this matching accepts, while deleting the tested edge leaves two isolated vertices. This gives essentiality of **all** bits, including at changes of the layout. Parsing the graph and traversing components decides the language in polynomial time. For small lengths the isolated pairs alone give AND, with the empty graph accepted.

## Which hardness input survives the enumeration?

I use the supplied [finite torus description](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L38-L69), [separation input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L102-L122) and [split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L105-L124) from Cslib Frontier, 25 December 2026, as external premises. One finite state set and one finite list of moves and shuffles suffice at every large side. Use their state count and maximum word length as a fixed pair $`(s,h)`$. The program never selects this pair.

A shuffle can fail to be a cyclic shift. For instance, interchanging just two of three states is impossible by translation. But for an edge starting at state $i$ and ending at state $j$, its padded word and increment $`j-i\bmod s`$ realize that edge. This proves containment of the **unsplit** graphs. A separator for the larger graph would handle every subgraph of the hard graph. Apply splitting only after this inclusion.

I also checked the projection directly. Set the internal paths high, and feed each external port edge the bit of its old edge, repeating wires if needed. Each old vertex has become a connected set of odd size $2R-1$. A perfect matching on old vertices therefore gives even components. A closed set with one more right than left vertex has odd order and remains closed and odd after replacement. It must contain an odd component. These implications suffice even on inputs where no equivalence with perfect matching is required.

For the fixed pair, $`v=z^2=\Theta(e)`$ by the floor bound once the square root exceeds one. Write $a=cv$ for the selected block's edge count and $g$ for EVEN on those $a$ bits. Every exact monotone test of size $k$ obeys

```math
2^{2v}\lt a+k+2 .
```

The separator charges at most one input node per edge, its gates and two shared constants. Repeated reads require no new input node. This argument uses the finite-description hypothesis essentially. An arbitrary hard graph chosen separately at each size would provide no such enumeration guarantee.

## Charging the exact source

For $`p\ge10`$ the [schedule](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md) is

```math
D=\left\lfloor\frac{L}{8(p+1)}\right\rfloor,\quad
B=K^2,\quad T=6(K-1)+1,\quad
e=\left\lfloor\frac{BD-1}{T}\right\rfloor,\quad M=Te .
```

Use $T$ disjoint seeds of $e$ bits and $N-M$ final isolated pairs. The exact remainder gives $`M\lt BD\le M+T`$. Also $`K\le L\lt2K`$, $`T=\Theta(K)`$ and $`D=\Theta(L/(p+1))`$. Thus $`e=\Theta(KL/(p+1))`$, $`e/L\to\infty`$ and $`M=O(L^3)\lt N`$ eventually. The changes in $p$ and in $D$ require no transfer between lengths.

I counted a complete tree for **all** $M$ seed bits together. Let $V$ count core vertices on both shores. Every vertex is incident to an available edge, so $`V\le2M`$. On consistent pairs of signs of the inputs, the signed circuit computes reachability and its complement by updating each ordered pair for each intermediate vertex. Reflexivity makes an isolated vertex contribute a row of weight one. Each update uses two gates for each sign. For each row accumulate parity, using two conjunctions and one OR per sign per entry. Conjoining the even signs starting at one takes $V$ gates. The resulting positive DAG $P$ costs $`4V^3+6V^2+V`$ gates and computes the core bit $f$ on consistent signs.

At lower endpoint $l$ and remaining width $r$, the desired clip is zero below $l$, one from $l+r$ onward, and $f$ in between. For $r=0$ it is a threshold. Otherwise feed $P$ the current input and, for negative slot $i$, the clip of width $r-1$ at the same endpoint after clearing position $i$. On an accepting input inside the band every zero position still gives one on its child. On a rejecting input inside the band every one position gives zero, since clearing it lowers the weight strictly below $l+r-1$ and cannot make $f$ true. The second bank therefore dominates the complementary literals on yes instances and is dominated by them on no instances. Positivity suffices, including at repeated erasures. Two exterior tests finish the clip.

Each node uses $`2M^2`$ gates for prefix threshold tables. The leaf adds a redundant OR for a regular output address. Count the rest recursively, with $q=2p$.

```math
\begin{aligned}
C(0)&=2M^2+1,\\[0pt]
C(r+1)&=2M^2+4V^3+6V^2+V+2+M C(r),\\[0pt]
S&=2+B C(D)+2M^2+4(B-1)+q+2B+(N-M).
\end{aligned}
```

Here $S$ includes two shared constants and one additional core threshold table. For each of the $q$ address bits take an OR of the midpoint comparisons gated by their active prefixes. Negate that one result once. AND each sign into its child prefixes. There is exactly one active prefix, so round $j$ costs $`4\cdot2^j+1`$ gates and selects the correct half. The final index is $`\lfloor |x|/D\rfloor\lt B`$, even with vacant trailing bands. Selection costs $2B$ gates, and conjoining the fresh inputs costs $N-M$. Only the $q$ shared answers have NOTs.

My independent bound in [Charge.lean](Charge.lean) uses the recurrence above. The per-node price is at most $`128(M+1)^3`$. There are at most $`(M+1)^D`$ nodes per tree. Including the decoder, the core costs at most $`2^{16}(M+1)^4 B^2(M+1)^D`$. To check the exponent, use $`M+1\le BD\le2^{3(p+1)}`$, $`32(p+1)\le2^p\le L`$ and $`8(p+1)D\le L`$. Then

```math
16+12(p+1)+4p+3(p+1)D\le L,\qquad
S\le 2^L+N-M\le 2N.
```

**Transducer audit.** Count unary length in binary. The layout only needs $`s+h+1\le\lfloor\log_2 e\rfloor`$ for nonzero blocks. All word counters, products and square-root operands have polynomial magnitude in $e$. Empty boundary iterations are harmless. In [source.py](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/source.py), at depth $j$ enumerate all codes in $`[0,M^j)`$ with exactly $j$ digits, so leading zero erasures count. If the parent has code $w$, then child $i$ has code $Mw+i$. Its output is at $`g+(Mw+i+1)c'-1`$ for previous-level base $g$ and stride $c'$. This agrees with the last gate of both leaf and internal records. Level order, from deepest to shallowest, puts every referenced wire earlier. Replaying [the edge loops](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/palette.py) locates an initial matrix entry without retaining an adjacency table. Successive reachability updates and parity rows have fixed strides of four and six. A constant number of counters suffice. The longest code needs $`D\log_2(M+1)=O(\log N)`$ bits, as do addresses and exact cost arithmetic. This establishes deterministic logspace generation in the usual binary work-tape model.

## Targets on the same edges

Leave the $a$ hard edges free independently in each of the $T$ copies. Fix every other edge high. All fixed components accept, so this is a single common projection to the AND of $T$ copies of $g$. It does not depend on the receiver or on its random draw. In particular $g$ accepts all ones. Dualizing every gate swaps AND and OR, interchanges the constants and keeps each NOT. This gives the OR of copies of $`g^*(x)=1-g(1-x)`$ with $`g^*(0)=0`$. Size and error are preserved, up to two shared constants for the restriction. Exact positive size is invariant under this duality.

**Imported comparison.** Remove zero-mass outcomes. The [signed-vote theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L208) applies with $Ta$ variables and $p$ NOTs. With $`b=1024(Ta+1)K`$ it forces a positive test of size at most

```math
b(u+2+p+1)+40(b+1)^3+6 .
```

Otherwise it allows at most $`6(K-1)=T-1`$ factors. Using $u+N$ in place of $u$ as in the pin also works. The appearance of $N$ is harmless precisely because $`e/L\to\infty`$.

**Independent extraction.** I rederived the implication without assuming that transfer theorem. For a draw of the dual receiver, let $z'$ be the integer encoded by the inputs to the NOTs in topological order, padded on the left with zeros to $p$ bits, and let $y$ be its output. Any cut of $`2z'+y`$ is positive at cost at most $u+2+p$. Freeze each NOT output to the complement of its comparison bit. Compare the frozen NOT inputs from last to first, combining with OR at comparison zero and AND at comparison one. Use one for the terminal tie in an even cut and the frozen output in an odd cut. The first differing bit is correct because the preceding frozen answers agree. Thus $z'$ is increasing and the $K$ odd cuts sum to $z'+y$.

Take $`J=144(Ta+1)`$ independent draws, repeating a deterministic circuit in the exact case. With positive probability every input has at most $`E=5J/12`$ errors, since the union bound with Hoeffding gives $`2^{Ta}\exp(-J/72)\lt1`$. Fix that one list. Starting at zero, vary one new block at a time with earlier blocks fixed at no inputs. If the initial rank sum for the step is $H$, test whether

```math
\sum_{\nu=1}^{J}(z'_\nu+y_\nu)\ge H+J-E .
```

Every yes input passes. A passing no input fixes another rejecting block while increasing the rank sum by at least $`J-2E=J/6`$. This cannot happen at all $T$ steps, since $`TJ/6=J(K-1)+J/6`$ exceeds the entire rank range. Some test computes $`g^*`$ exactly. Counting the $`A=JK`$ odd cuts costs at most $`A(u+2+p)+2A^2+2`$ gates with the restrictions shared. This also checks the strict margin at the specified copy count.

As $`A,a,p`$ are polynomially bounded in $L$, the separator inequality implies $`\log_2(u+1)\ge 2v-O(\log L)=\Omega(e)`$. In the other direction, for one whole seed take the positive DNF of its accepting inputs. Monotonicity makes this exact. The AND of all seed DNFs and all padding bits costs $`O(T(e+1)2^e+N)`$ with no NOTs, hence has log size $O(e)$. Dividing both bounds by $`\log_2 N`$ gives the stated order for both receiver models.

## Verification, prior work and scope

**Before disclosure.** As a separate check on the quantifiers I allocated $`K/2^{j+3}`$ bands to finite generator description $j$, $`1\le j\le p-3`$, with $6K$ copies each. The total number of thresholds would be below $`3K^2/4`$. Capping each description's block at $`K^2/(128(p+1)2^{j+3})`$ bits retains order $`K^2/(p+1)`$ for every fixed index. This tested whether the hard table had to be found. The actual proof above checks the pinned graph and its different, single weight partition.

**What ran.** [replay.py](replay.py) extracts the pinned files by commit and checks the eleven hashes. I reproduced both parent Python suites. In the existing HOST cache I checked the manifest, dependency revisions and Frontier source fingerprint, then recompiled the three pinned Lean files and their [HOST](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean) and [stock](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Stock.lean) imports with Lean 4.38.0-rc2 at trust level zero. I used the built upstream libraries. This is not a fresh proof audit of those libraries.

* `universal_split` checks containment and splitting with an enumeration equivalence. `selected` and `address` check the recursion and address logic given the signed semantics and numerical bounds. `target_price` assumes the projection and positive hardness. The conclusion of `source_price` bounds the majorant plus padding by $`N^2`$.
* My two files use Lean 4.19.0 with [Mathlib at this revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). [Ports.lean](Ports.lean) proves `UniformCheck.cover` for arbitrary slot permutations. The theorem `UniformCheck.schedule` in [Charge.lean](Charge.lean) bounds the recursive price including padding by $2N$ from the integer schedule and $`V\le2M`$. All printed axiom sets were subsets of `propext`, `Classical.choice` and `Quot.sound`.
* The vertex numbering, projection to actual bits, signed evaluator, correspondence between code and cost formulas, space bounds and asymptotics include hand proofs. [controls.py](controls.py) tested 54,120 word-point cases, a nontranslation shuffle, all 16 two-state projections and 12 edge witnesses. I used an independent odd-cut evaluator. A spanning graph fails EVEN exactly when an odd set has no selected crossing edge. On a two-state split with one padding bit and a separate repeated-erasure example, I checked all 8,224 input rows, 890 clip nodes and 268,363 gate records. These tests inject small graphs into the pinned compiler. At 63 actual boundary lengths I checked the schedule or initial branch. I probed the first records at seven true schedule changes. I did not emit a full large circuit or test the unknown hardness onset numerically.

**Replay detail.** The [pinned host instructions](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md#checks) put stray backticks in the environment export. Use `export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"`. The script sets these itself. From the checkout root, with Lean and Lake on the path, `scratch` pointing to the existing [built HOST environment](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) and `mathlib_project` to the built 4.19 project, run

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform"
python3 -B "$dir/replay.py" --scratch "$scratch"
python3 -B "$dir/controls.py"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$dir/Ports.lean")
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$dir/Charge.lean")
```

**Prior comparison.** [Kardeş v1, Lemma 5.1 and Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives the interval method and a fixed saving near the general inversion bound. [Fathi v1, Lemma 29 and Proposition 31, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) gives constructive interval circuits and uniform grouping. [Cruz, TR26-361, p. 1](https://eccc.weizmann.ac.il/report/2026/361/) gives deterministic extraction for disjoint ORs. [Xie, Theorem 4, p. 3](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=3) provides a single family with uniform span programs and negation bounds. The [nonuniform schedule comparison](https://github.com/amcnamara/research-complexity/blob/ef957075578a11836554bd98e7e2358353ae0bdf/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md) already identifies the eventual rate. The added requirements checked here are the explicit graph on exactly the prescribed bits and the logspace source with its linear charge.

I compared the program and historical indexes, semantic and public search, source files and primary texts, using the [indexed editions](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv) for Fathi and Xie. I checked references and citations including the Kardeş arXiv and DOI entries, Andrades and the Fathi, Xie and Thompson DOIs. The graph includes S2AG CS as of 10 November 2026 with citing years from 2020, Crossref-to-arXiv through July and arXiv metadata through 25 December 2026. Some vectors were stale, recent identifiers unresolved and live access to the two Zenodo manuscripts incomplete. Priority remains open.

For [reuse](../../../../../../OBLIGATIONS.md) this verifies the specified schedule. It leaves open a superpolynomial price for one fixed deletion. Improving the order on this same bit is precluded by the positive upper bound.
