# Which deciders must share the draw?

**Frozen statement — both bounds refuted.** There is no list with the required uniform guarantee over every exact decider of the stated size. For the zero planting, every candidate list at every sufficiently large length admits one decider and one rule for which at least $`32768n`$ members fail **both** cost tests at $`i=n`$, $`a=h=1`$, $`p=0`$.

**Published scope — both bounds hold.** [The menu bound (1)](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/menus.md#L5-L17) and [its single-point specialization](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/base.md#L1-L10) at `0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb` use an inherited enumeration fixed before choosing the list. For those machines one list per planting suffices even for list-aware rules. This check addresses only the two upper bounds and the two cost tests. It gives no verdict on a converse, earlier movement, priority or later work.

## One exact decider defeats any proposed list under the literal quantifiers

Use the permitted all-zero field array. Write $`S=\lfloor 2^{\mu n}\rfloor`$, $`L=\lceil\log_2 S\rceil`$, $`Z=SL`$, $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$, $`t=\lfloor Q/\sqrt n\rfloor`$ and $`H=Q\lfloor Q/t\rfloor`$. For fixed rational $`0\lt\mu\lt1/8`$ we have $`Q=\Theta(\sqrt Z)`$ and $`H=\Theta(Q\sqrt n)=o(Z)`$.

Fix any proposed support of $`32Z\le M\le33Z`$ bits and any proposed list of $`2^H`$ distinct genuine negatives. Choose $`r=32768n`$ of them, possible since $`2^H/r\to\infty`$. Their ordered support strings are distinct. Compile a single machine as follows.

1. Copy the entire pausable forward input to the blank two-way tape, reaching the permanent marker. In paid preparation check the length against $`2^n`$ and verify zero on the complement of the support. The special length parameter and ordered addresses are constants in the finite program. A chain of states can first write their binary descriptions in $`O(n(M+1))`$ states. A fixed one-tape routine can count, compare addresses, mark cells and copy the selected bits by repeated sweeps, using finitely many tracks encoded in a fixed alphabet. Keep the original input for fallback. There is no limit on the cost of this preparation.
2. On success put the $M$ selected bits contiguously in row order in fresh space, followed by a delimiter. Enter the same start state with the head on the first bit. Use this **single actual point** on every comparison input. They all pass both checks, including YES inputs and arbitrary off-list arrangements. Each row has one straight copy, all symbol pairs are the identity, and the only exterior symbol needed by a successful scan is the common delimiter. No pins, advice, supplied length, position signal or reset are needed.
3. Recognize the $r$ selected strings by a deterministic prefix tree in the finite control. At depth $d$ a live prefix is determined by $d$ and one dictionary word extending it. Thus $`(M+1)r+1`$ states suffice, counting a dead state. Transitions use only the state and scanned bit. Advance one cell right per bit. Reject after a match at the delimiter. On any miss or failed preparation check run an ordinary exact decider on the saved input. For example it can enumerate all threshold circuits and compare each full truth table, with the chosen constant convention. It computes the rational-exponent threshold by integer powers and roots and handles malformed lengths by the ordinary convention.

Every fast rejection is sound because the zero complement and exact length identify the **whole** selected table from its mask. The fallback decides every other input. This is a fixed finite program on all lengths with one exceptional length. Its state count is $`O_\mu(nZ)=o(2^n)`$ and its alphabet is constant, so $`i=n`$ is admissible. The choice of this program depends on the proposed list. It gets no input-dependent advice. One can even fix in advance the collection of all finite programs of this form and then identify a member after the list is specified.

Eventually $`Q\gt 2^{30}n`$ and $`1\le\lfloor Q/n^2\rfloor`$. From the designated point each selected word costs $M$ moves and crosses each used physical edge once. In particular

```math
M\le33Z\lt\frac{ZQ}{2^{24}n},
\qquad
1\lt\frac{Q}{2^{30}n}.
```

There are zero heavy edges, strictly fewer than $`Z/1024`$. Count each selected word once. Their number exceeds both $`4096n`$ and $`16384n`$. The same singleton menu is legal at $`h=2`$ and gives at least $`16384n\cdot2`$ failures, violating even that strict general bound. This argument needs no distributional assumption about the list or its sampling order.

## What changes for the pinned claim

[Base](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/base.md#L21) uses the [pool enumeration](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#L26-L28) inherited from the [density argument](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#L36). In this enumeration an index $i$ names one padded description with at most $`2^i`$ states and as many letters. The [finite tables](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/tables.md#L7-L19) are for a fixed machine and depend on its transitions. The [sampling sum](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#L77-L92) charges those tables once per machine and cap. There are at most $n$ included machines and $`2^{O(n)}`$ machine-cap pairs. A size bound alone does not give that count.

The indexed list gives a uniform estimate at length $`2^n`$ for its included indices. Each fixed exact machine is eventually included at its own index. This allows the starting length to depend on the program. The refutation instead fixes the length and challenges **every** proposed list there with one member of the entire size class. It does not give a fixed machine defeating the indexed construction at infinitely many lengths. Both readings let a rule depend on the final list. The distinction is the collection of machine descriptions the list must handle simultaneously.

Here is an independent verification for the indexed reading. For the two assigned assertions alone the construction can use a balanced profile directly. It needs no additional conditions on earlier computation.

## One balanced population for every test

Now allow any fixed planting in the question. Select $`\lceil32Z/Q\rceil`$ suffix rows. They fit, since $`33Z=o(2^n)`$, and their length $M$ lies in the required range eventually. Pair each coordinate with its translate by $`Q/2`$ within its row. Give paired bits opposite mask values. The resulting cube $C$ has $`R=M/2`$ independent orientations and each mask row has weight $`Q/2`$.

Use binary logarithms. Even with free constants, padding circuits to $S$ gates bounds the YES catalogue by $`b(3b^2)^S\le2^{8Z}`$ eventually for $`b=n+S+2`$. Each gate has at most three types and two ordered wire indices, and one output is chosen. Since $`R\ge16Z`$, removing all these YES words leaves a population $A$ of at least $`2^{R-1}`$ distinct negatives for either convention. Only the draw uses $A$. Comparisons range over the entire weight profile subject to the particular pins.

I use the [product synthesis bound (2)](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md#L1-L21), with its [earlier check of the circuit and field assumptions](https://github.com/amcnamara/research-complexity/blob/2d17cb287ce806907a81627fb8c9f51b7ea3a472/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-menus/review.md). On these rows every product of allowed mask strings in cyclic blocks of width $`w=Q/4096`$ and log size at least $`M-Z/5`$ contains a YES after XOR with the fixed planting. Both gate conventions are covered. It is important that this premise is for independent block choices.

For **every** common cyclic shift, translation by $`Q/2=2048w`$ exchanges whole blocks in pairs, preserving the order inside a block even through a wrap. For one product $D$ with allowed sets $E$ and $F$ in two opposite blocks, the number of compatible choices is at most $`\min(|E|,|F|)`$ because complementation is a bijection. Multiplying the squared inequalities gives

```math
|D\cap C|^2\le |D|.
```

This variant of the [paired projection](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#L47-L63) has no loss at a seam. Equivalently, mix the first blocks of the pairs from one member of the intersection and the opposite blocks from a second. The product accepts the mixture, and both originals can be recovered. The pairing imposes no restriction on a product used in the synthesis step.

For later use, every feasible choice of at most $H$ pins on this profile has a YES comparison. The full profile has log size at least $`M-(M/Q)\log(Q+1)`$ by the middle binomial coefficient. Revealing each feasible literal reduces its size by a factor at most $Q$ by the remaining row counts. Fixing a largest class of individual block weights costs at most $`(M/w)\log(w+1)`$ further bits. The result is a product with deficit $`o(Z)`$, since $`H\log Q=o(Z)`$. Apply synthesis. Thus an already halted rejection common to the pinned comparisons is impossible.

## Which tests must be fixed before sampling?

For each included machine and cap $a$ build two collections of tests. Each test is specified by one shared table. It takes the union of products determined by short records for that table, retaining only products of log size at most $`M-Z/5`$. All binary tables and records within the respective budgets can be enumerated mathematically before the list or the rule exists. Malformed descriptions can be discarded. Membership in the test requires no test of actual menu reachability.

### Single point, no pins

Choose one witness per failing member of the proposed list. Work in offsets from each cut head, and use the interval of work sites read at the start of a step. Each interval contains zero. Select a witness reaching farthest left and another reaching farthest right. Use the first on negative offsets and the second on nonnegative offsets out to these extrema. Since there is at most one point per comparison and no pins, every word of the profile realizes both interpretations at **the same** point. This gives correct initial symbols throughout the combined interval for every comparison.

Store a slot per row and copy on each half, with two symbols in logical order per position. Pad incomplete slots. There are at most $`2aM/Q`$ slots, so at most $`4iaM\le132iaZ`$ bits. For strips cut by the two half-intervals one may simply fix the entire affected logical rows per record. There are at most four such partial strips, costing $`O(Q)=o(Z)`$. Elsewhere use the complete strips from these two descriptions. Their layout can be used even if the particular target originally had different strips. Exterior symbols on the used interval are constant over the profile. No absolute positions, gaps or exterior lengths need to be enumerated.

### Menus and pins

For each failing target fix a witness to the disjunction, once, before an auxiliary comparison. At each scanned offset its predicted symbol is a function on $C$, either constant or depending on one orientation. Evaluate these functions formally even where pins fail. Each orientation enters at most $`2a`$ sites per target, counting its two endpoints and all copies.

Consider two targets and at least $`32aH`$ differing functions on their common offsets. Distinct constants preclude agreement. At every other differing site, equality has probability at most one half under a uniform orientation. Two maps on the same bit differ on some value. For distinct bits, after fixing the other input a nonconstant binary-input map admits at most one matching value. Select sites with disjoint variables greedily. Each step removes at most $`8a`$ sites since two variables each occur at most $`4a`$ times across both descriptions. At least $`4H`$ tests remain independent. Thus the probability that this pair agrees everywhere on the overlap is at most $`2^{-4H}`$.

For a uniform auxiliary $Y$ in $C$, declare such a collision for any pair bad. There are at most $`2^{2H}`$ ordered pairs for the **fixed** witnesses. The bad fraction is at most $`2^{-2H}`$. No union over rules occurs. For good $Y$, each target whose pins hold can be assigned to one actual point of the menu of $Y$ satisfying its entire description. Within one nonempty group at that point, combine the two extreme interpretations as before. On each target interval fewer than $`64aH`$ functions need correction, by adding the two overlap bounds.

For each strip portion from these extremes use the strip's full start $s$ and tabulate the combined functions on $`[s-Q,s+2Q)`$, padded outside the interval. Use two formal masks with every first-half bit respectively zero and one. These show both values of each free bit, with the opposite order on its partner. The table costs at most

```math
(2aM/Q)\cdot 3Q\cdot 2i=12iaM\le396iaZ .
```

For this collection use each target's **own** strips and execution.

* Drop unscanned strips. Fix the rows of at most two partly scanned copies. Each fully scanned strip overlapping a designated portion fits inside that portion's stored window. Give its slot, signed displacement of magnitude below $Q$, row and orientation. The target's coordinate tells how to order the two displayed symbols. At disagreeing sites record both correct symbols.
* In any remaining fully scanned strip the combined functions are constant. Pin the target bits of every site whose own function varies, all counted among the disagreements. All other sites there have equal symbols on both values. Such a strip can now be replayed as fixed data.

Specifying these corrections, positions within the strips, row names, the original pins and all strip references costs $`O(Q+naM/Q+naH+np)=o(Z)`$. Indeed $`a\le Q/n^2`$, $`H=O(Q\sqrt n)`$ and $`Q^2=O(Z)`$. Even if several sites agree only because of the pairing, the recovered two-symbol maps are correct on both inputs **at their own coordinates**. This permits mixtures outside $C$. The formal evaluations require no additional reachable configurations.

### Both shortages give short records

Use the complete represented copies in the relevant construction. Every internal edge gets the larger of its logical coordinates modulo $w$, also for reversed copies. Let $`T=ZQ/(2^{24}i)=Zw/(4096i)`$ and $`u=Q/(2^{30}ia)=w/(2^{18}ia)`$. Choose a single shift for the record.

* Below $T$ moves some label receives fewer than $`T/w`$ crossings.
* Below $`Z/1024`$ distinct edges with at least $u$ crossings, some label has fewer than $`Z/(1024w)`$ such edges. Keep the two incident logical blocks at each of those edges in every copy. This costs less than $`2Z/1024`$ bits whatever the actual crossing counts there. Every boundary used for a remaining block is light.

At the chosen shift also keep all logical blocks meeting row ends or wrapping, and those containing the initial and terminal heads in a represented strip. Keep means fixing the full logical word across all copies. With partial rows charged separately above, the literal cost is at most $`(3M/Q+2)w+2Z/1024\lt Z/32`$ eventually. Every remaining physical block has both boundaries internal to its strip and every visit is complete, even with a halting move. The grid, block weights, marks, copy indicators and visit-list delimiters cost $`O(n+(M/w)(n+a))=o(Z)`$.

Give the local visits in order for each remaining physical block. Record the entry and exit sides, entering and landing states and a continuation bit. Even allowing two terminal flags this uses at most $7i$ bits per visit. Double charging boundary crossings bounds the two visit costs respectively by

```math
14iT/w=14Z/4096,\qquad
14i(2aM/w)u\le924 Z/2^{18}.
```

Both are below $`Z/256`$. The second calculation uses at most $`2aM/w`$ possible chosen boundaries and has no total motion assumption. With all small fields the record length is below $`Z/24`$, since $`1/32+1/256\lt1/24`$. Use unambiguous counts and delimiters and pad to a fixed length. These bounds cover the **union** of the two failure conditions with a single record per failing target.

Each logical block may now take any word of its recorded weight respecting its fixed bits and supporting the prescribed local visits on all its represented copies. These are independent block conditions. A visit starts at the indicated endpoint, follows the machine until first exit and must supply the indicated landing state and side. Between visits the copy retains its writes. There is no independence assumption about copies of one logical block.

The target belongs to this product. Any combination preserves the row weights and original pins. It therefore has a reachable point realizing the target interpretation, including for a YES or a word outside $C$. In the single-point case the extreme descriptions also hold there. In the menu case the exact maps and additional fixed bits give the required initial symbols. Follow the target on the exterior and fixed regions, and substitute the local visits in its order of handoffs. The invariant is that each substituted region retains precisely the contents after its previous local visits. Each crossing writes only on departure and lands at the prescribed next location and state. This also handles adjacent substitutions. Interior visits may last longer and inspect other cells of their complete blocks. With a permanent marker and no clock the exterior still follows the reference and never requires a new exterior symbol.

The resulting path must reject by determinism. By product synthesis the product has log size below $`M-Z/5`$ and passes the size filter defining the test. No opposite-pair equation is imposed in this replay. Each test contains at most $`2^{Z/24}`$ such products. One table covers the entire single-point failure set. One table per nonempty group suffices for a good menu comparison.

## One list, two strict counts

Sample $`K=2^H`$ distinct words uniformly without replacement from $A$. By the square bound, each test hits at most a fraction

```math
2^{1+Z/24-Z/10}=2^{1-7Z/120}
```

of $A$. For a fraction $q$ and any $r$ prescribed draw positions the probability of hitting at all of them is at most $`q^r`$ by successive sampling without replacement. The probability of at least $r$ hits is at most $`(Kq)^r`$. Eventually $`H+1\lt Z/120`$, so $`Kq\lt 2^{-Z/20}`$. For fixed machine and cap, the probability of missing either strict requirement is at most

```math
2^{(132-4096/20)iaZ}+2^{(396-16384/20)iaZ}\lt 2^{-70iaZ}.
```

The sum over the preselected machines and caps is below one. This is where the machine quantifier enters. Choose one successful ordered sample. All entries are distinct genuine negatives, and a uniform index uses exactly $H$ fair bits. The construction randomness is only a proof of existence.

The single-point rule therefore has **fewer than** $`4096ia`$ failures. For any menu rule let $X$ be the set of failing targets. For a good auxiliary comparison each of its at most $h$ groups has at most $`16384ia-1`$ members by the second collection. Each target's true pins are consistent on $C$ and specify at most $p$ orientations, giving compatibility probability at least $`2^{-p}`$. This probability is on the full auxiliary cube. It need not hold on the list. Counting incidences gives

```math
|X|2^{-p}\le h(16384ia-1)+2^{-2H}|X|
\le h(16384ia-1)+2^{-H}
\lt 16384ia\,h .
```

This proves the second strict count on the **same** list. It applies also when the upper bound exceeds the list size. No extra draw bits or union bound over menu rules, times, $h$ or $p$ are involved. The comparison uses the [local records](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/tables.md#L35-L71) and [overlap argument](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/menus.md#L19-L87) of the pin. It bypasses the earlier survivor law and the additional requirement of readable literal labels, neither of which is in the frozen question.

## Exposure and verification

I reused the CHECK session for last-bit retention, intervals, choices, joint motion, shared negatives, tradeoff, guards, families, density, persistence, common edits and the absolute menu count. I knew the field and catalogue estimates, coding, crossing and donor arguments, prefix-template synthesis, sampling and greedy agreement. I had seen the opening pool statement, filenames including the law, edges and rates, earlier reports, literature and index titles. I had not read those separate proofs during the menu review. I froze that exposure and the test of list overfitting, repeated crossings, common comparisons and strict bounds before consulting the current evidence. The machine-size issue arose in checking the union over machines.

* [Trie.lean](Trie.lean) proves the deterministic dictionary scan invariant, exact recognition, state count and preservation of the fallback answer assuming the selected masks are negatives. It also verifies the two arithmetic inequalities given the width and support bounds. The finite table can be filled by choosing any representative once for each successful transition. No choice is made at run time. The full one-tape compilation, growth estimates and link to physical moves are hand arguments.
* [Opposite.lean](Opposite.lean) proves the two translation identities and the square bound from the injective block projection and membership conditions. Instantiation on rows, record construction, replay, asymptotic estimates and the probabilistic selection above are hand arguments.
* [draw.py](draw.py) checks two support layouts across all 65,536 four-input tables each, at threshold one. Among 40 comparison cases it found 19 fast negatives, 19 other negatives and two positives. The complement test prevented three false rejections of positives. It also checks twelve exact parameter examples and 2,500 products with 1,750 wrapping cases. The miniature tapes illustrate the logic of the exceptional branch. The asymptotic parameters are separate.
* Pinned reruns of [pairs.py](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.py) and [overlap.py](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/overlap.py) included 2,430,000 products, 20,474 overlap tests and 536,238 incidence checks. [Collision](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/Collision.lean), [Projection](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/Projection.lean) and [Sampling](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/Sampling.lean) all passed. In Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, all printed theorems used `propext`, `Classical.choice` and `Quot.sound` except `both_costs`, `translate` and `twice`, which used just `propext` and `Quot.sound`.

For the comparison of charged resources, the [earlier tape trie](https://github.com/amcnamara/research-complexity/blob/0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-continuations/trie.py) places a dictionary on the tape. The counterexample uses finite control for the tree as in the [finite dictionary representation of Daciuk et al., p. 5](https://aclanthology.org/J00-1002.pdf#page=3). The distinction matters because the exceptional program pays for that control in its state count. After the freeze I checked program, local and public index entries for tries, one-tape MCSP and finite-language state complexity. The academic snapshot was S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv of 2026-07. The preprint `cs/0007009` and journal DOI `10.1162/089120100561601` searches each showed 31 indexed citing records and no indexed references in this partial graph.

## Reproduction from the repository root

Use the prebuilt sibling Mathlib dependencies.

```sh
set -eo pipefail
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-check-draw
p=0cc3d29e6d1d54d4f7c02dbe363d51be991fb8bb
a=$p:$r/tickets/tape2-layout-draw
python3 -B "$d/draw.py"
for f in pairs.py overlap.py; do
  git show "$a/$f" | python3 -B -
done
export LEAN_PATH=$(printf "%s:" "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)
run_draw_check () {
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$@")
}
for f in Trie.lean Opposite.lean; do
  run_draw_check "$PWD/$d/$f"
done
for f in Collision.lean Sampling.lean Projection.lean; do
  git show "$a/$f" | run_draw_check --stdin
done
node graph/github_math.cjs "$d/review.md"
```
