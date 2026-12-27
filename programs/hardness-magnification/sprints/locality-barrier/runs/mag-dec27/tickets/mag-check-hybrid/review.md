# Checking the cost of exact block recovery below three gates per row

**Confirmed for the assigned model.** For fixed $`0\lt\delta\lt1`$, at most $`(3-\delta)N`$ ordinary binary AND and OR gates imply

```math
Q=\Omega_\delta(T\log_2\log_2 n).
```

I checked [the pair bound (4)](../mag-charge-hybrid/pairs.md) and its [model and sampling input](../mag-charge-hybrid/sampling.md) in `mag-charge-hybrid` at `0345c16cba57bc4415808b39d9eb3345cea0df74`. This is a statement-only CHECK under `cost`. The argument below uses a common family even in the matching deficiency case. It also gives different proofs of the marking estimate and of enough simultaneous partner choices.

## What is recovered

Let $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log_2 n)`$, $`L=N/B`$, $`t=\lfloor s/32\rfloor`$ and $`T=Lt`$. Logs are base two. Each inner binary AND or OR, unary NOT and constant costs one. Inputs, output designation, wires and fanout are free. Let $Y$ consist of the truth tables on $n$ variables computable at cost at most $s$. Let $`P_i`$ be its restriction to prefix block $i$.

The deterministic acyclic outer circuit decides membership on every input. In addition to ordinary AND, OR, NOT and constants it has $Q$ arbitrary one-bit gates of unrestricted arity and nesting. The count charges each physical gate once, with unrestricted sharing. The fixed lists use $`d=o(N)`$ distinct actual outer wires. Knowing these $d$ bits recovers every list, even with repetitions and extra information. Each list is local and decodes its block exactly when in the projection, and reports absence otherwise. Thus the joint observation $C$ is injective on $`\prod_i P_i`$. This includes tuples rejected by the global decision. Each block can use a different inner witness. No step uses the decision bit.

**Exposure and adverse test.** Before seeing the pinned argument I had reviewed the deterministic affine, depth, error, randomized De Morgan, capped cut, balanced affine, menu and incidence projection questions. I knew the sparse patches, single-exit comparison, XOR incidence example and the earlier comparison with forcing below $`(2-\delta)N`$. I did not recall a proof of this bound. The frozen test tried sharing and free signs in place of XOR, sparse global answers, very slow decay of $`d/N`$ and controls affecting many blocks. In particular I looked for inputs where choosing the varying positions after fixing the answers would invalidate the count. The freeze and revision are recorded with the result.

## Graph used for all answers

Cut the inputs to all $Q$ arbitrary Boolean gates and keep their outputs as formal sources. Two inputs with identical actual answers use the same setting of these sources, even for nested gates. Carry complements as pin or output signs. Repeated predecessors with either choice of signs reduce to signed wires or constants. Simplify in topological order, without specializing any answer. Keep a single incoming pin on each of $d$ terminal copies. Write $S$ for the original AND and OR count. Simplification leaves at most $S$ ordinary binary gates. Setting a raw bit to force its signed pin to zero at AND or one at OR fixes that gate regardless of its other pin. XOR has no such prescription.

In the resulting acyclic graph take a maximum matching of size $M$ from raw sources to adjacent binary gates. A two-raw gate is an undirected edge on the raw vertices and a one-raw gate a stub. A component with a stub can match the root to it and every other vertex to its incoming spanning-tree edge. On a cycle use cyclic orientation, including a parallel pair, and extend into the attached trees. Every remaining component is a stub-free tree short of exactly one match.

If $`N-M\ge\delta N/4`$, discard trees with direct raw observations. At most $d$ are lost. For large $n$ at least $`\delta N/8`$ remain. A leaf has one ordinary use, blocked by prescribing its neighbor. An isolated vertex needs no prescription. These give disjoint singleton units, with no intercept, simultaneously for all answers. The singleton count below suffices.

For $`M\gt(1-\delta/4)N`$, delete the other pin of each matched gate to obtain $G$. Label the deleted pins individually. Their tails may coincide. Each has its own raw controller on the kept pin.

### Marking before pruning

For source $i$ let $`R_i`$ contain all labels with tails reachable in $G$, including zero-length paths. For a vertex $v$, let $`R_i(v)`$ consist of the labels in $`R_i`$ for which every such path passes through $v$. Include the empty set. This family is laminar. Two dominators of the same tail occur in topological order. A path avoiding the earlier one to the later one could be extended to that tail, so the earlier one dominates the later one.

Mark labels independently with probability $`p=\delta/256`$. A source is bad if some member containing all its reachable marks misses more than $K$ reachable labels. In (5) the maximal candidates are disjoint, with at most one larger than half of $`R_i`$. The small ones can be charged to the event of no marks or to a particular marked label in the unique candidate containing it. The bound follows since at least half the labels must then be unmarked outside it.

An alternative bound avoids summing over candidate sizes. Choose an integer $`u\ge1`$ with $`2(1-p)^u\le\delta/256`$ and put $`K=2u`$. Only $`|R_i|\gt K`$ matters. Take the members missing more than $K$ labels and add all singletons. Each now misses at least $`2u`$. Split $`R_i`$ into two parts of size at least $u$ without splitting any of these members. Indeed, among unions of maximal members of this family with total size below $u$, choose one with the greatest cardinality. The empty union is allowed. Adjoin any remaining maximal member. The result has size at least $u$ by maximality of the first choice, and its complement has size at least $`2u-(u-1)`$. The maximal members partition the labels by laminarity and the singletons. Badness requires one entire side to have no mark.

Thus the expected number of bad sources and the expected number $Z$ of marks are each at most $`\delta N/256`$. Markov and a union bound give a common choice with both at most $`\delta N/32`$. No independence across sources is required.

### Counting once and restoring paths

Add one terminal per marked tail occurrence and write $`D=d+Z`$. Prune to ancestors of these $D$ terminals **only for counting**. Suppose $A$ raw inputs and $`s'`$ binary gates survive, with $`m'`$ of these gates missing a pin. There are at most $`2s'-m'+D`$ incoming pins. Reserve one exit for each surviving raw input and gate. The surplus bounds every branch, even at formal sources, whose exits were all left in the surplus. Also $`s'-m'\le S-M`$.

Follow each used input to its first branch or terminal. This gives at most $`S-M+2D-A`$ owners. Pair greedily at each common owner, leaving odd leftovers aside. Use every unused input singly. The number of disjoint units is at least

```math
N-A+\frac{A-(S-M+2D-A)}2
=N-\frac{S-M}2-D
\ge \frac{3\delta N}{8}-D.
```

Even after discarding units meeting a bad source, at least $`\delta N/4`$ remain once $`d\le\delta N/16`$. This is the only eventual upper bound on the observation density needed in either case.

For a pair, intercept at the first common vertex on the two paths to the owner. Only an ordinary gate can be that first meeting, since sources have no predecessors and terminals have only one. Every terminal path from the pair passes through this vertex. All such paths survived pruning. A path to a marked tail extends to its new terminal, so the intercept dominates every reachable marked label. An unused singleton reaches none. Hence each retained source reaches at most $K$ labels avoiding the intercept in the **unpruned** graph, using no intercept for singletons.

For a unit with raw set $U$, prescribe the forcing bit at every controller outside $U$ of these escaping pins. There are at most $`2K`$ prescriptions. Each controller is matched only once, so shared prescriptions agree.

Now compare inputs differing only on selected unit sources, with controls respected and all answers and selected intercepts equal. A differing observation traces back through differing predecessors to a differing raw source, by acyclicity. The resulting path avoids the intercept of its unit. Every vertex of that path is reachable from $U$ in $G$ avoiding the intercept, by induction along the path.

* A kept edge extends reachability.
* On a deleted edge with controller in $U$, start anew at that raw controller and use its kept edge to the same destination. It suffices for the controller to be reachable, even if its two values agree.
* On a deleted edge with outside controller, the induction hypothesis puts its tail among the escapes. Its destination is forced, contradicting difference.

This would reach an observation without the required intercept, also impossible for an unused singleton. This checks crossed controllers and paths through pruned regions. In the tree case the forced leaf gate already gives the same conclusion. The argument compares true answer strings only.

## A common product of block words

A unit asks for stars at its own sources and specified constant colors at its controls. There are at most $`2K+2`$ distinct positions per request. A random binary affine map of the full address into a constant number of bits separates any one request with probability at least half, by bounding pair collisions. Color the image points independently and uniformly with the three symbols. Averaging gives one coloring satisfying at least $`\eta N`$ units in either case, where

```math
\eta=\frac{\delta}{16}\,3^{-(2K+2)}.
```

Every successful control lies outside every successful source set, even for a control used in many blocks. Set stars initially to zero. A hardwired color lookup and ordinary parity circuits cost $`O_\delta(n)`$ gates. No selection depends on the answers.

Let $`a=\lfloor\log_2 n\rfloor`$, take a power of two $`sa/512\le h\le sa/256`$ and let $w$ be the largest power of two at most $a$. In each block permute suffixes by an invertible binary affine map. The slice consists of the $h$ positions with the first $`m-\log_2 h`$ transformed bits zero. Replace the background arbitrarily there and independently toggle at most $t$ positions elsewhere.

To witness a block, ignore the actual prefix and hardwire the desired one. The affine operation and slice test cost $`O(m^2)`$. For high addresses of the word on the slice, partial conjunctions and shared negations give all $`h/w`$ indicators at cost at most $`2h/w+O(\log n)`$. Group by the full chunk of $w$ bits, paying at most $`h/w`$ OR gates. At most $`2^w\le n`$ groups contribute to $w$ outputs at cost at most $`nw`$, followed by low-address selection in $`O(w)`$ gates. Empty groups require no separate constants. Eventually $`m\le5a`$, so precomputing all suffix chunk indicators costs $`O(n)`$. Use at most four AND gates per toggle and one OR per toggle, allowing a constant for the empty case. The final choice and complement cost a constant. With all constants and unary gates paid, the total is at most

```math
3h/w+5t+O_\delta(n\log n)
\le 23s/128+o_\delta(s)\le s.
```

This proves the needed block inclusion even when the same block supports both types of variation.

## What survives after paying for intercepts

Choose independent uniform invertible affine permutations by block. Each row has inclusion probability $`q=h/B`$. Two distinct rows have joint probability at most $`q^2`$. Within one block the permutation sends them to uniformly distributed distinct positions, since its linear part sends any fixed nonzero difference uniformly to all nonzero differences. Across blocks use independence.

If at least $`\eta N/2`$ successful units are singletons, some slice choice captures at least $`\eta Lh/2`$ of them by expectation. Vary these bits freely. Equal answers imply equal observations, so injectivity gives $`Q\ge\eta Lh/2=\Omega_\delta(T\log n)`$. This also verifies the application of (1) to the deficient matching.

Otherwise orient at least $`\eta N/2`$ successful pairs as head and partner. At least $`\eta L/4`$ blocks contain at least $`\eta B/4`$ partners apiece, since all sparser blocks together contain at most $`\eta N/4`$. Fix one dense block with $r$ partners and put $`\mu=rq\ge\eta h/4`$. Before dropping partners on slices the number of heads on slices has variance at most $`\mu`$ by the two-row bound. The expected drops are at most $`rq^2\le h^2/B=o(h)`$, verifying the two estimates in the parent.

For a direct test count only usable pairs $`Z_*`$ with head on its own slice and partner off. Each survives with probability at least $`q-q^2`$. Two surviving pairs must have two distinct heads on slices, so

```math
\mathbb E Z_*\ge (1-q)\mu,\qquad
\mathbb E Z_*^2\le rq+r(r-1)q^2\le\mu+\mu^2.
```

For $`z=Z_*/\mu`$ these bounds give mean at least $`15/16`$ and second moment at most $`17/16`$ once $`q\le1/16`$ and $`\mu\ge16`$. The pointwise inequality

```math
4z-2z^2-1\le \mathbf{1}_{\{z\ge1/4\}}
```

gives probability at least $`5/8`$ of at least $`\eta h/16`$ usable pairs. By expectation one common slice choice works in at least $`\eta L/8`$ blocks. Counts in different partner blocks may be dependent.

Keep all usable pairs entering these good blocks. For $P$ retained pairs vary the $P$ head bits independently and toggle exactly $t$ surviving partners per good block. Keep all other positions at background, including controls on slices. The selected positions are disjoint. Write $`j=\lceil\eta h/16\rceil`$, eventually at least $t$. The joint observations distinguish all choices. Their values are determined by the true answers together with one bit per pair, even if some intercepts coincide. Thus

```math
2^P\binom{j}{t}^{\eta L/8}\le 2^{P+Q},\qquad
Q\ge\frac{\eta Lt}{8}\log_2\frac{\eta h}{16t}
=\Omega_\delta(T\log_2\log_2 n).
```

Indeed each factor $`(j-i)/(t-i)`$ for $`0\le i\lt t`$ is at least $`j/t`$, and $`h/t=\Theta(\log n)`$. The head choices cancel the full intercept capacity. No multiplication by a count of possible graphs, fixings or blockwise answer assignments is needed.

## Dependency, comparison and limits

I also checked why [the sampling argument](../mag-charge-hybrid/sampling.md#concentration-for-any-one-fixed-family) can handle restrictions that depend on fixed answers. Its tables use $`J=\Theta(n^2)`$ bins per block with a sufficiently small leading constant, bin length $`D_b=B/J`$, and $`r_b=\Theta(\log n)`$ layers. Choosing the parity of $`\log_2 r_b`$ appropriately makes each layer a square grid. For fixed control cap $k$, the bin seeds, walk and data use a bounded number of chunks of at most $a$ bits. Their grouped lookup costs $`O_k(J)+o(s)`$, and evaluating a selected bin takes only polynomially many gates in $`\log n`$.

For a fixed family of disjoint restrictions, the conditional increment in the number of color matches at one bin is a centered sum with fixed weights at most one. Independence on $`2(k+1)`$ positions gives pairwise independence for the affected indicators. Disjointness bounds both conditional variance and maximum absolute jump by $`D_b`$. With $`M_b=LJ`$ bins, losing a fixed fraction of $N$ needs a linear fraction of the $`M_b`$ increments to be downward jumps of order $`D_b`$. Conditional Chebyshev and the union bound on jump indices give an exponent of order $`M_b\log D_b=\Theta(T\log n)`$.

The eight moves agree with [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). Laziness makes the spectrum nonnegative and bounds the mean-zero norm by $`(1+5\sqrt 2/8)/2\lt1`$. At positive target density, deleting targets and then stepping contracts the full norm by a constant factor below one, by Cauchy–Schwarz on the surviving support. Discarding the last layer in each bin supplies the needed step. A linear fraction of the layers remain dense because the matches occupy a positive fraction of all rows. The entropy cost of allowing a sufficiently small fraction of visits is smaller than the contraction exponent. This gives room for a union bound over all $`2^Q`$ strings when $Q$ is a small enough multiple of $`T\log n`$. The resulting cube is common, and hiding different visited bits for different strings is valid by bounding each image separately. The verdict here requires only the common singleton case proved above.

The first branch count has a fixed-output antecedent in [Zhang v1, Section 4.1](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8). The added issues here are deleted pins, simultaneous controls, and recovering an entire product. The earlier XOR incidence construction fails the forcing test. The local semantic and academic comparisons are limited by partial computer science coverage in the 2026-11-10 Semantic Scholar snapshot, arXiv through 2026-12-25 and Crossref through July 2026. The Hoory–Linial–Wigderson DOI resolved locally. The Zhang Zenodo record did not, so I checked the linked version directly. Priority remains open.

**Boundary.** This verifies the assigned exact projection cost only. The proof needs injectivity on the product. A decision wire by itself gives no such implication. With unrestricted one-bit queries that decision alone can even be a single answer. The verdict excludes larger ordinary bases, sharpness and the separate relaxation.

## Replay and coverage

From the checkout root run

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-hybrid
python3 -B "$ticket/checks.py"
file="$PWD/$ticket/Hybrid.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
```

[Finite tests](checks.py) covered 7,290 graph and matching combinations on three raw sources, one formal answer and three binary gates. The 36,450 owner tests and 174,960 restoration tests passed, including repeated tails. Omitting outside controls allowed extra reachability in 38,124 cases. A crossed signed example also fails if the answers are ignored. All 652 partitions tested with seven labels and all 1,960 two-block affine counts passed. These examples test finite inequalities and failure modes.

[Lean](Hybrid.lean) with Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` for all five lemmas. `splitLabels` proves the partition given laminarity and size assumptions. `restore` and `joint` prove path restoration and agreement of observations given the matching, cut, forcing and descending-difference hypotheses. `manyPartners` proves the uniform finite probability bound from the two normalized moments. `cancelHeads` proves the finite count given injection and determination. The circuit reductions, existence and counts of units, sampling and moment hypotheses, inner synthesis and asymptotic estimates were checked by hand.
