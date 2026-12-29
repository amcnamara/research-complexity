# Which copies can certify a red sink?

**Intermediate claim for lift.** In a linear-length projection with at most three occurrences per source position, almost every source bit must occur in three **distinct output records**. More locally, even three records fail a specific test if one can be ignored throughout a family of inputs. The test permits two names on a record to vary together.

## Format

Use the [ordered format](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822` and the [endpoint convention](../../../../../../CONTROL.md). Number wires from zero. Fix three input bits (most significant first), then fill out $`s=2^k`$ wires with ordered binary gates. Each gate has two $k$-bit names of earlier wires and a four-bit table. Arguments may repeat. The last six wires give $F,G$ in order. Validity requires $G(0)=0$, $`F(0)\ne 0`$ and $G(F(0))=0$. Require target validity and preservation in both directions of the existence of a red sink on every valid source pair. Edges are mutual, with $`x\to y`$ just when $F(x)=y$ and $G(y)=x$. A red sink has first bit one, an incoming edge and no outgoing edge. The argument includes mixed instances.

The target has maps $S,P$ on $m$ bits. Each has $m$ records, one per output coordinate, each containing two names of width $`w=\lceil\log_2 m\rceil`$ and a four-bit table. A name (called a field below) selects one of the $m$ coordinates of the vertex fed to that map. The layout at a given size prints each bit as a constant or a signed copy of one source position, using each position at most three times. All names must be legal on the instances used. No bound on evaluating a printed record is imposed. The lengths including both lists, constants and unused slots are

```math
L=(s-3)(2k+4),\qquad N=2m(2w+4).
```

Throughout this note $m=O(s)$, which follows on any subsequence with $N=O(L)$ by considering $`m\ge s`$ and $`m\lt s`$ separately. In particular $`w\le 2k`$ for large $k$.

## Erasing answers on unread coordinates

Take a set $D$ of coordinates and choose one map $R$ from $S,P$. Call its records indexed by $D$ deleted, retaining all other records of both maps. This is an operation on the proof. All records are still printed and charged. Require that neither name of **any** record of the opposite map reads in $D$ throughout the test family.

A target red sink has a certificate with two vertices $u,v$, a failed coordinate $j$ and first coordinate $f$ satisfying

```math
v_f=1,\qquad S(u)=v,\qquad P(v)=u,\qquad P(S(v))_j\ne v_j. \qquad (1)
```

Suppose a new instance agrees on every retained **output value** in the two middle equalities evaluated at the old $u,v$. Also fix a few **whole records** in the new instance, even if deleted. Write $a,b$ for the names in $`P_j`$.

* Always fix $`P_j,S_a,S_b`$.
* When $R=S$, also fix $`S_f,S_j`$ and the four records of $S$ indexed by the two names in each of $`S_a,S_b`$.

Then the new instance still has a red sink. Write primes for the new maps. For $R=P$ keep $v$ and take $u'=P'(v)$. Changes to $u$ lie in $D$, so $S'(u')=S'(u)=v$. The three fixed records preserve failure. For $R=S$ keep $u$ and take $v'=S'(u)$. Changes to $v$ lie in $D$, so $P'(v')=P'(v)=u$. The extra pins keep the first and failed bits of $v$ and every input of $`S_a,S_b`$ evaluated at $v$. This gives failure at $j$ on the new head $v'$. At most nine whole records suffice.

The extra pins matter. On three coordinates, indexed from zero, take $`S(x)=(x_0\land\neg x_1,b,1)`$ and $`P(x)=(x_0,0,x_0)`$. Use identical arguments for the copies of $`x_0`$ in $P$. Both choices of $b$ are valid. With $b=1$ the edge from $101$ to $111$ certifies a red sink with $j=0$. With $b=0$ the head changes to $101$ and the edge becomes a loop. There is no red sink. Although $P$ ignores the changed middle coordinate, retaining only the three failure records would miss this change to their evaluation.

## Two-record test

Write $`[r]=\{0,\ldots,r-1\}`$. Suppose an input family on an infinite sequence of sizes has the following structure.

1. There are $`\Omega(s)`$ disjoint source words (at most $s$), each with at least $c k$ and at most $k$ free positions for a fixed $`c\gt 0`$. All assignments occur independently. The assignment to each word injectively indexes an element $`A_i`$ of a common finite set $V$.
2. A disjoint set of control positions can depend on an arbitrary table $`T:V\to[8]`$ and independent demands $`d_i\in[8]`$. Their values are determined by these parameters alone. Other positions are constant. Every such input is valid and has a red sink exactly if $`T(A_i)=d_i`$ for every word.
3. For fixed $R,D$ as above, free positions occur only in target names, each in at most two distinct retained records. No retained record touching a free position contains any control literal.

**Claim.** Such a family is impossible. This extends [the two-copy restriction](../bit-two-copies/two.md#2-getting-many-grids-regardless-of-the-placement) and uses the [rectangle lemma](../bit-two-copies/filter.md#statement), both at `5ec85498ff1129683dca7d371d44de50a50c6653`. We give the restriction and certificate argument in detail because accounting by records changes the tests available on each grid.

### A common partition

Define the support of each free position to be its set of retained records. Take $`\beta=1/16384`$. Within each word, if some record contains at least fraction $`\beta`$ of the positions, designate that record and keep just the positions in it. Repeat once on the retained positions with a different record, stopping on a failed test. There are at most two designations. In each designated record a retained position occurs in the first name only, second only or both. Keep a largest class with a common pattern across its designations, losing at most a factor nine.

Thus each word has $`n\ge c\beta^2 k/9`$ positions left. After removing its own designations from their supports, every record belongs to at most $`9\beta n`$ residual supports in that word. This follows from the failed test or from exhaustion of the two records. Colour all retained records independently left or right with equal probability. A position can be used for a side if all its residual records have that colour. An empty support works for either. For each word the count on each side has expectation at least $n/4$ and variance at most $`18\beta n^2`$. Indeed the number of ordered intersecting support pairs is at most the maximum degree times the sum of degrees, and disjoint supports are independent. Chebyshev bounds the probability of a count below $n/8$ by $`1152\beta`$ for each side. Fix a colouring with at least half of the words good on both sides. Choose disjoint sets of $`b=\lfloor c\beta^2 k/144\rfloor`$ positions per side for each good word.

Each record is designated by at most a constant $`H\ge1`$ words since a record has $O(k)$ slots and each designating word contributes $`\Omega(k)`$ distinct positions. Select good words independently with probability $`\rho=1/(128H)`$. Conditional on selection, a word shares a designation with another selected word with probability at most $`2H\rho`$. Each of its chosen positions meets another selected word's designations with probability at most $`2H\rho`$. By Markov the probability that more than half of either side is lost to these meetings is at most $`8H\rho`$ in total. Discard words with either defect. By expectation we can keep $`h=\Omega(s)`$ words and $`e=\lfloor b/2\rfloor`$ unaffected positions per side of each. Freeze all other positions, setting discarded words' demands to their actual colours as functions of $T$.

### One joint test per designation

The two sides give each surviving word a grid $`[q]^2`$ with $`q=2^e`$. Every designated record now depends on free positions of its own word alone. By the common pattern, **each varying name there contains all the free bits of that grid**, hence maps it injectively to $[m]$, even with signs and repetitions. Both names may do this. All nondesignated retained records depend on at most one side of the grids once controls are fixed.

Number the varying names of each word's designated records in a fixed order, at most four per word. Sample four independent sets of indices, including each coordinate independently with probability $`k^{-2}`$ in each set. Restrict word $i$ to cells $`E_i`$ where all these names land in the corresponding sets. By injectivity and the separate sets, membership events for different cells of a single grid are independent, each with probability at least $`k^{-8}`$. The chance of fewer than $`q^2/(2k^8)`$ successes is at most $`\exp(-q^2/(8k^8))`$. Union over the words and use Markov on total set size. We can fix sets of total size at most $`16m/k^2`$ with $`|E_i|\ge q^2/(2k^8)\ge q^{31/16}`$ for all $i$.

For fixed $u,v$ use the following bit as a joint test on each designated record, evaluated at $u$ in $S$ and $v$ in $P$.

* If only one name varies, use the addressed vertex bit for that name. The other read is constant across the grid for these vertices.
* If both vary, use the **output** of the record. Its table is fixed. Both addressed bits come from the sampled sets.

Either way, fixing this one bit suffices for equality of the output. Combining the tests gives a function $`h_i:E_i\to[4]`$ per word, padding by zero as needed. Even over all vertex pairs, the number of tuples of functions is at most $`2^{32m/k^2}=2^{o(h)}`$. In particular a fixed second name outside the sampled sets never has to enter the description of a function.

### Cover contradiction

The rectangle lemma applies since $`\log h=o(q^{31/16})`$ and each grid injects into $V$. Choose its hard common table $T$. For this table a sound cover by rectangles on the two vectors of sides, with tests $`h_i`$ from such a collection and at most $h/4096$ pinned cells per witness, needs $`2^{\Omega(h\log q)}`$ witnesses. Soundness requires every accepted point to have the specified demand vector. The lemma permits that vector and the rectangle to vary across witnesses.

For every point of the product of the $`E_i`$, choose the correct demands. Save these demands, a certificate (1), every retained output at the indicated vertices and every joint test result. Pin the entire cells of all words meeting any of the at most nine records specified after (1), including deleted records. Save record indices and pin indices and values. There are $O(k)$ pins, eventually below $h/4096$. The total description costs $`O(m+h+k^2)`$ bits.

Hold the saved demands fixed. Require the pins, joint tests and all nondesignated retained outputs to match. After fixing pinned cells, the latter conditions form a rectangle on the remaining vectors since each condition involves only one side. The rectangle is determined by the saved data. Designated outputs agree by construction, and the pins ensure agreement of the entire specified records. Thus erasure preserves the certificate in the sense above, so projection correctness forces the demanded colours on every accepted point. This is a sound cover and each original point is accepted. Its size contradicts the lemma since $`h=\Omega(s)`$ and $`\log q=\Theta(k)`$.

## Realizing the test in ordered pairs

Choose an arbitrarily small fixed dyadic fraction $`\tau=2^{-C}`$ and put $`t=\tau s`$, $`\ell=k-C=\log_2 t`$. Reserve the first $256t$ wires and the last $16t$, leaving a middle interval. In the middle use $t$ selector gates. Each copies one of its two arguments, with either argument chosen for the copy in advance. The copied name can point to any earlier ordinary gate. All other middle gates are ordinary. Their two names independently range over the aligned block $[192t,193t)$ by varying the low $`\ell`$ positions. Their truth table computes XOR.

**Programming the test.** Set wire $t$ to zero and wires $`t+2^j`$ to one for $`0\le j\lt\ell`$. Use the $128t$ gates in $[2t,130t)$ as a pool. A chosen gate copies its first argument and supplies one control bit by naming $t$ or $`t+2^j`$, changing a single low position. The second argument is fixed. We need $6t$ such gates. We may forbid any $t$ target name fields in advance and ensure that no target name field carries more than one control **position**. Indeed, when choosing a new control, exclude the fields touched by earlier choices as well as the forbidden ones. At most $19t$ fields, each with $`w\le 2k`$ slots, rule out at most $19tw$ pool positions. Previously used gates cost at most $`6t\ell`$ more. Their sum is below $`128t\ell`$ for large $k$. A repeated literal from the same control can still give just two possibilities in a field.

Use $3t$ controls for a table $`T:[t]\to\{0,1\}^3`$ in the aligned block. Index its three bits by input labels $4,2,3$. At each entry multiplex bits 2 and 3 by the low input bit and select bit 4 or that result by the middle input bit. This gives the desired bit on each of the three labels. Each multiplexer uses two binary masked copies and their OR. Prepare five gates per entry just before the block and place the last ORs in the block. In the suffix multiplex a triple of demand controls for each selector in the same way, compare to its copied value and conjoin over selectors. This takes at most $8t$ gates. Denote the resulting bit on label $x$ by $`B_x`$. With constant further cost including the last six gates, use

```math
\begin{aligned}
F(0)&=1,& F(4)&=3,& F(2)&=4B_2,\\[0pt]
G(4)&=2B_4,& G(3)&=4(1-B_3).
\end{aligned}
```

Set all remaining proposals to zero and pad unused gates with fixed legal constants. The permanent edge $`0\to 1`$ gives validity. The only possible red sink is 4. It receives an edge precisely for $`B_2=B_4=1`$ and sends one precisely for $`B_3=0`$. Thus a red sink exists exactly when all three comparisons hold at every selector. This uses the [three-context test](../bit-two-copies/two.md#1-available-positions-and-a-three-context-source) with an extra layer of gates before the comparisons.

Fix the copied names of the selectors. For any ordinary gate selected exactly once, one can reopen positions in either argument, leaving the other pointing at a fixed entry $`b_i`$. For a variable address $`A_i`$ in the reopened argument program that selector's demand as $`d_i\oplus T(b_i)`$. All other selectors whose ordinary gates stay fixed get the actual triples of those gates, computable from $T$ alone. This realizes the required all-demands test, including when the two entries of an ordinary gate coincide. Only control positions and the reopened bits can vary.

## Consequence for distinct records

If $`\delta sk`$ source positions for some fixed $`\delta\gt0`$ occur in at most two records on a subsequence, take $`\tau`$ sufficiently small depending on $`\delta`$. Use the last $t$ middle gates as selectors. Choose the controls as above. Discard source truth positions, high positions of names and positions touching any target truth slot. This costs $O(s)$ since $C$ is fixed. Discard the reserved intervals and selectors and all positions touching any target record with a control literal. This costs $O(tk)$ with an absolute implied constant since at most $18t$ records carry controls. There remain at least $`\delta sk/2`$ eligible low positions in ordinary gates for large $k$.

By averaging there are at least $t$ distinct such gates with at least $`\delta k/8`$ positions in one argument, taking $`\tau`$ small enough. Select each once, fixing all other choices as in the construction. This contradicts the two-record test with $D$ empty. Therefore all but $o(sk)$ source positions occupy three distinct records. Since there are only $8m$ target truth slots, all but $o(sk)$ occupy three different records **in their names**. This gives $`N\ge(3-o(1))L`$ before counting any additional space.

## Checks

[Erase.lean](Erase.lean) proves the two certificate changes for arbitrary coordinate sets. From `lean/` with the pinned Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-leading-length/Erase.lean`. The reported axioms for `Leading.insensitive`, `eraseP` and `eraseS` are `propext` and `Quot.sound`, and just `propext` for `keep_failure`. Run `python3 -B record_check.py` here for the lost-sink example and for a test of packing two permuted reads into one record. Of 3,072 equal-output cell comparisons, 512 change both reads. These are author checks. The combinatorial proof, circuit spacing and use of the earlier [filter argument](../bit-two-copies/filter.md) remain handwritten.
