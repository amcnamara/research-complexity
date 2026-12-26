# CHECK · One NOT on disjoint pairs

**Confirmed for the assigned separation, using the external sparse seed below.** I checked [SIGN's saving.md](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/saving.md) at `77c773cf3b3473c8a9b6161e58d933cd1cc54521`. There is a fixed $`\delta\gt0`$ and an unbounded sequence of even $N$ with increasing total bits essential in all $N$ inputs. They have linear exact circuits whose sole NOT complements the OR of all $`N/2`$ products in an input partition into pairs. Every input-independent finite distribution of monotone circuits with success at least $`2/3`$ at every input needs a positive-mass draw of size greater than $`N^{1+\delta}`$.

There is one output. Inputs, constants, wires and fan-out are free. Count each binary AND, binary OR and unary NOT once in an unrestricted-depth nonuniform DAG. All ports are independent input positions. The adversary may rewrite the whole circuit. I give no verdict on the parent's upper bounds, query model or other guards.

**Independence.** I froze the test and [prior exposure](../../results/neg-check-pairs.json) at 06:51:34 UTC on 26 December 2026. Nine earlier reviews included the sparse host, weight splits, rank comparisons and amplification. I had read related reports. I did not recall having seen this paired construction. After freezing I saw a summary of the prediction while checking for authorization. I pinned the default parent at 06:55:42 UTC and verified all eight hashes. I checked the lift against two deliberate faults, replaced the whole-tree estimate by a single-path argument, and verified another way of making all inputs essential.

## External input

Write $`M(f)`$ for minimum exact monotone size and $`R(f)`$ for the minimum size cap in the randomized model above. The only substantial external lower bound used is the existence of increasing total $n$-bit predicates $`h_n`$ of ordinary polynomial size with $`M(h_n)\ge 2^{cn}`$ for fixed $`0\lt c\lt1`$ and every sufficiently large multiple $n$ of three.

Cslib Frontier's [degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107), public Lean source at `377e003c2f0a2316cacab66131eab604dc40ad76` dated 25 December 2026, gives a degree-three bipartite host for each shore size $`n/3`$. Exact monotone matching on its subgraphs takes exponential size in the shore size. The Lean statement is a promise on all-pairs edge inputs and allows nonuniform hosts.

I checked the statement and the [edge slots](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L73-L134). Give each left vertex three independent bits for its incident edges and ignore unoccupied slots. Every string now describes a subgraph. The predicate is increasing, with polynomial ordinary size by the usual bipartite matching algorithm. A monotone slot circuit wires back to the promised inputs by reading the indicated edges and setting unused slots to zero. At most polynomial overhead for representing inputs and constants is absorbed in $c$. The [HOST build receipt](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) records a successful external build. I did not rebuild it. This transfer uses no randomized lower bound on the host. The independent deductions below also apply to any seed meeting the displayed size premise.

## Why a new collision preserves acceptance

Consider a block with $b$ bits among the $n$ original bits. Write $x$ for its support and $y$ for all other inputs. At a split, the increasing parent $P$ vanishes for $`|x|\lt a`$. Set $`t=a+d\le b`$ with $`d\gt0`$. The upper child is $`U=[|x|\ge t]\land P`$. For each $`a\le r\lt t`$ the lower child $`L_r`$ agrees with $P$ on weight $r$, is zero below and one above. All children are increasing.

Partition the $r$-sets into colors so that any two different members of one class have union of size at least $t$. Different weights use separate classes. Greedily avoid the colors of already assigned sets with smaller union. If two sets differ by exchanging $j$ elements, their union has size $`r+j`$. There are $`\binom r j\binom{b-r}j`$ such exchanges. Including one spare color, each weight needs at most

```math
D=\sum_{j=0}^{d-1}\binom b j^2
\le \left(\sum_{j=0}^{d-1}\binom b j\right)^2.
```

Give each distinct unordered pair of members of one class two private port bits, labeled by those members. Also give each $t$-set a private pair with that label on both sides. The OR of the paired products is $C$. A label can occur many times, always on different inputs. A collision means both bits of one pair are on.

* Enlarge $x$ to $`x^+`$ by adjoining both labels of every collision. The upper branch is $`A=U(x^+,y)`$.
* Tag a member when it is contained in $x$ and all ports carrying its label are on. In each class of weight $r$ take the union of tagged members. Require a live tag and evaluate $`L_r`$ on this union and $y$. OR those answers into $B$.

Take $`F=A\lor(B\land\neg C)`$, absorbing the redundant copy of $A$ in the pinned expression. Both branches are monotone. The critical implication on the **whole cube** is

```math
\neg C\land B\ \Longrightarrow\ P(x,y).
```

Indeed two tagged members in the same class would turn on both ports of their common pair. Thus each live union without a collision is exactly one member, even in the empty-support case. Its child agrees with $P$ at that member. Increasing to $x$ preserves truth. Now any larger word with a collision has an enlarged support containing the old $x$ and at least $t$ elements, including when the new ports contradict their labels. Its upper branch accepts. All remaining comparisons follow from the monotonicity of $A$, $B$ and $C$.

For recovery, keep the raw $n$ bits and set every port to the test that its label is contained in $x$. This is a monotone encoding. It gives $`x^+=x`$ and $`C=[|x|\ge t]`$, the reverse implication using the equal-label pairs. Upper words read $P$ directly. On a lower true word the support $x$ itself is tagged in a class of the right weight. The implication above proves the other direction. Thus $`F`$ on encoded words is exactly $P$. The encoding is computed only in the lower-bound reduction.

**Two falsification tests.** With one raw block bit, $`a=0,t=1`$ and $`P(x,y)=y`$, take the block empty and $`y=1`$. Turn the last port of the equal-label pair on. An upper branch using just the raw block drops the answer from one to zero. For a second test take $`b=t=2,a=1`$, $`P=0`$ and both block bits on. The singletons share a class. Omit one required port from its tag, turn on just the opposite port, and leave the equal-label pair off. Both tags now fire. Their union has weight two, so the weight-one child accepts. Completing the singleton pair forces rejection. These are counterexamples to shortcuts, and the pinned lift prevents both.

## Size audit by one path

Let $`J`$ count port pairs. There are at most $`2^b`$ members and $`J\le4^b+2^b`$. Use the integer

```math
Z=100(n+1)^3 4^b.
```

The guard products, OR tree and NOT cost exactly $`2J`$. Share the products for the enlarged block at cost at most $`bJ`$ more. The tag conjunctions cost at most $`b2^b+2J`$ because each port participates in at most one such list. Cell unions and live flags cost at most $`(b+1)2^b`$, with at most $`2\cdot2^b+3`$ further gates for gating and joining the answers. The separately used encoding costs at most $`2bJ`$. All these overheads and the $`n+2J`$ inputs fit in $Z$. With $`c_r\le D`$ classes at weight $r$, use the cap

```math
S=Z+M(U)+\sum_{r=a}^{t-1}c_r M(L_r).
```

The coefficient on $`M(U)`$ is one. The upper computation reads one union of all active pairs. Neither the number of classes nor the number of collisions multiplies this term.

### Fixing the random draws

First compose the encoding with each draw for $F$. This yields pointwise success for $P$ on just the original $n$ bits. Set $`T=12(n+1)+1`$ and take that many independent draws. For any fixed input with error count $E$ we have $`\mathbb E[2^E]\le(4/3)^T`$. Thus

```math
\Pr(E\ge T/2)\le (8/9)^{T/2}\lt 2^{-(n+1)},
```

since $`(8/9)^6\lt1/2`$. The union bound fixes one list correct by majority everywhere. It uses only positive-mass draws and allows repeats and arbitrary probabilities. Share one encoding and compute majority by prefix thresholds for at most $`2T^2`$ gates. Consequently

```math
M(P)\le T R(F)+Z+2T^2.
```

A union bound on the lifted cube instead would charge the possibly exponential port count in the number of trials.

### Following an expensive child

Fix integers $`k,L\ge3`$ and let $n$ grow through multiples of $`3kL`$. Use $k$ blocks, $`b=n/k`$, $`d=b/L`$. Start a block at $`a=0`$. An upper step raises $a$ by $d$ in that block. It finishes the block if it reaches $b$. A lower step settles the weight $r$ and finishes the block immediately. In a fresh block every function satisfies the initial zero-below-zero condition. All later upper steps preserve the required cutoff. Thus a node has at most $`kL`$ remaining splits and at most $k$ unfinished blocks.

At a terminal node each block has been clipped to one weight in the original order. Earlier upper tests on that block are absorbed in the final clip. Reaching $b$ by upper steps alone gives the weight-$b$ clip. On the product of the chosen layers simulate the ordinary seed using both signs of each gate. A negative input literal on a weight-$r$ block is the test for at least $r$ ones elsewhere in that block. Swap signs at each NOT. Apply all selected clips again in order. On a mismatch a clip overwrites the prior value, so the last differing block determines the result even away from the product. This includes the two endpoint weights. The uniform polynomial bound at all leaves is eventually at most $Z$.

Here is a direct bound for the color count. In the sum defining $D$, bound the binomial partial sum by multiplying each term by $`L^{d-j}\ge1`$ and extending the sum. Then

```math
D\le \left(L^d(1+1/L)^b\right)^2=2^{\rho b},
\qquad \rho=2\log_2(1+1/L)+2(\log_2 L)/L.
```

Choose $k$ and $L$ so that $`2/k\lt c/4`$ and $`\rho\lt c/4`$. Put $`\gamma=c/(4kL)`$, $`G=\lceil2^{\gamma n}\rceil`$ and $`A_0=(TG+2)(d+2)`$. At each node choose a lower child $W$ of maximum monotone cost among the $d$ lower weights. If $`R(F)\le GS`$, then since $`2T^2\le Z\le S`$,

```math
M(P)\le (TG+2) S
\le A_0\max\{Z,M(U),D M(W)\}. \qquad (1)
```

For $h$ remaining steps and $q$ unfinished blocks use the bound $`A_0^h D^q Z`$. Take $h$ to be the number of available upper increments including all future blocks, initially $`kL`$. Each step decreases $h$ by at least one. An upper step never increases $q$. A lower step decreases $q$ by one. If the parent exceeds its bound and (1) holds, at least one of $U$ and $W$ exceeds its own bound. In particular, the factor $D$ is paid at most once per block along this path.

At the root,

```math
\log_2(A_0^{kL}D^k Z)
\le (kL\gamma+\rho+2/k)n+O(\log n)\lt cn
```

eventually. The root therefore exceeds its bound. Since no leaf does, some split must satisfy $`R(F)\gt GS`$. This argument selects a node for the entire distributional minimum. It never chooses a separate node for each draw. It also avoids counting the leaves.

There are at most $`2^b`$ lower copies in $S$. Any increasing child on $n$ bits has a positive DNF of size $`O(n2^n)`$. As $`k\ge3`$, eventually $`Z\le S\le 2^{2n}`$. Hence $`R(F)\gt S^{1+\gamma/2}`$. In particular $F$ is nonconstant, and its value at zero is zero.

## Pairing and essentiality

**Pinned construction.** Let $z$ be the $`n+2J`$ old inputs, $p$ a list of $S$ fresh bits, and $u,v$ two selectors. Give every unpaired bit its own new partner, including both selectors. Extend the OR inside the NOT by every new pair product, and OR the new partners into the output. Any partner set to one forces acceptance. With all partners zero the function is

```math
(u\land F(z))\lor\left(v\land\left(\bigvee z_i\lor\bigvee p_j\right)\right).
```

This case split proves monotonicity on the entire cube. With partners zero, $`u=0,v=1`$ exposes each old or fresh bit separately. Set both selectors to zero to expose each partner. A true $F$ input with $`v=0`$ exposes $u$, and a single fresh bit with $`u=0`$ exposes $v$. Fixing $`u=1,v=0`$ and all partners and fresh bits to zero recovers $F$. The length is exactly $`N=2(J+n+S+2)`$.

**Independent construction.** Pair $u,v$ directly. Give new partners only to the raw and padding bits. Write $H$ for the OR of the new partners and $`C'`$ for the full collision guard including $`u\land v`$. Use

```math
H\lor\left(u\land\left(v\lor\bigvee z_i\lor\bigvee p_j\right)\right)
\lor A\lor(B\land\neg C').
```

Every added collision already forces one of the first two positive terms. Thus the expression equals their OR with $`F(z)`$ even off the encoding. Setting every added variable to zero recovers $F$. At $`u=1,v=0`$ with partners zero, a single old or padding bit changes the value from zero to one. Each new partner works by itself. Either selector changes the result with the other set to one and all data and partners zero. This only requires $`F(0)=0`$. The length is two less than in the pin.

In either construction, the guard uses $`N/2`$ ANDs, $`N/2-1`$ ORs and one NOT. All gates together cost $`O(S+N)=O(N)`$. Restrict each monotone draw at the same fixed constants. Its size cannot increase, and pointwise success is preserved on all $z$. Since $`N\le5S`$ eventually, $`S^{1+\gamma/2}\gt N^{1+\gamma/4}`$ for large $S$. Taking $`\delta=\gamma/4`$ proves the required strict bound. Both lengths are even and unbounded since $`S\ge Z`$.

## Verification and limits

* **Lean.** [Replay](replay.py) checks the digest of [Lift.lean](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/Lift.lean) at the pin and runs it with [Path.lean](Path.lean) and [Padding.lean](Padding.lean) using Std in Lean 4.19.0 with trust zero and warnings as errors. The printed axiom sets are subsets of `propext`, `Classical.choice`, `Quot.sound`. The pinned `ColoredLift.total` and `recover` prove monotonicity and recovery given the abstract separation, coverage, high test and child hypotheses. My `PairPath.expensive` proves that the excessive root forces an expensive split under the local charge (1), step and block inequalities and terminal bound. `PairPadding.absorb`, `restrictCore`, `monotone` and `allEssential` prove the semantic claims for the independent selector using arbitrary coordinate types.
* **Hand deductions.** The concrete coloring and labels supply the lift hypotheses. The syntactic input partition, wire and gate counts, layer algorithm, random-list estimate, local charge, exponential comparisons, pinned selector construction and external transfer are hand arguments. The Lean checks do not formalize the entire separation.
* **Finite checks.** [controls.py](controls.py) compiles binary DAGs, traces the unique NOT through the OR tree to its disjoint products and verifies recovery and every upward Boolean edge by bit-parallel evaluation. For block sizes one through three it uses all increasing tables on the block and one additional bit, imposing the initial cutoff for every split. It adds four tests at $`b=t=4,a=3`$. The 1,078 base circuits cover 26,361,440 input assignments with multiplicity. Both deliberate faults above cause a fall. For blocks through size two, each padding was checked on 59 nonconstant cases using one fresh padding bit, with all input sensitivities and the full restriction verified. Those cases cover 3,620,864 assignments for the pinned wrapper and 905,216 for the independent wrapper. The experiment tests wiring and logic, with no inference about minimum size.

Run from the repository root

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-pairs
python3 -B "$d/replay.py"
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

### Prior comparisons

[Fathi, v1, Lemma 29 and Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) clip weights and follow costly children to obtain a gap under a weight threshold. I checked the indexed pages against the version identified in the [manifest](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). The [earlier price calculation](https://github.com/amcnamara/research-complexity/blob/c42c36dba7b491b442d17b753dddfdd876e92b11/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md) also permits a majority guard. Realizing that threshold by an arbitrary monotone subcircuit under the NOT would fail the pair requirement. The [earlier two-layer comparison](https://github.com/amcnamara/research-complexity/blob/73d0684f57618ea9e222c05d37563d0b6a1e2aaa/branches/monotone-matching-between-two-edge-count-layers.md) has an input promise. [Ikenmeyer et al., Theorem 1.3 and Corollary 1.7](https://arxiv.org/pdf/1711.01904#page=3) relate hazard-free and monotone complexity and give a linear ordinary-size comparison. Their source need not have this single paired NOT. Hazard freedom is a stronger correctness condition on the circuit, whereas this source only computes a total increasing Boolean function.

**Priority remains open.** I searched the local, program, public and semantic indexes, academic titles and web sources for one negation, disjoint pairs, monotone simulation and hazard-free complexity. I checked citation and reference records under arXiv 1711.01904 and both DOI entries 10.1145/3188745.3188912 and 10.1145/3320123, Fathi's Zenodo DOI and Kardeş's arXiv entry. The S2AG CS snapshot of 10 November 2026 covers citing years from 2020. Crossref-to-arXiv extends through July 2026 and arXiv metadata through 25 December 2026. Some vector indexes were stale. The Fathi and Kardeş records lacked resolved S2AG neighborhoods and some reference lists were empty.

**Decision for reuse.** A general nearly linear elimination bound for this paired guard fails even with pointwise randomization and unrestricted redesign. The proof leaves the optimal exponent and the polynomial elimination problem for an arbitrary first signal open. To increase this exponent by the same argument one must improve the cost per split or the number of splits while maintaining full-cube correctness.
