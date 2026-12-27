# The price of opening arbitrary NOT dependencies

**SYNTH for ESCAPE · circuit.** On the same closed promise, a circuit of total size $s$ with $k$ NOTs gives one with at most $`m=2^k-1`$ parallel NOTs. Pay for copies only at positive gates that both read NOT outputs and feed a NOT. At the literal cap $`P^8`$ the general bound below fits $`P^9`$ throughout the critical range. The reverse simulation adds only $`O(m\log(m+1))`$ gates and uses $k$ NOTs. The rank selector used by ESCAPE admits a separate conversion with **no size increase**, retaining the original literal cap. I have no proof of that conclusion for arbitrary separators.

## Fixed experiment

Use the [simultaneous construction at the assigned pin](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). For precision fix one admissible set of constants, including the even core parameter $`J_0=1000\Delta`$ and the construction label order of [ESCAPE](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#model-constants-and-dependencies). At each sufficiently large integer $v$, before choosing a budget, take the lexicographically first valid labelled construction in that order, comparing adjacency lists, incidences and labels. Keep the prescribed skeleton order, socket cycles, tuple and unit trees, filler, core and request matching, and charge the first core vertex only. All circuit conversions apply to *every* admissible fixed choice. I indicate where particular labels affect a numerical upper bound.

The graph is simple four-regular with fixed positive edge expansion. There are $2v$ edges and $P=16v$ ports. A raw Alice row sets the port for the incident address tuple at each vertex, using a common bit per edge. A raw Bob word marks tuples whose selected entries in two-bit edge tables sum to the vertex charge modulo two. The private lengths are $2v$ and $4v$. Accept every superset of a row and reject every subset of a Bob word with zero error. Containment of a whole row in a Bob word is impossible by summing the equations. Other answers are free. Count each physical binary AND, binary OR and unary NOT once including producers and negated inputs. Inputs, constants, fan-out, depth and wiring are free. Circuits are nonuniform.

Write $`C_k`$ for the minimum size with at most $k$ unrestricted NOTs, $`A_q`$ with at most $q$ parallel NOTs, and $`K_a(P),Q_a(P)`$ for the respective minimum NOT counts at total size at most $`P^a`$. Use infinity for infeasibility. Parallel means no path passes through two NOTs. A **direct** dependency is a path with only positive gates internally, including a direct wire. A serial chain permits only dependencies from the immediate predecessor. General circuits can have bypasses and several direct predecessors.

## A gate-by-gate upper bound

Number the $k$ NOTs topologically. Cut their output wires $`z_i`$ into distinct formal inputs of a monotone DAG. Write $`p_i`$ for the signal entering NOT $i$ and $`N_i`$ for the set of cuts reaching $`p_i`$ in this DAG. For a binary gate $g$ let $`S_g`$ be its set of reaching cuts. Mark every binary gate in the positive backward cones of the $`p_i`$, stopping at cut wires. Define

```math
q=\sum_{i=1}^k 2^{|N_i|}\le 2^k-1,\qquad
D=\sum_{g\ {\mathrm{marked}},\ S_g\ne\varnothing}2^{|S_g|}.
```

For $B$ original binary gates the construction uses $q$ parallel NOTs and at most

```math
B+D+2(q-k)\quad\text{binary gates}. \qquad (1)
```

The construction also makes every original wire available on every word. Paths with a constant mask count in the displayed syntactic bound.

* Keep one actual copy of each original binary gate. If its set is empty this already evaluates all its restrictions. At a marked gate with nonempty set, additionally evaluate its two-input operation once for each assignment to just that set. Its children have subsets of that set, so their restricted values are available by lookup in the wiring. An exposed cut supplies a constant. Even a gate feeding many later NOTs incurs this table once. The tables are positive functions of the raw inputs.
* For each $i$ negate the entries of the table at $`p_i`$ in parallel, including a one-entry table for an independent producer. Its complemented table is nonincreasing in every formal cut. To remove a cut $`z_j`$, let $`h_0,h_1`$ be the entries for the two values after any previous substitutions. They satisfy $`h_1\le h_0`$. Use the two gates
```math
h_1\lor(p_j\land h_0).
```
  The actual earlier input $`p_j=\neg z_j`$ already exists at its original wire. The formula gives $`h_0`$ at zero and $`h_1`$ at one. The table remains nonincreasing in the unassigned bits. The $`2^{|N_i|}-1`$ internal nodes therefore cost $`2(2^{|N_i|}-1)`$ gates. No such decoded result feeds a physical NOT.
* Induct in the old topological order. All earlier actual signals agree on the current raw word, so this evaluation gives the exact value $`z_i`$. All positive computation outside the marked cones is retained once. This includes a possibly very large final computation and arbitrary reuse of intermediate signals. The proof holds at every word, hence simultaneously on both closures.

For a serial circuit $`q\le 2k-1`$ and $`D\le2B`$, recovering the [linear conversion](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/transfer.md) with only one new decoded sign required. The older [context count](https://github.com/amcnamara/research-complexity/blob/394d174e12ece181467d934db8d51f9d86337a91/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#count-only-the-contexts-that-an-input-can-see) counts breaks on a chain. Here all inputs and costs are included. [REVERSE's separate network](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md) exposes decisions for every rank too. Bound (1) keeps that last computation shared, without constructing those decisions.

### Literal caps

Use the actual number of NOTs for (1), with no change when there are none. If $k$ is a positive upper bound then $`D\le 2^{k-1}B`$. In particular

```math
A_{2^k-1}\le(1+2^{k-1})C_k+3(2^k-1).
\qquad (2)
```

For $`k\le\ell=\lceil\log_2 P\rceil`$, $`2^{k-1}\le P-16`$ at all sufficiently large orders because $P$ and the preceding power of two are multiples of sixteen and the latter is strictly smaller. Hence $`C_k\le P^8`$ implies $`A_{2^k-1}\le P^9`$ literally, even at the ceiling. More generally $`P^a`$ gives $`P^{a+1}`$ for fixed $`a\ge1`$. If $`k=\ell-t`$ this bound costs $`O(P^a+P^{a+1}/2^t)`$. At the bottom of the checked range the worst estimate still has a factor of order $`P/\log_2 P`$.

For a particular circuit it is enough that $`D+3(q-k)\le P^a-s`$ to stay at the original cap $`P^a`$, with $s=B+k$ for actual counts. In particular if the number of marked gates with nonempty set is $`O(P^{a-1})`$ and $`2^k=o(P)`$, their overhead is $`o(P^a)`$. This suffices with any fixed fractional slack. An unspecified constant times $`P^a`$ alone would not suffice.

## Converse at the exact NOT count

For $q$ parallel NOTs invert the vector of their raw monotone producers. Inputs to this inverter are existing wires, potentially correlated. Retain all original binary gates once and substitute the recovered complements. For $q=0$ use no extra gates. Otherwise let $`k=\lceil\log_2(q+1)\rceil`$, $`N=2^k`$. [Beals, Nishino and Tanaka](https://epubs.siam.org/doi/10.1137/S0097539794275136) give the optimal unrestricted NOT budget and $`O(q\log(q+1))`$ size for inverting independent inputs. The substitution works pointwise, with the same count for dependent wires.

Here is a slightly larger explicit charge avoiding any sorting theorem beyond the elementary bitonic merge. It follows the [earlier joint inverter](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md#L93-L103). Add $`N-q`$ zeros to the list. Bitonic sorting on $N$ wires uses $`Nk(k+1)/4`$ comparators. Recursively sort halves in opposite orders. In a bitonic binary sequence the ones occupy a circular interval. Comparing opposite positions puts minima in one half and maxima in the other. If there are at most half ones, the low half is zero and the other half is again a circular interval of ones. Otherwise apply the same observation to zeros. Merging costs $`Nk/2`$ comparisons, yielding the stated count. Each comparator costs two gates. Keep its inputs.

In descending order the first $N-1$ sorted bits are the thresholds of the number of ones. The last bit is zero. Use a balanced tree selecting among $N$ counts. At a depth with $j$ nodes, AND each active flag with its midpoint cut to obtain the right flag. OR these results, complement once and AND that bit with each old flag for the left flags. Exactly one node remains active. The depth costs $`j+(j-1)+1+j=3j`$ gates with one NOT. The unique leaf gives the count. Prefix ORs of the flags give all required threshold complements with $N-2$ gates. Reverse each comparator, using original inputs $x,y$, lower bit $l$ and higher bit $h$.

```math
\neg x=(\neg h)\lor(y\land\neg l),\qquad
\neg y=(\neg h)\lor(x\land\neg l).
```

Thus from total parallel size $s$ obtain total unrestricted size at most

```math
s-q+E(q),\qquad E(q)=6Nk(k+1)/4+3(N-1)+N-2. \qquad (3)
```

Set $E(0)=0$. This gives the literal exponent eight whenever $`s\le P^8+q-E(q)`$. From a tight cap the general conclusion is $`P^8+O(P\log P)`$ using the cited faster inverter for $`q=O(P)`$, or $`P^{8+\epsilon}`$ eventually for each fixed $`\epsilon\gt0`$. The same holds replacing eight by any fixed $`a\gt1`$. The unary count is optimal for general vector simulation by the $q$ separate falls in a full chain and the first-differing-NOT bound of $`2^k-1`$ falls. That lower bound alone gives no optimality claim for promise separation.

## Specialization to ESCAPE with no cost increase

Suppose $`B_0`$ intervals are selected once by the above balanced tree, padded to $N$ leaves. The original $`B_0-1`$ internal boundary tests are already monotone in the raw inputs, with their complete production cost paid. The rest of the circuit reads only raw positive computations and the final interval flags. Replace this selector with parallel NOTs on the actual boundary tests $`T_1\ge\cdots\ge T_{B_0-1}`$. The interval flags are

```math
\neg T_1,\quad T_i\land\neg T_{i+1}\ (1\le i\le B_0-2),\quad T_{B_0-1}.
```

Set padded flags to zero. For $`B_0\ge2`$ this costs $`2B_0-3`$ gates including the $`B_0-1`$ unary gates in place of $`3(N-1)`$ for the tree implemented above. With one interval use a constant. Reusing all original flags at restricted calls is crucial. This conversion never freezes a call once per endpoint. It works for arbitrary shared positive decisions and any nested raw cuts, with no assumption that a cut is a linear threshold of ports.

In particular the [supervisor rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#select-once-and-share-the-computation) and [ESCAPE's grouped variant](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#separate-directly-on-the-boundary) use this interface. Empty lists may receive rank zero with a final nonemptiness guard. Every rank, including any shared by a positive and a negative, gets the same selector flags as before. The continuation still sees the actual word. Thus every legal answer survives. For $`B_0=\lceil(D_0+1)/w\rceil`$ where $`D_0`$ counts external incidences and $w$ is the fixed window width, the parallel budget is $`\lfloor D_0/w\rfloor`$. For $w=5$ retain $`O(P^7)`$ size and hence the literal $`P^8`$ cap. The cited hand constructions give the following all-large-order comparisons.

| Hypothesis | Unrestricted budget | Parallel budget at most |
| --- | --- | --- |
| Any connected four-regular host, supervisor grouping | $`\ell-5`$ | $`2^{\ell-5}-1`$ |
| ESCAPE's core constant above, arbitrary request matching | $`\ell-6`$ | $`2^{\ell-6}-1`$ |
| Also ESCAPE's consecutive construction labels and ordered matching | $`\ell-11`$ | $`2^{\ell-11}-1`$ |

The last line concerns the label convention fixed above. The first applies without that convention. More generally $`w+2\lt a`$ suffices at each fixed $a$ with positive integer $w$, and $`2^t\beta\lt16w`$ suffices to save a fixed $t$ if $`D_0\le\beta v`$. A rounding gain of one more on [ESCAPE's subsequence](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#all-orders-other-caps-and-rounding) $`2^{j-1}\lt v\le(3/5)2^j`$ for its two bounds is separate. None yields an unbounded saving at this exponent.

## Replay

Use `python3 -B gates.py` in this directory. [Physical circuits](gates.py) compare all old wires over 34,560 input runs on 270 DAGs including 178 with direct bypasses. Ten NOTs with complete dependencies go from 90 to 5,236 binary gates, and to 1,023 parallel NOTs. The explicit joint inverter checks 131,071 assignments through sixteen inputs, including padding, and the selector comparison checks 8,256 ranks through 128 intervals. These are finite checks. The simulation and asymptotic prices are hand proofs.
