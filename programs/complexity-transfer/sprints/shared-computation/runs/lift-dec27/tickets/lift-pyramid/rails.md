# Routing a larger Index alphabet through the original pyramids

**Candidate.** Let $`P_n`$ be the bare side-$`n`$ pyramid and $`P_n^*`$ its original isolated four-occurrence version. With $`\chi_K(F,m)`$ the exact labelled rank-one term count over a field $K$ after the full Index lift of alphabet $m$,

```math
\chi_K(P_n,3)=2^{\Theta(n)},\qquad \chi_K(P_n^*,m)=2^{\Theta(n)}\quad(m=2,3). \qquad (1)
```

Constants are independent of the field. This proof leaves the bare binary case for a separate test.

The target formulas, including every auxiliary variable in $`P_n^*`$, are unchanged. The reduction uses only a subset of legal lifted inputs for the lower bound. It does not constrain competing partitions on the remaining inputs. There is no coefficient-size argument.

## Reduction to be constructed

Use [the original definitions and upper trees](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/result.md). Alice has independent addresses $`a_v\in[m]`$, Bob arbitrary tables $`b_v\in\{0,1\}^m`$. Truth is $`z_v=b_v[a_v]`$. Return any single falsified input clause. A partition sums pointwise to one, with each summand $`u(a)v(b)`$ using one fixed answer valid on its nonzero rectangle.

Fix $`M\ge2`$. We give a constant $`C_M`$ such that, for $`n\ge C_M s`$ and $`s\ge2`$,

```math
\chi_K(P_s,M)\ \le\ \min\{\chi_K(P_n,3),\chi_K(P_n^*,2)\}. \qquad (2)
```

Send each source input to a target input by a map on Alice's side and a map on Bob's side. Each actually failing target clause has a source answer depending only on that target clause. Pulling back the two factors of a summand separately then preserves the identity, with zero terms discarded. This holds for arbitrary choices of legal labels. The same reasoning gives monotonicity in $m$ by extending tables and restricting addresses.

Take $`M=256`$. The elementary contour and rank proof in [the preceding ticket, (1)–(5)](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md) gives $`\chi_K(P_s,256)\ge(16/9)^{s+1}/1024`$. This suffices with $`s=\lfloor n/C_M\rfloor`$. One can alternatively take $`M=4`$ using the site percolation premises there. The trees giving the upper bounds read the root and at most two children per level, following a false site. The regular tree uses both parity representatives per query and then a bounded number of switches, copies and private enforcer bits to obtain a violated triple, even for inconsistent helper assignments. Each read yields at most $`2m`$ rectangles per current rectangle. This proves the upper bounds for the specified fixed alphabets.

## Signals travelling down the triangle

Write **one for false** and zero for true in this construction. A bare site carrying one must have at least one successor carrying one, unless this very rule is the answer. A site carrying zero has no obligation. The top must carry one and the bottom zeros. The source false bit at site $v$ is $`y_v[a_v]`$ with $`y_v`$ the complemented table.

An ordinary signal is a single bit

```math
u=1[E(a)]\,d(b)
```

where the event depends only on Alice and the indicated data bit (possibly constant) only on Bob. Say that the signal is active if $E$ holds, irrespective of its value. At a bare site two choices, zero and $`d(b)`$, suffice. The assignment uses the appropriate complementation to encode *truth* in Bob's table. A wire is a sequence of sites with the same signal. All unused sites carry zero. Index maps may use any number of copies of the same address or data function. This never requires the other party's input.

We first specify an ordered list of parallel wires, called rails, with transitions read downwards. The placement in the actual triangle is given below. Consecutive lists may use single continuations, splits into two consecutive positions, and merges of two consecutive positions. A split is valid if an incoming one is passed to some output. A merge is valid if either incoming one forces the outgoing signal to be one. Additional ones at an output are allowed. Gate splits whose failure is intended to certify a source answer will be identified explicitly.

### An adjacent exchange

Suppose two neighboring rails carry $`u=1[E]d`$ and $`v=1[F]e`$ with **disjoint** activation events. Merge them at a single center and split to $`v,u`$ in the reverse order. For the bare construction the center chooses among the three false values

```math
0,\quad d,\quad e
```

according as neither event, $E$, or $F$ holds. This is Index of size three. The result is $`u\lor v`$. Both incoming implications hold, and the outgoing split holds. These centers will be isolated from one another by ordinary wires. The actual regular construction below realizes each such exchange with binary choices.

### One logical layer

At a source site $p$ use $M$ ordered rails indexed by $t$, carrying $`1[a_p=t]y_p[t]`$. Denote the left and right children of $p$ by $`l,r`$.

1. Split each rail repeatedly, refining its event to all tuples $`(t,i,j)`$ prescribing the three addresses at $`p,l,r`$. Each piece carries the same data bit $`y_p[t]`$. At each split precisely one subevent holds when the incoming event holds.
2. Give each tuple a single two-output **gate**. With $E$ its tuple event, the incoming signal is $`1[E]y_p[t]`$ and the outputs are $`1[E]y_l[i]`$ and $`1[E]y_r[j]`$ in this order. The only possible failed implication here proves the original rule at $p$ false. Its output label is fixed without consulting $E$ or either table.
3. Stably sort the resulting $`2M^3`$ rails by side (left before right), then child address. Use adjacent exchanges only for strict inversions. The two arms of the same tuple are already in the required relative order, so they never exchange. Every exchange therefore involves **distinct tuples of one source rule**, hence disjoint events. Merge each contiguous group for one side and address by unions of events. All rails in that group carry the same data bit when active. The resulting rails have signals $`1[a_l=i]y_l[i]`$ and $`1[a_r=j]y_r[j]`$.
4. In the entire list at that level, consecutive parents send their right and left blocks respectively to their common child. The blocks reaching any one child are contiguous. Send them in order to that child's interval. At an interior child stably sort its two blocks by address. Every exchange is between distinct addresses of that same site, hence disjoint events again. Merge the equal neighboring copies by retaining their common value. At an extreme child just keep the one block. This restores the input convention for the next layer.

All the local sorts use fixed permutations, independent of the values of addresses and tables. The only exchanges in step 4 are within a child's interval. In particular the construction never exchanges arbitrary simultaneously active bits.

### End conditions

At the physical apex start with one. Split by Alice's root address into $M$ guarded ones. On each rail replace the one data value by the selected root data bit for that rail. This unary transition, with an unused successor of value zero, can fail only if the source apex is true. At the final level continue the rails to the physical bottom, where a one on a rail for $v$ certifies the corresponding source leaf failure. All other bottom sites are zero. No additional rule can fail in the bare construction.

## Actual placement and size

Use the physical coordinate $`q=2x-t`$ at depth $t$. Every step changes $q$ by one in either direction. The apex is at zero. Put

```math
D=2M^3,\qquad F=8(D+1),\qquad L=4F,\qquad C_M=32D^2(L+2).
```

At even-depth frames allocate the local ordered rails of logical site $`(x,j)`$ at coordinates $`(2x-j)F+8i`$ for consecutive slot indices $`0\le i\lt D`$. Begin with the apex at slot zero. There are at most $D$ positions per site at all times. The two arriving blocks need only $`2M`$ of them. At transfer to a child, centers shift by $F$ in either direction. Thus an individual edge between frames moves by less than $`2F`$ horizontally. Frame operations on different sites run in parallel, padding by identities. Each frame transition is an ordered collection of single continuations, forks and merges. An exchange uses two transitions with the shared center at the intermediate frame. The ordering of the other ports is unchanged. We allow no edge that is both a split out of its source and a merge into its destination in one transition.

Realize a transition in $`L+2`$ physical steps. From a fork at $q$ leave to $`q-1,q+1`$ and similarly enter a merge through its two adjacent positions. Use the right adjacent position at an end with just one edge. The lists of departure and arrival ports have corresponding order and gaps at least two. Between odd ports $`p,q`$ use positions at elapsed times $`0\le j\le L`$ given by

```math
p+j+2\left\lfloor\frac{j(q-p-L)}{2L}\right\rfloor. \qquad (3)
```

This is the linear interpolation rounded down to the prescribed parity. The bound $`|q-p|\le L`$ ensures unit steps. The endpoints are exact. Adjacent interpolations retain gaps at least two after rounding since the unrounded gaps do and the parity is common. Thus no two such paths use the same site. Since every used site is reached by unit steps from the apex, all lie inside the triangle.

Perform a split at departure and a merge at arrival. On a wire use its destination signal after the split, or the incoming signal up to the merge. A change on a unary transition can be made at departure. Thus the two successors of every fork are its actual two outputs. In the last step into an exchange center the other successor is blank because occupied frame positions are separated by eight. Other geometric adjacencies cannot create extra failures. A designated continuing one always supplies at least one successor with value one. Blank sites have no obligations. Additional depth at the end can be filled by continuing every final rail one step right each time.

For an explicit loose bound, splitting into at most $D$ positions and reducing by contiguous merges each use at most $D$ rounds if done sequentially within a site. Each stable sort of at most $D$ items takes fewer than $`D^2`$ adjacent inversions and each exchange takes two transitions. Allow two sorts, the splits, merges, gate and block transfer, and idle padding. Fewer than $`8D^2`$ transitions suffice per source level and another $`8D^2`$ for the initialization. The number of physical levels including the first is at most $`C_M s`$. This argument uses a large constant even when $`M=4`$.

## Binary lift of the original regular pyramid

Use the same layout. In this paragraph an ordinary site with false signal $w$ gets parity representatives $`(1,w)`$, so their XOR is truth. At each exchange center use

```math
(u,1-v),\qquad uv=0.
```

The decoded truth is again the complement of the false signal $`u\lor v`$. Each coordinate uses one binary Index table. A complemented coordinate just complements the two table bits. It remains to supply **all switches**. In particular an assertion about the value decoded at the center alone would not suffice.

Recall the [exact split and copy construction](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/result.md#one-narrow-proof-on-both-formulas). Each forbidden raw triple gives eight six-position words. A word is checked by a chain with four blocks of lengths $`2,1,1,2`$ and switches starting at one and ending at zero. A failure requires a fall at a matching block. A single fall at an identified mismatch satisfies the whole chain. We choose the switches simultaneously for every word.

* Away from the centers all first positions of the pairs are pinned to one. If the word disagrees there, place a single fall at such a block. Otherwise write $`A,D'`$ for the first and last block match indicators, each a single literal on an ordinary signal. Use switches $`(A,A,1-D')`$. Neither end can fail. The only possible failure is at block three, the second bit of the middle pair, and that requires the entire word to match. It therefore certifies the physical raw violation. The two other fixed first positions and the middle pinned position have already been checked by the choice of word.
* At an incoming rule of a center the parent is ordinary with signal $u$ or $v$, the designated child is the center, and the unused child is blank. For parent word $`00`$ the first position always mismatches. For parent word $`11`$ use the parent's signal as trigger. When it is zero a designated parent position mismatches. When it is one the child center has the known pair $`11`$ for the incoming $u$ or $`00`$ for the incoming $v$. Either differs at a fixed position from the required odd child word.
* At the center's outgoing rule the parent word $`11`$ uses trigger $u$ and $`00`$ uses trigger $v$. When the trigger is zero the first position for $`11`$, or the second position for $`00`$, mismatches. When it is one the corresponding outgoing child has ordinary pair $`11`$. A specified position therefore differs from its required odd word.

In the last two cases choose a single fall in the block containing the specified mismatch. Each switch is a Boolean function of the **one** trigger for that word, and is therefore supplied by the same binary address and a possibly changed table. These mismatch arguments work in any order of the three pairs. Every other raw rule involving a center has a blank parent or is one of the two inputs and the one output just treated. No center is on the apex or bottom. For padded words at the apex and bottom use a constant pad, since any failure implies the corresponding raw violation.

Finally map every copy and relay to the very same bit as its representative and set all edge enforcers and fillers to one. These are legal choices and all their clauses hold. The surviving labelled triples and padded units imply the indicated logical gate, root or leaf failure. In particular the map never inspects a communication summand before choosing the helper values. This proves (2) with the original regularization. No arithmetic in the field is used to realize XOR, so characteristic two has exactly the same bound.

## Verification scope

[Finite checks](rails.py) cover all six pair orders, 384 ordinary local cases, 864 tests incident on centers, 18,568 pairs of ordered short tracks, and all local address tuples and selected data bits for $`M=2,3,4`$. [Lean](Rails.lean) verifies the center identity, existence of switch triples depending on just one trigger in the original child-child-parent order, unit steps and spacing in (3). The sorting, complete layout, model maps and asymptotic inference remain hand proofs. No independent check or priority claim is implied.
