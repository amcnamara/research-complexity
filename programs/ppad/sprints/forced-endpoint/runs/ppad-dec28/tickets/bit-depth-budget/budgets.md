# Which transcript budget controls all the signed trials?

For [promise](../../../../../../OBLIGATIONS.md), the distinction is between a **terminal verification** and its **successful output**. The verifier may descend into a child that can never return the attempted reply. A bound on complete runs through first failure controls even the half-finished signed histories. At input-dependent depth a bound just on completed replies needs a separate argument.

| What is polynomial in the bit length of the description | Consequence for the signed construction |
|---|---|
| All terminal transcripts as defined below, including failures | Sufficient without a separate bound on stack height. A cap $T$ gives at most $`T(T+1)/2`$ unsigned name bits. |
| Every local three-row record with valid lower replies | Sufficient with a polynomial bound on simultaneous pending calls. By itself this can miss an exponential stack. |
| Only final accepted certificates, with variable actual reply lengths | Insufficient to bound this construction. Even one short answer can coexist with that stack. |
| Entire mandatory fixed slots at each occurrence, including padding inside replies | The layout itself controls all histories. A successful length bound then suffices. |

All statements concern the recursive signed construction, under the local representation bounds below. A long history does not rule out another graph with the same answers.

## Representation and three measurements

An input of length $N$ specifies a root, finite typed keys of strictly decreasing rank along calls, and a joint row for each key. A key includes its entire argument and type. Use explicit circuits, or explicit templates with a key parameter and a uniform polynomial bound on producing one local row description. Charge the keys, widths, gate pins, local computation, and the supplied final label. Each is bounded by a known polynomial in $N$ per use. An index can be binary. Writing down its maximum value in unary would be a different input cost.

The [shared-key conventions at 60cc4a865](https://github.com/amcnamara/research-complexity/blob/60cc4a86579be132ffd2cc497be774ee398f79e7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-keys/parity.md#what-counts-as-one-answer) now apply at every rank. Each joint evaluation returns $`(S,P)`$ and executes all gates in a fixed order. Require $`P(0)=0`$, $`S(0)\ne0`$, $`P(S(0))=0`$ for all consistent choices at every reachable key. Include keys possible on rejected tests. A legal reply gives a nonzero name $x$ with exactly one of $`P(S(x))=x`$ and $`S(P(x))=x`$ true. It also gives every full gate reply from the rows at $`x,S(x),P(x)`$ in this order, including unused and repeated occurrences. Even a hit has its full record. All descendants use one table per verification. Equal typed keys must have identical entire replies. No free padding or extra witnesses are allowed.

For variable lengths use a canonical parse, for example name followed by the recursively determined replies in gate order. Replay determines each next type and field boundary. Zero extension to a circuit's pin capacity is deterministic. Specify whether transport zeros are stored inside the parent's record. Omitting those zeros retains every actual reply and every occurrence. **Storing** the whole fixed slot at every occurrence gives a stronger width constraint proved below.

* $L$ bounds final accepted root records.
* $B$ bounds a **local** complete record at each reachable key, for any trial name including zero, with valid consistent lower replies. Include all three rows even at a rejected name. Equivalently first supply total consistent lower choices, then examine this name. A rejected child trial inside a gate is absent from this measurement.
* $T$ bounds every **terminal** run. Begin at the root and try an arbitrary in-range name. In the verifier order, on the first visit to a key try a name there too. Finish the child's check before returning its reply. A first failed child ends the run at once. A hit returns the entire earlier valid reply. Always run all three rows before deciding a name if the children return, even for zero. Zero is rejected as an answer. Charge each attempted name once on entry and all reply positions, with repetitions. Recursively, a frame costs its own name width plus the widths of all completed direct replies it read, plus the attempted child's transcript if that child failed. Include any required slot padding on successful returns. A child's successful transcript is already in its reply. Count that occurrence once. This convention counts the still open ancestors on rejection.

These are semantic bounds with explicit uniform caps, not limits enforced by cutting a run short. The argument for $T$ only uses complete runs starting at the root. In particular it does not assume that a lower trial with a wrong name could have been a valid answer. A verifier that reads an already truncated proof string, stops before the source rows, or tests only one inverse equation would need its own justification.

## The charge for a partial history

A signed trial at a key tests the centre row and then its successor for a positive sign or its predecessor for a negative sign. If the first inverse check succeeds it stops at a match. On failure it evaluates the other neighbour. Two failures give an isolate match. Just one gives an answer with the three positions returned in verifier order. A nested match stops the entire simulation. Consume one trial on each first demand, with no re-entry into a pending key because ranks strictly decrease. Missing input stops at a request. This is the [exact test and history rule](https://github.com/amcnamara/research-complexity/blob/60cc4a86579be132ffd2cc497be774ee398f79e7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-keys/replay.md#testing-a-trial) at arbitrary finite rank.

Consider a nonempty list at a stop. Keep the active root-to-current chain of frames, including the final matched frame at a match or the root at an answer. At a request keep the frame that made it. Its missing field is handled by considering an extension in the uncapped semantics. For each frame $i$ starting at zero let $`c_i`$ be its own name width plus the full lengths of the completed direct replies already read in that frame. Exclude its suspended child. Thus $`c_i\ge1`$. Every consumed name is charged somewhere. A completed subtree fits in the reply of the top call in that subtree, even when some descendants were known earlier. Repetition can only increase the charge. If the stack has $h$ frames and there is a local bound $B$, then

```math
\text{consumed unsigned name bits}\ \le\ \sum_{i=0}^{h-1} c_i\ \le\ hB.
```

Indeed fix complete choices extending the completed legal replies. Construct them in increasing rank. When a stored key is reached, its recorded lower replies already force the same queries, result and sign by gate order. At an unrecorded key the strict source ensures a legal choice. This supplies all rows of any current frame at its given name, regardless of whether that name is an answer. The signed test saw at most those three positions, possibly permuted and cut short. All its completed direct replies agree with this extension.

## From terminal runs to arbitrary signed prefixes

A negative trial can call the predecessor row before the successor row. Requiring the ordinary verifier to try the **same** names all the way down can encounter a later key too soon. Instead, to charge frame $i$, change the name tried at each earlier frame to the **row that requested the next active child**. This makes that row first. Keep the original trial name at frame $i$.

Here is why this test enters the intended frame even with overlapping siblings. Fix the complete choices above. For every completed gate in a row write down the block consisting of its key and the keys in its whole recursive reply under those choices. A hit adds nothing new to the union because its original computation already completed that whole block. At a miss returning this reply the same block becomes available. This follows by induction on rank and then gate order.

At each earlier frame, the gates before the designated request in its requesting row have the same inputs and replies under those choices. Their blocks are a subset of the original support before that request. The earlier **rows** have been dropped. An old hit might now require a fresh legal verification, but every key that verification inserts was in the old support. Inductively the new completed table immediately before each designated descent is a subset of the old one, with the same values. The desired key was fresh there and is still fresh. Ancestors are suspended and cannot be queried from below. This argument uses the full block of each reply, including subkeys of earlier hits.

At frame $i$ supply the fixed legal replies throughout the canonical three rows. No earlier child fails. The verifier reaches the end of this test and spends at least $`c_i`$ there, since every position charged to that frame occurs in these rows. If the trial fails, this is a terminal run. Otherwise use its returned record and continue upwards with consistent choices until the first failure or success. In this latter case one can extend the enlarged table afresh. No previously returned record refers to a previously unobserved key. Even a changed ancestor name is unrestricted until its own check concludes.

Thus a different terminal run witnesses each inequality

```math
i+c_i\le T,\qquad h\le T,\qquad \sum_{i=0}^{h-1}c_i\le\sum_{i=0}^{T-1}(T-i)=\frac{T(T+1)}2 .
```

This applies to every well-formed prefix, every request extended by **any** legal signed field, and both sides of any replay. There is no assumption that all prefixes extend to success. Charging zero-centred tests matters because the root and every fresh key admit a positive trial at zero.

[Budget.lean](Budget.lean) checks the support inclusion for every initial segment (`recenter`) and the triangular estimate (`budget`). Its `probes` hypothesis is the inequality for a realizable centred prefix ending in one full test. The preceding operational argument establishes it. The Lean proof does not assume a bound on the signed stack.

## When every pin of a slot is recorded

Suppose key $q$ uses $`n_q\ge1`$ name bits and gates with fixed reply capacities $`p_{q,j}`$ per row. Each legal reply includes **all** these positions, so its width is

```math
W(q)=n_q+3\sum_j p_{q,j}
```

before any further compulsory overhead. At any reachable gate of capacity $`p_{q,j}`$ requesting $u$, even on a rejected trial, some valid reply exists and must fit. Hence $`W(u)\le p_{q,j}`$. This comparison needs the same key format on every use and full capacity for all legal answers. For every active descent $`W(q)\ge1+3W(u)`$. Depth in edges is at most $`\lfloor\log_3 W(\mathrm{root})\rfloor`$. The exponential width requirement is also checked in `slotChain`.

More directly, place the name of each first trial in its frame's name field, and fit that trial's descendants recursively into the visited slots of this frame. The order of the two neighbour rows can be exchanged. No position is used twice. Hits take no new trial. This induction fits all unsigned name bits, even of interrupted or rejected tests, in $`W(\mathrm{root})`$. It does not assert that the trial list **is** a valid certificate. With compulsory padding all root certificates have this width, and at least one exists. Thus in this convention even $L$ supplies the budget. A chain with unbounded cost hidden by a short successful record must change some representation assumption.

## Two controls for variable actual lengths

Use a one-bit dummy key with the sole edge $`0\to1`$. It returns one bit. Use self proposals on missing sides. Gates execute even when their replies do not affect the pointers. Transport zeros are forced and omitted from the recursive records in these tests.

### A five-bit answer and an exponential pending chain

Let $`m=2^k`$ and specify $`Q_0,\ldots,Q_{m-1}`$ by one explicit template with a $k$-bit index and a last-index test. The rank decreases as the index increases. The root is $`Q_0`$. Every key has two-bit names, the edge $`0\to1`$, and loops at $`2,3`$. Every row has one gate. At $2$ before the last level it asks $`Q_{i+1}`$. In all other cases it asks the dummy. A gate with five answer pins suffices, using deterministic zero extension for a dummy. The instance with a shared template has bit length polynomial in $k$.

At every key the unique valid answer has name $1$, checks rows $`1,1,0`$, and records three dummy replies. Thus $`L=5`$. A complete local test with valid children costs at most $`2+3\cdot5=17`$ bits, so $`B=17`$ suffices. Yet trying name $2$ at successive fresh keys descends before a single child returns. Each of the $m$ signed trials can independently have either sign at $2$. The list just before demanding the last dummy has $`2^m`$ possibilities. Even an injective compression of all these states needs at least $m$ vertex bits. The longest ordinary terminal cost for $`m\ge2`$ is $`2(m-2)+17`$, by the recurrence $`t_1=5`$ and $`t_{j+1}=\max(17,2+t_j)`$. Bounding only local complete tests misses this cost.

Under mandatory full slots the last level has width five. The preceding widths must be at least two plus three times the next width. The root then needs at least $`6\cdot3^{m-1}-1`$ bits. Such an explicit interface could not have the claimed small input length. The variable-length example uses a template and a binary rank. An explicitly listed sequence of $m$ levels already pays for $m$ in the input.

This example excludes a size inference for the literal signed states. There is a constant-size graph with one blue endpoint for the unique record above, with its five constant payload bits if desired. No general impossibility for redesigned graphs follows.

### Why using the verifier cap unchanged can fail

There is even a family with polynomial $T$ where the signed construction needs almost quadratically many bits in $T$. Let $`m=2^d`$ for $`d\ge3`$. At key $`Q_i`$, $`0\le i\lt m`$, use three-bit names, the edge $`0\to1`$ and loops elsewhere except $`S(2)=3`$, $`P(2)=4`$. Thus $2$ is isolated, $`3,4`$ have loops and $1$ is the only answer. Each row executes $`g=d+1`$ gates, filling every unspecified position with a dummy call.

* Row $2$ first asks a distinct wide key $`A_i`$. This ordinary graph on $m$ bits pairs each even blue name to the next odd by a directed edge and loops every red name. It has $`2^{m-1}-1`$ valid replies of width $m$.
* Row $3$ uses the last $d$ slots for calls to $`Q_j`$ in **decreasing** order of the distinct right boundaries $`j\lt m`$ of the aligned half-open dyadic intervals containing $i$. Include the singleton boundary $`i+1`$ when in range. There are at most $d$ such boundaries.
* Row $4$ uses one of the last slots for $`Q_{i+1}`$ if it exists.

These gates can use fixed transport capacities $m$ and $`3+3g`$, respectively. All addresses are elementary functions of $i$ and $d$, so polynomial-size explicit templates suffice. Successful records at a $Q$ have length $`3+3g`$ and use only dummies. There is just one valid root certificate.

In an ordinary verification the only way to read a wide reply is to try $2$ as centre. This checks rows $`2,3,4`$. A suspended call to a fresh $`Q_j`$ after that wide read must occur in row $3$. Row $4$ would be a hit. All larger listed boundaries must already have completed. The same holds if some were already cached on entry.

To count such suspensions, start with interval $`[0,m)`$. Maintain an aligned interval containing the current index such that every right boundary of that interval or a larger enclosing interval is cached or out of range. No subsequent fresh descent can leave it. Indeed a jump crossing its right edge must land at one of those boundaries by nesting of dyadic intervals. The same is true for the immediate successor. Each suspension after a wide read permits passing to the half containing the new index $j$. For the right half the outer boundary is unchanged. For the left half the midpoint was a larger listed boundary of the old index, so is already cached. Cheap intervening steps preserve the invariant. After $d$ halvings no further descent is possible. At most $`d+1`$ wide replies are charged, including a possible last test. Only the suspended chain can contain such tests since every successful $Q$ uses only dummies.

There are at most $m$ index frames in that chain. Counting all repeated valid replies of width at most $`3+3g`$ apart from the wide reads gives

```math
T\le m\bigl(3+3g(3+3g)\bigr)+(d+1)m=O(m\log^2 m).
```

In contrast, a negative trial at $2$ reads row $4$ immediately after row $2$. It pays for the wide reply and descends to the immediate successor before touching row $3$. This works at all $m$ indices. The signed list contains $`m^2+3m`$ or more unsigned name bits and has at least $`(2^{m-1}-1)^m`$ possibilities from the wide keys alone. Thus the literal states require $`\Omega(m^2)`$ bits even under injective recoding. Since $`T\ge m`$, this is $`\Omega(T^2/\log^4 T)`$. A bound linear in ordinary terminal transcript length would be false for these states.

[charges.py](charges.py) checks the chain recurrence and the dyadic example. It computes maximal costs of terminal failures by enumerating the eight trial centres in the latter and keeping the set of already completed future indices. A fresh index can either fail, ending the run, or return its unique record. Other failures can only save bits. The maximum for success is checked separately. For $`m=512`$ the answer has $33$ bits, the maximum terminal cost is $7277$, there are at most ten wide visits in verifier order, and the signed example uses at least $263680$ name bits. Run `python3 -B charges.py` here. From the repository's `lean/` directory run Lean 4.19.0 on [Budget.lean](Budget.lean) by relative path. The printed declarations use `propext` and `Quot.sound`. The examples are finite cost checks. They do not verify construction of the graph.
