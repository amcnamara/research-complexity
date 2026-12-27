# Fix the answers at large lengths before choosing the source bound

**Candidate converse for the extra clock in [density.md](density.md).** If (3) fails, one recursive oracle gives deterministic effective joint inspection for $Y[h]$ but no nondeterministic joint absence recognizer for $D$ with a computable polynomial bounding its shortest affirmative time. This construction works even when every ordinary comparison in [answers.md](answers.md) holds. The high values of $h$ may be as large as their positions.

The task is to preserve the replies at all summary addresses through the cutoff used to accelerate $Y[h]$. A few large budgets in that range could each support an individual simulation of unrestricted matching. A bound on their maximum size would fail. We use that the first failing length among them determines all their contributions to inclusive answers for a given tester.

## Oracle and dependence

Keep [the shared input and query convention](routing.md). Use the [padded summary format](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/oracles.md#summaries-granting-the-positive-part) for **all** $Y[h]$ testers. For clarity, a valid address starting with one frames a code $E$ and binary $u$ by fields $`1^{|x|}0x`$ and pads by zeros to length

```math
 \lambda(E,u)=2^{e(E)L(u)},\qquad
 e(E)=(l+2)^3(c+b+A+2)^2.
```

Here $l$ is code length, work coefficient $c$, and the clock on length $v$ is $`A(v+2)^b`$. Use explicit tables with unary tape counts and state and symbol names of at most $l+2$ bits. The answer is one iff a legal accepting run exists on some admitted word of length at most $u$. The cap guard is ordinary and fixed. Raw bits start with zero. All malformed addresses and the empty word give zero. Every summary depends only on shorter answers since the padding dominates clock and tape bounds. A deterministic inspector writes one query and negates the reply. Its polynomial degree and overhead are computably bounded from $E$, including on false instances.

At a stage with cutoff $`P=2^r`$, $r=da$ for a fixed integer $d$, all summary computations through $P$ use queries of length at most $`r^2`$. Indeed $`cL(u)^2\le(\log_2\lambda)^2`$ and the query tape is charged, including origins and final moves. An illegal step cannot use an oversized reply. Any summary through $`r^2`$ can itself directly probe only up to $`L(r^2)^2`$, and all nested addresses are shorter. Use a fresh raw region with every address longer than $`L(r^2)^2`$. Then all inner summary calls are fixed independently of that region. They are evaluated with all other raw data through $P$ fixed. It is legitimate to query, during the construction, separate existence predicates restricted to some of the lengths in a union. These auxiliary predicates are never supplied as extra oracle bits.

## A block of possible first failures

For each $i$ make a fixed deterministic $D$ tester $`E_i`$. Use disjoint regions indexed by $i$, scale $`a\ge8`$ and slot $`0\le j\lt 2^a`$. The matching parameter and source horizon for this slot are

```math
 t_{a,j}=2^{64a}+j,\qquad n_{a,j}=N(t_{a,j}).
```

These intervals are ordered and disjoint across scales. $`L(t_{a,j})=64a+1`$. Set

```math
 s=\lfloor a^2/64\rfloor,\qquad H_0=3s,\qquad
 K=2^{H_0},\qquad m=2^{a-1},\qquad k=a .
```

In each slot there are $K$ rows. A row carries $m$ separate $k$-partite graphs with $K$ labels per part. It is successful when every graph has a full clique. A slot is successful when at least one row succeeds. A **negative** slot has no such row. Use a raw bit for each edge, for instance prefix zero, $`1^i0\,1^a0`$, the slot in $a$ bits, row in $`H_0`$ bits, graph and two increasing part indices in $a$ bits each, and both labels in $`H_0`$ bits each. Require indices in range. No marks are needed. Addresses have length $`O_i(a^2)`$ and at least $`H_0`$.

The tester accepts some admissible word at $`n_{a,j}`$ iff slot $j$ succeeds. Use the [clique layout](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/oracles.md#graphs-and-a-fixed-producer-per-target) with $`W=w(t_{a,j})`$. Require a stable sweep of $W$ blocks for each graph and one sweep changing columns in order between consecutive graphs. Check the extra requirements in the stream, since $D$ imposes only matching. In a stable sweep read the same row name, the $k$ proposed labels and zero padding. Use one pass for each pair of parts, retaining two labels and the row name for a charged edge call. Require the same row name for every graph. Use a constant tail. There is room since $`(a+1)H_0\le W`$, $`a^2\le W`$ and $`(2m-1)W\le t_{a,j}`$ for large $a$. Test the inequalities explicitly and reject smaller invalid scales. Decode scale and slot from the binary length by counters. Reject all other lengths. Only raw edges are queried. The clock is effectively polynomial and each tape uses $`O_i(a^2)`$ visited cells. This one code depends on $i$, never on the eventual slot or chosen exponent.

## Choosing a scale

Enumerate pairs consisting of a proposed nondeterministic inspector and an ordinary program for an exponent. The index $i$ names the pair. Repetitions of a pair receive distinct indices. Dovetail the exponent programs on their own $`E_i`$ codes, giving each newly finished integer output one stage in fair order. Interpret a natural output $`b_i`$ as the claimed degree, including absorbed constants. Use harmless stages advancing the cutoff when necessary. This requires no totality test. In particular a total proposed exponent is covered. Since the resulting oracle will be recursive, any total exponent computable with it is also represented by some ordinary program.

At this stage choose a fixed $d$ sufficiently large that every bound $`(n_{a,j}+|E_i|+2)^{b_i}`$ is at most $P$ for all sufficiently large $a$. Include $`n_{a,j}`$ in this budget too. Throughout this stage call a target parameter $T$ **large** if $`h(T)\ge 2^{a/2}`$, and **small** otherwise. Take $a$ even. Only finitely many tester codes can have a summary through $P$ covering a large parameter, with a bound independent of $a$. Indeed $`u\ge N(T)\ge T\ge2^{a/2}`$ gives $`e(E)\le2d`$. Take $C$ to be a computable upper bound on their number, for instance $`2^{2d+1}`$.

Set $q=4(C+1)$. Failure of (3) at degree $2qd$ gives arbitrarily large $x$ with fewer than $x$ parameters satisfying $`T\le x^{2qd}`$ and $`h(T)\ge x`$. Use

```math
 b=\lceil\log_2 x\rceil,\quad a=qb,\quad
 2^{a/2}\ge x,\quad P=2^{da}\le x^{2qd}.
```

There are consequently fewer than $`2^b`$ large parameters through $P$. We can afford $b$ binary decisions per possible large tester, and $`Cb\lt a`$. Choose $x$ large enough for all the estimates below and for every address in this region to lie above the previous cutoff and through $P$, with $`H_0\gt L(r^2)^2`$. Exhaustive search of the finite inequalities terminates. New raw bits through $P$ outside this region are set to zero.

## Locking the large answers

Keep a consecutive active interval of slots, initially the entire block. The invariant is as follows.

* Slots before the interval are fixed negative. Slots after it are fixed arbitrarily.
* Inside the interval reserve individual raw bit values. All other bits remain free, and there is a **base completion** consistent with these reservations in which every active slot is negative.
* All decisions made so far hold on **every** allowed completion, even when active slots become successful.

For each relevant $E$ take the ordered list of large $T$ covered by at least one of its summaries through $P$. Determine the index of the first such parameter admitting an error or the sentinel for none. There are at most $`2^b`$ possibilities. Binary search takes at most $b$ questions of the form “Is there an accepting path on an admitted input at any parameter in this initial segment of the list?” The same path predicate is used at a length regardless of the enclosing summary horizon. Only the tested word length is on the tester's binary track.

For each question split the active interval into equal left and right halves. Ask by finite search whether **some** permitted completion, with every left slot negative, admits such a path.

* **Yes.** Keep the left half active. Fix the right half to the witnessing completion, allowing successes there. Reserve the raw answers, of either sign, used by one witnessing path in the left half. At most $P$ probes are needed. The witnessing left half is a new base. The path remains valid on every completion respecting these bits, since every inner summary call is fixed.
* **No.** Keep the right half active. Fix the left half from the old base. It is negative. No completion of the remaining free bits can give a positive answer, since the left half is now fixed negative. The old base still works.

This preserves the invariant. In particular the global negatives are imposed only for the indicated existence test and base, never assumed on arbitrary future completions of active slots. Each decision costs one halving. There are $`2^a`$ slots to start, so at most $Cb$ decisions leave at least one active slot. Fix all but one remaining slot from a base completion. Call the survivor $j$. There is a base with all slots through $j$ negative, and any change in a still free bit of slot $j$ respects all large replies. There are at most $CbP$ reserved probes. Although only prefixes used by the binary searches were decided directly, their answers determine the first large success or sentinel on **every** remaining completion. Thus every large contribution to every summary is fixed.

## Small answers and the inspector path

Each valid summary through $P$ is now the disjunction of its fixed large contribution and the existence of an accepting path at one of its small parameters. There are at most $`J=2P^2`$ valid summaries by code and horizon counts. Process the small tests over completions keeping slot $j$ negative. Whenever possible reserve one positive path, keeping at least one base and all earlier reservations. Each costs at most $P$ further raw probes. Otherwise record zero. This zero holds for all later permitted **negative** completions of the slot. All inner summary calls are still fixed.

Pick any final base. Every slot through $j$ is negative. No earlier scale of $`E_i`$ can have a success, since this index receives just one stage and all its other regions are blank. Run the purported inspector on $`(E_i,1^{n_{a,j}})`$ by finite enumeration of its paths up to $P$ steps with the base answers.

* If it has no short accepting path, keep the base. The horizon is genuinely clean, so this already violates correctness or the clock.
* Otherwise select one real accepting path. Count every raw query by the path as protected. Choose a row in slot $j$ untouched by these queries and all reservations. This is possible since $`(Cb+J+1)P\lt K`$ for large $a$. Keep the other rows fixed as in the base.

## Change the answer at this slot alone

In the selected row plant a full clique using independent uniform labels per part and graph, with exactly the edges between selected labels in each graph. All large contributions and all small positive paths survive by construction. To treat any recorded small zero, fix the other data and hardwire the already determined inner calls. Its test rejects **every** array in this row with at least one graph missing a full clique. Otherwise that would have been an allowed negative completion of slot $j$ giving a positive answer.

Apply the [finite recombination bound](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/recombination.md#statement). A union of programs chooses the input length and one entire admissible input before following the path. On **small** parameters these choices cost at most

```math
 R=r+r^3+2^{a/2}
```

bits in total. Given the choice, the current input symbol is hardwired at each position. By the [charged configuration count](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/oracles.md#summaries-granting-the-positive-part), even for varying codes the state cost in bits is $`w_*=O(r^2)`$. In detail, tapes, extents, head positions and control at word length $v$ cost $`O((l+2)^2cL(v)^2+r)`$ bits. This is uniformly bounded by a constant times $`r^2`$ using $`e(E)L(v)\le r`$. Program depth can be padded to $4P$. A step probes at most one edge, with either sign. The needed inequalities are

```math
 s\ge 2(r+2)+5,\qquad msk\gt R+3s+m(w_*+3s).
```

They hold eventually since $`r=da`$, $`m=2^{a-1}`$, $k=a$ and $`s=\lfloor a^2/64\rfloor`$. For an effective check one may count the finite configurations explicitly. The probability a small zero changes is less than $1/K$. The union bound $`J/K\lt1`$ leaves a planting preserving all answers, discoverable by finite search. This step uses the single charge for choosing the input across **all** graphs, with no bound on how often that same input may affect the program's transitions.

The selected inspector path sees the same replies through $P$. Yet its affirmative answer is wrong because the planted row gives a source error at $`n_{a,j}`$. Keep this completion. The construction never requires guessing which nondeterministic branch will accept before fixing the base oracle. In either case freeze through $P$. Later stages cannot change any protected computation or the relevant prefix of the source spectrum. The stage search, simulations, choices of witnesses and recalculation of summaries all range over finite sets. Advancing the cutoff indefinitely and evaluating summaries in order of shorter dependencies makes the oracle recursive.

This proves the effective negative result. The same statement holds for effective joint **finite soundness**. A fixed producer prints a fixed false formula exactly when the deterministic slot tester succeeds and the fallback otherwise. Custom proofs add one bit to the horizon. If the effective joint soundness recognizer existed, the diagonal applies to the composed recognizer on these templates, with its computable degree enlarged for the transformation. The index $i$ is a syntactically readable field of the tester. In the positive direction the charged forward refutation test of a producer has effectively bounded resources, so its joint inspector inherits a computable polynomial.

There is no contradiction with [ordinary per-description time](answers.md#joint-absence). A base kept for a slow inspector can have a later successful slot. The horizon used in the argument is clean even then. The first later error need not have a computably bounded search time in the description.

## Verification boundary

[Split.lean](Split.lean) proves the half choice for two sets of slot coordinates under a witness reservation hypothesis, then the threshold search and simultaneous stabilization of a list of thresholds from the abstract split operation. In the application a state retains a base and all old decisions. The worlds are possible completions, fuel is the base-two logarithm of the number of active slots, and the witness certificate is a path's raw left probes with the right fixed. Thresholds are zero-based with an end sentinel, so they are strictly below $`2^b`$. The abstract step uses comparison to any natural number. Outside the list range a constant answer can simply keep the same state.

[split.py](split.py) used four ordered slots and a fresh invisible row per slot. All 13,312 cases kept a survivor, including 4,236 with a later success already present. In 4,864 affirmative choices the selected witness already had a success in the discarded right half. A separate control shows why forcing a negative answer from a search confined to all-negative completions would be unsafe. The second test varied 17,640 signed paths and observed pairs of rows. These are finite checks. They do not model the full oracle or prove the finite recombination bound.
