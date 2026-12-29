# What must connect even at unbounded physical depth

Here is a third locality-two family with a linear-size ordinary Boolean separator. At any edge of the tree chosen on the all-zero history, choose **any** $k$ data sites on the left and **any** $k$ on the right. After suitable mask and data pins, deciding whether that history is reached requires at least

```math
k-4t-\log_2 D
```

bits of deterministic communication for some pins. This tests the implementation of the observations irrespective of the algorithm that originally separated the bit. Two consequences follow.

* In an arbitrary bank of Boolean gates followed by free ternary affine mixing, almost all of the $k$ sites must be connectible across the sides when $`k\gg t+\log_2 D+1`$. The precise capacity statement below allows arbitrary gate sharing, fan-in, depth and circuit redesign.
* A bank computed by any fixed schedule of reads of data bits with $w$ bits of state needs

```math
T=\Omega\left(r\log_2\frac{r}{w+t+\log_2 D+2}\right)
```

reads when the denominator is $`o(r)`$. Even arbitrarily complicated transitions and simultaneous access to all masks for free are permitted. This refutes a linear read budget at sublinear state, sublinear probe depth and polynomial bond for such banks. The ordinary circuit is free of any read-order or space limit.

The number of data bits is $`r=\Theta(m)=\Theta(N/\log N)`$. Use [the same explicit print, exact observation and leaf conventions](proof.md#observation-and-representation-costs), with one literal per parameter. The bounds continue to apply when the circuit need only implement an equivalent membership test for the all-zero input's history on the family.

## Masks that select comparisons after any cut

Let $r$ be a power of two. Take a directed acyclic graph with $r$ input and $r$ output terminals such that any $k$ inputs and $k$ outputs can be linked by $k$ vertex-disjoint paths in some order. A linear-size such graph is a classical superconcentrator, see [Valiant, Theorem 4.1](https://www.cs.princeton.edu/courses/archive/spr08/cos598D/valiantrigidity.pdf#page=5). For clarity here is an existence proof with linear **edge** count.

At size $n=1,2$ use a complete bipartite layer. At larger powers of two use the following construction.

1. Put 32 random permutations directly from inputs to outputs. A union bound of $`4^n(3/4)^{8n}\lt1`$ shows some choice joins every two quarters on the opposite sides.
2. Link the $n$ inputs to the $`n/2`$ inputs of a recursive copy with ten independent uniform choices per input. For $`1\le j\le n/4`$ the probability that some $j$ inputs land entirely within some $j$ recursive inputs is bounded by

```math
\binom nj\binom{n/2}j(2j/n)^{10j}
 \le\bigl(2e^2(2j/n)^8\bigr)^j.
```

Summing gives less than one. Fix a good choice and its reverse on the output side. Each set of at most a quarter can be matched into the recursive copy by Hall's theorem.

3. Take a maximal direct matching on the two specified sets. Fewer than a quarter remain on each side, or else there is a further direct edge. Match the leftovers into the recursive copy and join them there. This gives disjoint paths, with no prescription of partners. There is only one recursive copy, so the geometric sum of edge counts is linear.

For fixed choices let $`x_i`$ be the bit at input $i$. Each edge $`e=uv`$ has an independent enable bit $`a_e`$. Write $`Y_i=x_i`$ at each input and $`Y_v=\bigvee_{e=uv}(Y_u\land a_e)`$ elsewhere. With output terminals $`o_j`$ and independent test bits $`b_j`$ set

```math
F(x,a,b)=\bigwedge_j\neg\bigl(b_j\land (Y_{o_j}\oplus x_j)\bigr).
```

On **all** parameter settings this takes $`O(r)`$ bounded fan-in gates and wires. All gates except the last inversion can use AND, OR, XOR with zero constant. There is no need to find paths to compute the function. The wiring used to define the family is fixed nonuniformly, independent of the representations. Listing addresses and gates costs $`O(r\log r)`$ bits.

### Compiling this circuit into the print

Use [the same clock, predecessor mask and bank tables](proof.md#encoding-the-bit-in-one-endpoint) with the following schedule. Place all data, edge enables and test bits at stage one. List the binary gates before final inversion in topological order. For gate $j$ starting at one, introduce two release registers at stage $`2j`$ and its operation at stage $`2j+1`$. A release with source $u$ has successor value $`u\land c_{2j-1}`$. Zero operands may use a zero table. Every source has stage at most $`2j-1`$. For $g$ gates use $`L=2g+2`$ and first bit of stage $L$ with successor $`c_{L-1}\land\neg B`$, where $B$ is the violation output. The final disjunction can be padded by a gate with zero if needed.

All inputs to a binary operation are released simultaneously and all three operations preserve zero on two zero operands. Thus on the canonical path each register is zero before its stage and correct thereafter. Conversely, as in the prefix construction, a mutual tail has a prefix clock of length below $L$, zero future registers and recomputed current registers. Induction recovers the canonical path, giving the sole other endpoint colour $F$. There are $`O(r)`$ registers and clock bits. Every table uses two sorted names after padding, each parameter occurs once, and the full successor and predecessor print still costs $`N=2m(2\lceil\log_2 m\rceil+4)`$ bits. All assignments are promised.

### Activating arbitrary opposite sets

Fix the transcript on all parameters zero. Use any cut and data sets $A,B$ on its two sides of the same size $k$. Choose a linkage from input terminals in $A$ to output terminals indexed by $B$. Give path $i$ a new mask $`z_i`$. Set **every** enable of this path and its output test to $`z_i`$, and all other enables, tests and unused data to zero. The selected paths have distinct terminals and never meet. After indexing the two data words in path order the bit is

```math
\bigwedge_{i=1}^k \neg\bigl(z_i\land(x_i\oplus y_i)\bigr).
```

This ties possibly many different records to a single variable and preserves the assignment with all parameters zero. Every record still depends on at most one bit, so the trits along this history still have ternary degree at most two. The masks can cross the cut freely at this stage. They are pinned before any communication argument.

[Maximum mask survival](proof.md#every-completion-pays) gives one mask setting with at least $`2^{k-4t}`$ reached diagonals, with both inactive sides fixed equal. All other entries on this restriction that reach the same history have target zero. Every deterministic protocol of cost $c$ for membership, with the answer included, places these diagonals in at most $`2^c`$ accepting rectangles. A common rectangle forces every crossed entry. Its diagonals give an identity minor of the completed bit, bounded by $D$. Thus $`k\le4t+c+\log_2 D`$. This argument quantifies over every completion, including nonsymmetric ones. No internal label is prescribed.

## A capacity test for arbitrary shared wiring

Specialize earlier responses to their all-zero-input history. Allow a joint bank as in [the shared-wire bound](wires.md#what-is-computed-and-paid-for), now of **arbitrary** depth and size. For a Boolean circuit each gate output is one bit, with unrestricted fan-out. One gate output can also have a fixed encoding in $`s_g`$ bits, including a trit in two. Inputs have a single source vertex per bit. At gate $g$ let $`c_g`$ bound the cost of communicating its output to both parties from any split of its inputs. One can always use the total argument length plus output length. No square-root hypothesis is needed. For input vertices take $`s_g=1`$.

First consider the cost of making values public. Choose two sets of vertices as follows.

* At gates in $U$ compute the output by protocol and make it public at cost $`c_g`$. These gates can be removed in tracing dependencies. Keep input vertices out of $U$.
* At gates or inputs in $V$ reveal the computed output at cost $`s_g`$. Delete all their outgoing edges in tracing dependencies, keeping each vertex itself. The two sets can be disjoint.

Assume that in the remaining graph no vertex can be reached from both $A$ and $B$. This tests reachability **before** implementing the final free affine mixing. Then

```math
\sum_{g\in U}c_g+\sum_{g\in V}s_g
\ \ge\ k-6t-\log_2 D-1 .
```

Indeed on the pinned restriction above, evaluate the bank in topological order. At gates in $U$ the split of the incoming arguments is determined publicly by the dependency graph. Run each protocol once. At every remaining gate the public arguments together with one party's data suffice. In particular each gate in $V$ can be evaluated locally and sent once regardless of fan-out. This induction restores every cut argument. At most $`2t+1`$ more bits give membership by sending partial affine sums and then the decision. Apply the communication bound. For a bank directly computing just the membership bit, the final decision costs one bit so $`6t`$ improves to $`4t`$.

For a path interpretation, split each vertex $g$ into a receiving and a sending node, with one internal arc of capacity $`s_g`$ between them. Wires run from sending to receiving nodes. Make a forward copy and a reversed copy of the split circuit. Connect each forward receiving node to its corresponding reversed receiving node by an arc of capacity $`c_g`$ for gates. Use unlimited capacity for such arcs at inputs, for the wires themselves and for a source feeding the forward receiving nodes of $A$ and a sink fed by the reversed receiving nodes of $B$. Unlimited can mean any integer above the sum of all finite capacities.

To interpret an **arbitrary** cut of finite-capacity arcs, put gates with cut bridges into $U$, and put all remaining vertices with an internal arc cut in **either** copy into $V$. The charge above is at most the cut capacity, even if both copies were cut. If a common descendant survived the indicated deletions, one could follow its two surviving dependency paths, forward from $A$, across its intact bridge, then backward to $B$, avoiding the entire cut. Thus every cut has at least the displayed capacity. A cut including an unlimited arc is large enough as the input capacities already sum to at least $k$.

By integral flow there are at least $`k-6t-\log_2 D-1`$ units of routing capacity in this doubled graph. For completeness, augment a zero flow one unit at a time along residual paths. When no path remains, reachable vertices have saturated outgoing arcs and zero incoming flow across the cut. This cut has capacity equal to the flow. Extract paths one at a time by following positive flow to the sink in the acyclic graph. Each forward output and each reverse output of a Boolean gate is used at most once in its own copy. Several paths can turn at an unbounded gate up to its bridge capacity. This is a necessary condition on the original shared graph. There is no assertion of disjointness after identifying the two copies.

## An explicit price for fixed read orders

Permit an arbitrary list of accesses to data bits with repeated addresses. The list is fixed for the history, with length $T$. Between reads $w$ bits of state suffice. Each transition can see the entire pinned mask and all constants for free, emit arbitrary values into the bank and keep the next state. Arbitrary affine combinations of the emitted trits and raw inputs are available at the end for free. Emitted values used in later transitions must pass through the state. Separate streams with fresh starts can be concatenated. This is a read bound, independent of gate counts within a transition. It applies to an implementation of all the prescribed trits or equivalent membership after the final combinations.

Take a cut with at least $`r/3`$ data bits on both sides. Write $`a=\max(1,\lceil12T/r\rceil)`$. On each side at least $`r/4`$ sites occur at most $a$ times in the schedule. Assume $`a\le r/64`$, since a larger value already gives the asymptotic read bound. Split the reads into consecutive blocks of length

```math
L=\lfloor r/(32a)\rfloor\ge r/(64a)
```

except for a possibly shorter last block. An empty schedule uses zero blocks. There are at most $`T/L\le 6a^2`$ internal boundaries.

Each surviving left site shares a block with at most $`aL\le r/32`$ right sites. Greedily choose $`r/8`$ disjoint preliminary pairs among the two surviving lists for which the two ends never occur in the same block. Indeed at each step fewer than $`r/8`$ right sites are used, with at most $`r/32`$ others excluded for the new left site. Here $r$ is a sufficiently large power of two.

Independently colour each block left or right with equal probability. A preliminary pair has all its occurrences on the intended sides with probability at least $`2^{-2a}`$, since the two lists of blocks are disjoint. One colouring retains at least $`r/(8\cdot 2^{2a})`$ pairs. Consequently **no** block sees a retained left site and a retained right site, even from different pairs. [Scans.lean](Scans.lean) proves this simultaneous selection by counting colourings, in `colorBlocks`.

Apply the mask construction to the two resulting sets. The actual linkage may permute the preliminary pairs. Only the sets matter. On the pinned restriction one party now runs each complete block, sending the state at the next boundary. For the final affine sums each party knows its own contributions and all public constants. The communication bound gives

```math
\frac{r}{8\cdot 2^{2a}}\ \le\ 6a^2w + 6t + \log_2 D +1 .
```

The ratio of $r$ to $`w+t+\log_2 D+2`$ is at most $`48a^2 2^{2a}`$. Its logarithm is $`O(a)`$, giving the stated price when that ratio grows. In particular a fixed multiple of $r$ reads with $`w+t=o(r)`$ forces $`D=2^{\Omega(r)}`$. Free access to masks is simultaneous but cannot change the scheduled data addresses.

[Beame and Machmouchi, Lemma 8](https://homes.cs.washington.edu/~beame/papers/robp-ccc.pdf#page=6) use a random assignment of query segments to obtain a multiparty simulation of an oblivious branching program on a distributional generalized inner product problem. Here two colours suffice. We restrict after the order and tree are known, let the linkage choose the matching and charge a protocol for transcript membership only. The bit is still available to the leaf through all its raw inputs.

## Boundary of the implication

For one adversarial redesign the necessary routing condition is easy to meet. A bank containing a two-input gate on every unordered data pair permits direct turns for any pairing of opposite subsets. Each gate needs a constant-size table and two addresses. This is quadratic total gate count, and even linear-size graphs can support superconcentrator routing. Satisfying the capacity condition gives no method for filling the reached matrices at low rank. Similarly the scan proof does not cover schedules that use private data to choose new addresses, or gates that reuse arbitrarily many earlier states outside the charged memory. An ordinary shared separator on this family need only evaluate $F$.

Only the block-colouring lemma is formalized here. Its hypotheses are per-pair disjointness and a bound on the combined number of blocks. The network construction, mask derivation, graph cut simulation and asymptotic conclusions are hand arguments. The axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. Use [the pinned toolchain](proof.md#formal-coverage).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-transcripts
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Scans.lean")
```
