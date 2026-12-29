# Constant probes on generated operands

**Candidate for [circuit](../../../../../../OBLIGATIONS.md).** In the [per-output model](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes/local.md#domain-and-comparison), require the probe implementation to be correct only on pairs arising at a gate. Then **44 fixed other rows per output suffice**, even with sparse simultaneous errors. The linear lower bound for [arbitrary pairs](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes/adaptive.md) fails. The operation itself remains equivariant on every pair of Boolean columns.

The idea is to build all matching restrictions of one partially written description. For every subset of coordinates only one pattern per field can be live. A new match is the conjunction of a singleton match and the match after deleting that singleton. On generated columns every choice of singleton gives the same result. On arbitrary columns we take the conjunction over **all** choices. This is where the two query guarantees separate.

## Quantifiers

Use the [forced-colour domain](../../../../../../CONTROL.md) at locality two, with $`V=\{0,\ldots,m-1\}`$, $`m=2^w\ge4`$, $`I=V\setminus\{0\}`$ and $`n=|I|=m-1`$. The ordered print has the header of $w$ ones, a zero and the $w$ bits of $`m-1`$, then the successor and predecessor lists. Each record has two arity bits, two ordered $w$-bit names and four truth bits, using zero padding. Thus $`N=2w+1+2m(2w+6)`$. Regard the two records at each coordinate as sixteen fields in print order, twelve single bits and four whole names, including padded zero names. Let $D$ be all promised prints. No extra record or advice is added.

A coordinate permutation fixing zero renames the outputs and re-encodes every used name, preserving slot order. This conjugates both proposals, preserving source, mutual edges, endpoints, colour and mixed cases. On columns use $`(\pi a)(x)=a(\pi^{-1}x)`$. Raw bit columns and constants are exact terminals. NOT is exact. Each commutative binary operation for AND or OR commutes with every such permutation. There is no requirement that renaming take a raw name bit to a raw bit.

Pay once per physical AND, OR or NOT, with arbitrary sharing, cancellation and redesign. A circuit simultaneously generates its columns in any topological order. A hit is a local disagreement with the ordinary operation on the two **approximate** operands at that row. Every binary application errs somewhere. Every row has a witness of size at most $`18m+1=o(N)`$. For any size $s$ the number of rows hit is at most

```math
4m^2+14m+12+16s(2^{m-1}-1)+\left\lfloor\frac{s}{m+1}\right\rfloor . \qquad (1)
```

This is $`2^{o(N)}`$ at every sublinear budget. The bound allows exponentially many hits in $m$. We do not claim polynomial simultaneous sparsity.

For each operation and requested print the implementation receives its two local bits and reads both operand bits at each additional address. It gets no gate number, state, history, certificate or promise-recognition oracle. It works for every circuit of **any** size. Both inputs of a gate can have arbitrary earlier uses. The query sets may break symmetry, just as the earlier adaptive algorithm could. Only correctness on generated pairs is promised for the short implementation. A second, slower implementation evaluates the total equivariant operation everywhere.

## Actual addresses

We give the injection into $D$ explicitly. All addresses are in the easily tested region where the predecessor is zero or the successor has only nullary records. Every such promised row has just the edge from the origin to its successor. All addresses below have this edge and are promised. The two collections are $T$ for control and base storage, and $W$ for matches.

For $`i\in I`$, there are 26 distinct ordered essential records using only $i$ and zero. These are two constants, four unary records and ten essential binary tables in each of the two slot orders. Order these symbols by arity, then names in the **role** order self before colour, then table. Exactly thirteen have value one at the origin. When using one common symbol across $I$, substitute each row's own index for self.

### Match rows

For each field $h$, nonempty $`U\subseteq I`$ and pattern $f$ on $U$ with values in the field alphabet, use a row $`W(h,U,f)`$. Set all predecessors to nullary zero and all successor outputs indexed by $`I\setminus U`$ to nullary zero.

* For a bit field use $`S_0=\neg x_0`$. Use the first 24 symbols other than nullary zero in pairs, one pair per bit field. At each $`i\in U`$ use the symbol for the desired bit $`f(i)`$.
* For a name field use $`S_0=1`$. Pick the first four essential binary tables in bit-string order, one per name field. At $`i\in U`$ use that table with ordered names $`(f(i),0)`$ for a nonzero value, and $`(0,i)`$ for zero.

These are unambiguous even for a singleton or for all requested names zero. Each is equivariant as an address construction. There are $`12(3^n-1)+4((m+1)^n-1)`$ possible addresses here. We never list them in order to answer a query.

### Token rows

Write the following four fixed probes as $`A,B,A_0,B_0`$.

* At $A$ the successor is constant $`e_0`$, $`P_0=0`$ and $`P_i=y_i\land\neg y_0`$ for $`i\in I`$. At $B$ change those tables from $0010$ to $0001$ in the same slot order $`(i,0)`$. At $`t_i`$ make just the change at $i$.
* At $`A_0`$ the successor is zero at colour and one elsewhere, and the predecessor is zero. At $`B_0`$ change just $`P_0`$ to the unary copy of colour.

Their predecessors vanish both at zero and at the constant head. Only $`A_0`$ uses all zero predecessor records.

### Other control and base rows

These use nullary zero predecessors. There are nine fixed control bits, thirteen bits per coordinate (pending and twelve data bits) and four relations on $`V\times V`$ for the name fields. Allocate them as follows, using field order and the indicated orders of roles.

* We need $`9+13+4=26`$ fixed rows, counting index zero and the pair $`(0,0)`$. Take $`S_0=0`$ or $`S_0=x_0`$ with each of the thirteen common symbols of value one at the origin. Remove $`A_0`$ and add the constant all-ones successor. For the first three controls reserve the pairs of colour and common rules $`(0,\neg x_i),(x_0,\neg x_i),(x_0,1)`$, in that order. Assign the remaining rows in the listed order to a flip bit, five phase bits, the thirteen bits at zero and the four relation bits at $`(0,0)`$.
* For each $`i\in I`$ take $`S_0=\neg x_i`$ and each of the 26 common symbols. The first 25 suffice for thirteen bits at $i$ and four layers of the pairs $`(0,i),(i,0),(i,i)`$.
* For distinct $`i,j\in I`$ take implication in order $`(i,j)`$ for colour. Use the first four common symbols for the four layers.

All successors here are nonzero at the origin. The colour record separates the classes, with the all-ones exception distinguished from the name match rows by the absence of binary records. This gives disjoint injections closed under renaming. Including the token probes, $`|T|=9+13m+4m^2+4+n=4m^2+14m+12`$.

## A total equivariant law

Call a column positive if its first three controls read $010$. The five phase bits encode ready, sixteen successive writes and active by the numbers zero through seventeen in binary, most significant bit first. At every binary gate write $010$ on the first controls, complement the ordinary answer on the flip row and write zeros on the token rows. The following steps determine all other bits.

An instruction requires exactly one positive operand $a$. The other column $u$ must have neither $010$ nor $101$ on the three controls. Its four token bits in order $`A,B,A_0,B_0`$ must be $0100$ or $0001$. In the first case the selection mask at $`i\in I`$ is $`u(t_i)`$, and zero at colour. In the second case select just colour. Write $`g=0`$ for AND and $`g=1`$ for OR.

| Old phase | Operation | New phase and update |
|---|---|---|
| Ready | OR | Copy the data and name relations. Replace pending by the selection mask and move to the first write. |
| Write field $h$ | Either | At each pending coordinate overwrite the indicated bit by $g$ or the indicated name relation row by the selection mask. Copy everything else. On the last write clear pending and become ready. Otherwise advance one field. |
| Ready or active | AND | Copy the base including pending and become active. This is a launch from ready and a continuation from active. |

If the instruction requirements fail, the phase is invalid, or the table has no applicable step, reset to ready with a zero base. This rule also specifies the update for malformed masks. No global mask test is made.

**At a match row** keep the ordinary gate result unless the new phase is active. In an active output write the following.

1. For a singleton compare the stored bit at the indicated coordinate to the requested bit, or read the relation cell for the requested name.
2. For larger $U$ write zero at launch. On continuation write
   $`\bigwedge_{i\in U}\big(a(W(h,\{i\},f|_{\{i\}}))\land a(W(h,U\setminus\{i\},f|_{U\setminus\{i\}}))\big)`$.

**At any row outside both collections** keep the ordinary answer except on a continuation. Then flip it precisely when all sixteen fields at colour match the base in $a$, and the sixteen match rows for $I$ with patterns taken from the requested print all read one in $a$. Compare names by the indicated relation cell. Padding counts. The header is fixed.

The prescription is symmetric in the two operands. It commutes with every renaming on arbitrary Boolean columns because selection, data writes, all deletions and requested patterns commute. In particular, no choice of distinguished noncolour index enters this total operation.

## Why the short implementation works

**Recognizing a genuine token.** A raw bit cannot change between both successive pairs of the three recognition rows. Only the colour successor changes first and only the other successors change second. Thus no signed terminal has pattern $010$ or $101$. Every binary output has $010$, and its complement $101$. Following NOTs therefore proves that an accepted $u$ on a generated pair is a signed terminal. The two token tests now give a stronger conclusion.

* Pattern $0100$ selects exactly the last truth bit of some noncolour predecessor record. Among raw bits the change from $A$ to $B$ goes up only there. A complemented falling bit would have two ones at $`A_0,B_0`$. The readings on $`t_i`$ select exactly its own coordinate.
* Pattern $0001$ selects the low arity bit or second truth bit of $`P_0`$. All name bits in the changed record are zero. No raw bit falls in that change.

Consequently there are precisely $`m+1`$ eligible raw positions, every selector is one-hot on generated inputs and **each eligible column is zero everywhere on** $W$. Constants do not pass. Neither a second binary state nor its negation can inject a token. Every name relation row in a generated positive base has at most one set cell, since it starts empty and every write replaces the whole row. Rewriting a coordinate is legal.

**Agreement on all subsets.** Count consecutive active ANDs starting with the launch as round one, following the unique positive parent through any even number of NOTs. The frozen base is unchanged. For all match rows after round $r$ the bit is

```math
[\,|U|\le r\,]\ \land\space [\,\text{each requested field value on }U\text{ matches the base}\,]. \qquad (2)
```

The launch establishes this independently of stale bits on $W$. On each later round singletons are reissued. For $`|U|\ge2`$ the singleton and remainder for **any** chosen $`i\in U`$ pass together exactly when $`|U|-1\le r`$ and every value on $U$ matches. This proves (2) at $`r+1`$ and proves that evaluating just one deletion is exact. Histories that stop and restart always go through a fresh launch. This induction concerns actual wires and makes no assumption about how many times another branch uses them.

**Read budget.** Prefetch the three recognition, four token-test and five phase rows on both operands. Beyond these twelve, all possible additional addresses are determined from the requested print alone.

| Requested location | Extra possible reads beyond the twelve |
|---|---|
| Control or token | None |
| Base | At most a pending bit and one $`t_j`$ |
| Singleton match | One base cell |
| Larger match | The two smaller match rows, using the numerically first member of $U$ |
| All other outputs | Sixteen base cells at colour and sixteen full match rows |

Both local bits are free. Removing duplicate and local addresses gives at most $`12+32=44`$ other rows or 88 other operand bits. Even the **set** is nonadaptive. No decision about reachability is needed. Off the generated promise the short implementation can disagree with the law. Using all deletions instead gives a total implementation with at most $`12+\max(32,2n)`$ other rows.

Parsing and reprinting symbols and assigning indices use only the explicit word. Even a direct scan over $T$ by printing each row takes $`O(m^2N)`$ bit work. The syntax of $W$ is recognized in one scan of the records, checking the colour rule, included indices, table, ordered arguments and zero padding. Forming all the selected addresses costs linear work in their total printed length. Thus local work is polynomial including all address selection, without an enumerated table, promise test or advice. This is a query cost for the **operation**. An ordinary gate on the input print has no access to operand columns indexed by other prints.

## Reachability and physical cost

Every binary gate errs at the flip row. The two one-gate circuits $`0\land0`$ and $`1\lor1`$ both reset. Except for the deliberate flip, they write identical bits throughout $T$, so together they hit every row of $T$.

For any outside target start with the first reset. For each of the $m$ coordinates, OR with its raw token to select it. Use sixteen more gates to write its fields, choosing AND or OR for each bit with any token, and the desired token for each name with either operation. There is no syntactic check on these data. Launch and continue by AND with any token. After $n$ active gates all matching restrictions are available. The next continuation hits the target if outside both collections. This costs $`1+17m+n+1=18m+1`$ gates. To hit an arbitrary match row supply its pattern in the chosen field and fill other values arbitrarily. Its first live bit is an error since every active AND has ordinary value zero throughout $W$. These constructions include fully symmetric targets and impose no symmetry on the witness.

By (2) and single-valuedness of the base, at most one pattern per field and nonempty subset is live in a round. Since the ordinary value at active match locations is zero, this bounds the number hit in $W$ by $`16(2^n-1)`$ per binary gate. At other steps there are no such hits.

A hit off $`T\cup W`$ needs a continuation after at least $n$ active rounds. Follow its positive parent chain back to the ready binary gate before launch. The **same** base at these gates specifies all fields of the hit row, uniquely since the field cells include every name and every bit. Charge the ready gate, the first $n$ active gates and the hitting gate. These $`n+2=m+1`$ distinct physical gates cannot be charged to a different row. If the same row is hit repeatedly charge only one occurrence. This proves (1) without unfolding the circuit. The charge does not increase with the number of paths using a shared prefix.

## An explicit failed splice

Take the match row with a name field, $`U=I`$ and $`f(i)=i`$. It is fixed under every renaming. Generate two ready bases, one storing self in this field everywhere on $I$ and one storing zero there. Use identical data otherwise, writing colour last, with an OR against a raw colour token $p$ for the final bit. Launch with AND against $p$ and continue through round $`n-1`$ with this same token. Test one more AND with $p$.

Before that test both active parents have zero at the full row, and their controls agree. In fact they agree at **every globally fixed row**. On $T$ only indexed noncolour data can differ. In $W$ a fixed nonempty support must be all of $I$, still zero at round $`n-1`$. Outside the two collections the final OR and launching AND leave exactly $p$, and no earlier round can yet complete a full match. The remaining input $p$ is the same in both tests.

For the first pair a singleton and its complement both read one for **each** pivot. For the second they both read zero. Choosing different pivots gives disjoint two-row certificates on the same fixed background since $`n\ge3`$. Equivalently transport the first short transcript by a permutation moving its chosen pivot. A generated pair realizing both partial transcripts would have opposite conjunctions for two deletions, contradicting (2). There is no such pair, even if its generating DAG has unbounded size. As arbitrary columns the two transcripts can be combined just by filling unused positions. On this splice taking only the all-one pair gives one and the total law gives zero.

This isolates the failure of the [displacement argument](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes/adaptive.md#from-certificates-to-probe-cost). The two small certificates here are valid on the **generated promise**. One cannot apply their forcing properties to their arbitrary joint extension. No assumption that permutations preserve all signed raw terminals is needed.

## Formal check

[Deletion.lean](Deletion.lean) treats a field and pattern with a fixed singleton predicate. It proves the all-deletions recursion gives (2), any one deletion with two genuine nonempty subaddresses is enough, opposite results cannot be spliced, and a partially specified base allows at most one live pattern on a given support. Round one is indexed by zero in Lean. For the last statement functions can differ outside the support. Packing, extraction of the predicates, column generation and circuit charging above are hand arguments.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/Deletion.lean"
```

With Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` all five statements (`remove`, `invariant`, `twoReads`, `noSplice` and `unique`) report `propext`, `Classical.choice` and `Quot.sound`.

[prints.py](prints.py) checks the packing using the [pinned print routines](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/probes.py). Run `python3 -B "$here/prints.py"`. For $`m=4`$ the $132$ control and base rows and $808$ match rows are all distinct promised prints with one edge each. With $33$ additional targets the test checks $`5{,}838`$ renamings, including both fixed and asymmetric prints. Of $174$ signed terminal positions exactly five qualify, all unsigned. The checks also include disconnected cycles, an additional same-colour pair and a mixed example outside the domain.
