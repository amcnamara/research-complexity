# Recording the final answer forces a fully fixed outside cell

MERGE · Candidate for [the merge obligation](../../../../../../OBLIGATIONS.md). Start at [the decision model](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md). Throughout this ticket use binary AND and OR, unary NOT, and constants, each costing one physical gate. Inputs, output designations, reindexing and fan-out are free. Both levels use this basis. Write $`N=2^n`$, $`s=n^2`$. The exact outer decision accepts the set $Y$ of all truth tables of inner size at most $s$. All logs are binary unless otherwise marked. Claims hold for sufficiently large $n$.

A prefix $p$ fixes $h$ coordinates. Let $`d=n-h`$, $`B=2^d`$ and $`m=N-B`$. Take either $`h=\lfloor n/2\rfloor`$ or $`B=\Theta(n^4\log n)`$. In an exact two-party deterministic protocol, include the final answer in the transcript. A nonempty transcript cell is a monochromatic rectangle $`R\times C`$ of block patterns and outside patterns. A cylinder in $C$ fixing $q$ coordinates contains **all** outside words satisfying those $q$ prescriptions. Write $`t=\lfloor n\log n/8\rfloor`$.

**Exact global result.** If every nonempty transcript rectangle has an outside cell containing a cylinder fixing at most $q$ bits, then $`q\ge m`$. At $`q=m`$ every protocol qualifies, including one giving the same accepting trace to all patterns of weight at most $t$ with zero outside. Thus there is no nonvacuous universal recovery guarantee under the condition as written. This holds at every prefix weight. Individual rectangles and messages before the answer impose different conditions.

## Why one completion can be unique

Let $`C_j(f)`$ denote minimum charged size on $j$ input bits. Fixing some variables of a circuit with nonconstant restricted output permits ordinary constant propagation. Replace each gate made constant by a formal value, remove NOTs on constants, and at a binary gate with a constant input use a constant or its other wire. Formal constants cost no gates during this simplification because a nonconstant restricted output leaves none of them to implement. Original nullary gates were charged. In particular adding ignored inputs cannot reduce the size of a nonconstant function.

If any fixed input reaches the output nontrivially, at least its first reader disappears. For a nonconstant $a$ on the $d$ free bits with $`C_d(a)=s`$, the word obtained by repeating $a$ on every prefix belongs to $Y$. Every completion in $Y$ must be this word. A witness depending on even one prefix bit would, when restricted to $p$, give a circuit of size at most $`s-1`$ for $a$. It remains to justify the **exact** size.

### Two increments with one fresh input

For every nonconstant $f$ and a fresh bit $y$,
```math
C(f\land y)=C(f)+1,\qquad C(f)+2\le C(f\oplus y)\le C(f)+4. \qquad (1)
```
Here and below complexity uses the indicated inputs. For AND use one gate and then restrict $`y=1`$ for the converse. For XOR use $`(f\lor y)\land\neg(f\land y)`$. In a minimum XOR circuit restrict $`y=0`$. If two distinct gates directly read $y$, both disappear. If just one NOT reads $y$, that gate and at least one consumer disappear, since the result depends also on older inputs. If just one binary gate reads $y$, it cannot have both pins equal to $y$ by minimality. Its other input is independent of $y$ by acyclicity and uniqueness of the direct reader. For the output to change with $y$ at **every** setting of the older inputs, that other input must always be the neutral value. Bypassing the gate would save one. This excludes the remaining case. The proof counts gates even when subcircuits are shared.

### Reaching exactly the threshold

Use $`\ell=\log s`$, $`L=s\ell`$, and $`d_0=\lceil\log L\rceil+2`$. Among the $`d_0`$-bit points choose all those with at most $`\lfloor d_0/2\rfloor`$ zeros. There are at least $`2^{d_0-1}\ge 2L`$ such points. The set of all indicators supported there contains more functions than circuits of size at most $s$ can represent. Indeed the [consumer-pin tree enumeration](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface) gives log count at most $`L+O(s)`$. For $j$ used gates designate one use toward the output per nonroot gate, obtaining a plane tree with labels and pin choices in $`2^{O(j)}`$ possibilities. At most $`j+1`$ remaining pins have at most $`j+d_0`$ choices each. Sum over $`j\le s`$ and include the raw projections.

Take one of these indicators with complexity greater than $s$. Starting at zero, add its points one by one up to the first crossing of $s$. An exact point test takes at most $`\lfloor d_0/2\rfloor`$ inversions and $`d_0-1`$ conjunctions. One OR joins it to the previous output. Hence immediately before crossing we have a nonconstant function of cost $c$ with
```math
0\le s-c\lt d_0+\lfloor d_0/2\rfloor .
```
This walk needs no monotonicity in minimum size. It is an existence argument.

While the remaining gap is at least four, use the XOR operation of (1). No step overshoots and each consumes at least two units. Close any remaining gap by at most three AND operations. The available fresh variables suffice when $`2(d-d_0)\ge s-c+3`$. In the smaller block regime
```math
d=4\log n+\log\log n+O(1),\qquad d_0=2\log n+\log\log n+O(1).
```
Thus the left side is $`4\log n+O(1)`$ and the right side at most $`3\log n+O(\log\log n)`$. The other regime has more room. Add unused coordinates as needed. This gives the required $a$. A bound locating a size only within $`O(\log n)`$ of $s$ would not suffice for the uniqueness argument.

## The two transcript tests

On the repeated positive word for $a$, the rectangle must accept every pair in it. Keeping $a$ and varying the outside within that cell can therefore give just one possible outside input. An outside cylinder leaving even one coordinate free contains at least two. This forces $`q\ge m`$.

For the failure at $`q=m`$, any table with at most $t$ ones belongs to $Y$. To check the charge, put $`u=\lfloor\log n\rfloor`$, $`g=\lceil n/u\rceil`$. Share prefix conjunctions and negated literals to make all chunk equalities for $g$ chunks of width at most $u$ at cost at most $`4g2^u`$. Testing up to $t$ points and ORing the tests adds at most $`tg`$ gates for nonzero weight. This totals $`(1/8+o(1))s`$, and zero costs one. This uses the [supervisor's shared tests](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md#a-gate-bound-for-a-cover-of-the-table).

Let the outside party send one bit saying whether the outside is all zero. In that case the block party can answer the exact function on its own block with zero outside. All sparse patterns have the same accepting transcript. Otherwise the block party may send its row and the outside party returns the exact decision. No efficiency assumption on local computation is needed. For an ordinary implementation starting with any exact circuit of size $S$, take a fixed set of $t$ positions inside the block. Compute the OR of all positions outside this set and AND that bit into each of the selected inputs. Feed the result into the original circuit. The count is $`S+N-t-1+t=S+N-1`$. When the OR is zero both the given and the substituted word are positive. All gates are constant on the entire selected cube. The raw wires entering these masks remain available, an essential distinction for one-way cuts.

## Scope and checks

The [CSLib Frontier hierarchy](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/Hierarchy.html) uses single-value updates to approach a prescribed complexity within an additive term linear in the number of inputs. The [gate-elimination notes](https://people.csail.mit.edu/rrw/cs294-2018/gate-elimination.pdf#page=2) give background on parity. Here the smaller set of updates and two increments yield exact attainment within the available number of free inputs. The circuit arguments above are included in full. No priority claim is made.

[Exact.lean](Exact.lean) proves the discrete crossing, the padding arithmetic assuming (1), and the implications from unique outside completion to all coordinates pinned. It leaves the structural gate facts, counting and protocol translation to the hand proof. From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Exact.lean)
```

Lean 4.19.0 reported `propext` and `Quot.sound` for `crossing` and `unitSteps`, also `Classical.choice` for `fill` and `allPinned`, and no axioms for `uniqueOutside`.
