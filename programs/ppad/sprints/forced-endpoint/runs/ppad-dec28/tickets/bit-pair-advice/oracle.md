# One advice bit can matter for the relativized canonical End-of-Line pair

**UNIFORM · [uniform obligation](../../../../../../OBLIGATIONS.md) · candidate.** There is a single recursive binary oracle $O$ for which the following statements hold together.

1. Two fixed deterministic polynomial-time oracle bit machines give a menu for the canonical End-of-Line pair. **At each length one of the two machines is correct on all promised inputs.** The choice can be made by one advice bit. Even the enlarged interface below, allowing arbitrary Boolean predicates on tuples of witnesses, has this property.
2. No single deterministic polynomial-time oracle machine separates the ordinary one-instance pair with oracle gates. This remains true with access to both menu algorithms and all the underlying oracle bits. The diagonal inputs have a fixed projection readout.

Consequently a proof removing the advice from the [same-width menu condition](https://github.com/amcnamara/research-complexity/blob/c61f6d16c518006dcc4c057cbeedf36e08f12df4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-large-rank/canonical.md#finite-menus-have-different-quantifiers) cannot relativize to this interface. This is a counterexample to general relativizing calibration. The implication for ordinary explicit End-of-Line without oracle gates remains open here. In particular the theorem does not add oracle gates to explicit locality-two truth tables by a cost-free conversion.

The construction uses a mechanism related to [Egidy, Glaßer and Pleyer, Theorem 58 and Claims 71–79](https://arxiv.org/pdf/2612.11447v1#page=15). One must answer a query with many options for justifying the answer later. Here a single total assignment with no visible defect cannot serve as a common provisional graph. Instead we extend a *partial matching* as queries arrive. We give the full proof below. No oracle separation theorem is assumed.

## 1. The interface and the clocks

Use the [agreement convention](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) for the canonical pair of a total relation $R$. On a well-typed input $`(I,C)`$ the required bit is $b$ when

```math
\forall w,\quad R^O(I,w)\Longrightarrow C^O(w)=b .
```

Equivalently a correct machine must return an attained bit. On mixed inputs both bits are attained, and there is no consistency requirement between different mixed inputs.

Here $I$ contains explicit circuits for $S,P$ on vertex names of the same positive width, with oracle gates. Require $`P(0)=0\ne S(0)`$. A witness $x$ has $`P(S(x))\ne x`$ or has $`x\ne0`$ and $`S(P(x))\ne x`$. If the initial edge fails, zero is a witness. Otherwise the mutual path from zero must terminate, since predecessors on it are unique and zero has none. This proves totality for every oracle. Use a fixed dummy witness on malformed instances or failed source conditions. Pad witnesses uniformly, with one canonical padding per witness. Allow every explicitly supplied Boolean circuit $C$ on the witnesses, including oracle gates. Circuit encodings list gate inputs explicitly, charging all oracle address wires.

For the upper bound use requests $u$ of length $m$ that may also specify an explicit nonempty list of such instances and one joint predicate on their witness tuple. Each component must be valid. One can reference the same component repeatedly in a predicate, or put separate copies in the list for independent witnesses. Include a field for ignored padding, and give ill-typed requests the fixed output zero. Denote the set of attained bits by $`B^O(u)`$. **It is nonempty for every assignment of every oracle bit**, even when some oracle entries will later be required to encode these answers. There is a fixed integer $`d\ge1`$ such that a candidate witness tuple proving $`b\in B^O(u)`$ has length and deterministic verification time at most $`p(m)=(m+2)^d`$. This covers syntax, source tests, all circuit evaluations and computation of the predicate. In particular it bounds the number and length of all queried strings. Use the one-instance format as a special case, or recode it with length depending only on its encoded length.

Dedicate two oracle addresses $`z(u,i)`$, $`i\in\{0,1\}`$, to the request, both of length

```math
L(m)=(m+2)^{4d}.
```

Use an injective self-delimiting format with a tag, index bit, length, payload and trailing zeros. The addresses can be generated and recognized in polynomial time. Distinct requests have distinct addresses. A verification at address length $l$ can only access positions of lengths at most $`l^{1/4}`$. This applies also to queries from within the predicate. The menu on $u$ reads the two entries, with each bit individually computable in polynomial time. We will arrange

```math
\forall m\ \exists i_m\ \forall u\in\{0,1\}^m,\qquad\space
O(z(u,i_m))\in B^O(u).\qquad (1)
```

The entries at the other index can be arbitrary. An oracle machine can query either address directly and use arbitrary other computation within its clock. Even program access to the menu in a proposed polynomial-time calibration can be inlined with polynomial overhead.

For definiteness, an explicit representation with a fixed polynomial-time translation of its requests into this interface, preserving the attainable sides, can make the translated length depend only on the original length by using the padding field. For instance frame the payload with a unary length and pad to twice a polynomial upper bound plus an adequate header. If the padded length is $`h(m)`$, the advice is $`i_{h(m)}`$ and the address length is $`L(h(m))`$. The clocks include translation, padding and writing the address. This also lets all shorter requests up to the given payload budget use one common index. It does not grant the algorithm the correct index at other lengths. All predicates, encodings and padding choices inside a uniform machine count toward its clock.

## 2. A matching with a movable defect

At a new stage choose a large integer $n$. Provide a graph at a different tag, all its fields at length $`D=4n+8`$. It is a bipartite matching on

```math
R=\{+x:x\in\{0,1\}^n\},\qquad\space
H=\{-x:x\in\{0,1\}^n,\ x\ne 0^n\}.
```

A field for one vertex records a matched flag and an $n$-bit other name, zeroing the name when unmatched. A bit address records the graph tag, $n$, the shore, the name and the bit index, with fixed padding. The length allows even unary fields for $n$ and the index. Other unassigned positions have fixed value zero. We reason about whole vertex records and whenever we specify a match specify **both** ends. A position in the ensuing counting argument is one vertex or one table address. Fixed bits need no position. Give each matching vertex colour the first bit of $x$.

A *neutral* graph record contains only disjoint matched pairs. Its size counts vertices occupied. For a chosen $`j\in\{0,1\}`$, a record in world $j$ may additionally specify unmatched vertices of colour $j$. Every such record of size below $`2^{n-3}`$ has a full completion with only unmatched vertices of colour $j$. If the remaining shores differ in size, leave the difference unmatched on the larger side, choosing that colour, then match the rest bijectively. There are at least $`2^{n-1}-1`$ vertices of each colour per shore before deletions, and the imbalance is at most one plus the record size. A neutral partial record can thus go into either world.

The explicit challenge $`u_n`$ is a single End-of-Line instance with one additional vertex $`-0`$, the all-zero source. Use all edges $`-x\to+x`$ and the matching edges $`+x\to-y`$. A missing proposal points to its own vertex. Oracle circuits read the corresponding flag and name. Every proposed non-loop edge is reciprocal on a completed matching. A matched vertex has both equalities, an unmatched positive copy has forward failure and an unmatched negative copy has reverse failure. The source has self predecessor and a reciprocal outgoing edge. There are no isolated vertices. Thus the witnesses are exactly the unmatched matching vertices and there is at least one by the shore sizes. Use the fixed readout of the first bit of the unsigned name. In world $j$ the answer is forced to $j$. The circuits, the predicate and their encodings have size polynomial in $n$ and their printed bits are independent of the matching.

The neutral record may always be enlarged at an unassigned vertex by matching it to a fresh vertex on the opposite shore while the record stays small. In particular all direct probes during a simulation will receive matched records. At the end the graph need only respect the actually observed records and the selected proofs, as detailed below.

## 3. Conditional records in one interval

All oracle lengths below $D$ are already fixed. The stage interval is $`[D,T]`$ with $`T=D^a`$ for a positive integer $a$ fixed before choosing $n$. The variable positions are the vertices just specified and all table entries whose address lengths lie in the interval. All other bits in the interval are fixed zero. In world $j$ precisely the entries tagged with index $j$ in the interval are *required* to have attained values. The lower prefix has already met its own requirements. A request at an interval address can inspect the prefix and the interval only.

Keep a chronological list of *defaults*. A step adds either a fresh matched pair or one fresh table entry. Let $A$ denote any prefix of these assignments, also writing $A$ for its domain in set expressions. No default is overwritten during the simulation. The assignments are shared by both prospective worlds. There is no assumption that **all** the defaults can be justified at once.

Consider a fresh required entry $z$ in world $j$, with address length $l$. A conditional record at $A$ for value $b$ consists of the following data.

* Provide a witness for $`b\in B^O(u)`$ at $`z=z(u,j)`$ with its deterministic verifying trace. Record every variable position read, including both ends when a matched vertex is read. Keep the actual assigned values even when they are defaults.
* For every required entry read outside $A$ include a verifying trace for its recorded bit, recursively. Entries in $A$ are used on trust for now. Unrequired entries just supply bits. Store one proof per distinct required entry outside $A$ that is read. Include only traces reachable by this rule from the root.
* All recorded assignments must agree with one another, the fixed bits and $A$. The graph part must be a partial matching, with any recorded unmatched vertices of colour $j$. A trace must really accept on the recorded answers. All queries of a subtrace are charged. No consistency is demanded on positions that are neither used nor recorded.

Write $F$ for the footprint of all these positions, **excluding** the root address $z$. Each recursive proof goes to strictly shorter addresses. The record is a finite directed acyclic graph of proofs. In particular a verifier that reads another menu slot has to account for the actual bit read. Merely positing an independent response to each call would be insufficient.

Some record exists for at least one bit at every such prefix with a small neutral graph. Complete the graph with colour $j$. Leave the table defaults in place, give the remaining unrequired entries arbitrary bits and fill the remaining required entries with attained bits in order of increasing length. This temporary assignment is well defined by totality even if the required defaults themselves have unjustified answers. Extract the traces from it. This argument uses totality on arbitrary oracles only to supply a conditional record.

Every record satisfies

```math
|F|\le l\le T.
```

Indeed, for $`t=l^{1/4}`$, a root trace queries at most $t$ bits, each causing at most two immediate positions. It needs at most $t$ subproofs, each with footprint at most $t$ by induction on length. Now $`2t+t^2\le l`$ for the address lengths used here. Sharing duplicate subproofs only lowers the bound. Counting *all* positions read, including defaults, is essential for what follows.

Set $`B=4(T+1)^2`$. Require that a table default for $`z(u,j)`$, at the moment added after prefix $A$, comes with $B$ conditional records in world $j$ for its chosen bit whose sets $`F\setminus A`$ are pairwise disjoint. Allow repetitions when this difference is empty. There is no such requirement for this entry in the other world. The records are kept as options, leaving their nondefault positions unassigned.

## 4. Undoing defaults while retaining evidence

Here is the key property of a list prepared in this way. Take prefixes $`A\subseteq A'`$ in their chronological order. For a root $z$ still fresh at $`A'`$, every conditional record at $`A'`$ can be extended to a conditional record for the same bit at $A$ **retaining the entire original footprint and its values**. The new record need agree only with $A$ among the defaults. This last freedom is needed.

Undo one step at a time, from last to first. Let the current prefix be $`P'`$, and let $P$ be its predecessor. On undoing a matched pair or an unrequired table default, just retain any recorded values. Do the same for an unused required default. In the remaining case a required table address $y$ being removed is used on trust. It is recorded with its default bit. Its $B$ stored options refer to $P$. At most one option per position of the current footprint can meet that footprint **outside** $P$, by disjointness. The footprint has size at most $T$. Choose an avoiding option. On $P$ the two records are consistent because both agree with $P$. The option uses only positions at shorter lengths than $y$ and does not include $y$ itself.

Attach that proof at $y$. Existing queries to it receive the same bit as before. Any shared position is a compatible default in $P$. Paired vertices were recorded together, so the union cannot match one vertex twice or leave a proposed match without its reverse. The resulting proof graph satisfies all record rules at $P$. In particular its new proof is reachable, and it has no duplicate incompatible subordinate proofs. Reapplying the bound from Section 3 keeps its footprint at most $T$, however many steps are undone. This proves the property by induction.

We will also use a version with many starting observations. Start at the last prefix with at most $T$ observed variable queries and their default values, including mates as usual. They may contain table entries of either tag. Undo the entire list for the chosen world by the same procedure, now treating these observations as roots to retain. Their total footprint during the process is at most

```math
2T+T^2\lt B.
```

Indeed each observation contributes at most two immediate positions and at most one proof with footprint at most $T$, including all dependencies. A shared proof may be counted repeatedly for this bound. The avoiding option still exists. After all defaults have been undone, every required observed bit and every required bit used in its justification has an actual proof with no unproved required entries.

## 5. Providing the options without spending exponentially many vertices

To prepare a fresh table entry $z$ of tag $j$, work in world $j$. At the current prefix $A$ let $`r(A)`$ be the maximum of $`|F\setminus A|`$ over all its conditional records for both bits. This is a nonnegative integer at most $T$ by existence and the size bound. The maximum is over records of this one root only.

If either bit has the $B$ options, choose it, store those records and add the entry. Otherwise take a maximal disjoint family of the residual sets $`F\setminus A`$ for each bit separately. Both families have fewer than $B$ members and no empty residual set is possible. Their union of positions $K$ satisfies

```math
K\cap A=\varnothing,\qquad |K|\le 2BT,\qquad\space
K\cap F\ne\varnothing\quad\text{for every current record.}
```

Indeed a missed residual set could be added to its bit's family. Finite exhaustive choices suffice. The construction of the oracle is not clocked by the machine it challenges.

Give every position in $K$ a default, skipping positions already handled. For a vertex match it to a fresh opposite vertex. For a table address recursively prepare it by this same rule, using **its own** tag for the required world. These table calls have address length at most $`l^{1/4}`$ where $l$ is the current root length. This follows even for positions deep in a record. The recursive calls leave $z$ fresh. Write $`A'`$ for the resulting prefix. By Section 4 any record with footprint $`F'`$ now extends at $A$ to a record with footprint $`F\supseteq F'`$. Some position in $`F\setminus A`$ lies in $`K\subseteq A'`$. Hence

```math
|F'\setminus A'|+1\le |F\setminus A|\le r(A).
```

This proves $`r(A')\lt r(A)`$. A new record using a newly assigned table answer on trust could have escaped the old hitting set without the extension property. Merely knowing that the old records were hit would not prove the decrease.

Repeat for $z$. At most $T$ unsuccessful rounds are possible. At residual maximum zero an existing record can simply be repeated. Together with induction on address length this proves the preparation rule, subject to space on the shores.

### Size check

There are at most $`2BT^2`$ subordinate requests to add a default per invocation, counting all unsuccessful rounds. A nested table call replaces the address length by at most its fourth root, and no active address has length below $D$. Thus along any chain there are at most $`1+\lfloor\log_4 a\rfloor`$ active table calls. Include one further level for graph assignments. For at most $T$ direct queries a loose upper bound on added positions is

```math
2T(1+2BT^2)^{3+\lceil\log_4 a\rceil}.
```

This is polynomial in $n$ for each fixed $a$. Choose $n$ large enough that this bound plus $B$ is below $`2^{n-3}`$. The same count applies to every partial execution by bounding the number of **completed** unsuccessful rounds plus the current round at each level. More explicitly, before a first failure of space, each open invocation has at most $T$ completed decreases and could be starting one additional round. At $T$ decreases its residual maximum is already zero and no additional round can begin. Thus it initiates at most $T$ rounds involving $K$. This rules out a first failure and justifies every use of fresh vertices and conditional existence.

## 6. A single oracle against every polynomial clock

Enumerate pairs of deterministic binary oracle programs and positive integer exponents $e$, with time cutoff $`(N+2)^e`$ on input length $N$ and default output zero. Use fresh query tapes or otherwise charge the length of every address. Each polynomial-time separator is covered by some pair, including fixed constants in its bound. One can repeat each pair infinitely often.

For the current pair choose an integer $a$ so that $`T=D^a`$ dominates the clock on $`u_n`$, using the fixed polynomial bound on the length of that challenge. Then take $n$ satisfying Section 5 and making $D$ strictly larger than the previous stage's end. Before the active interval, fill any gap in increasing order of length. Give both entries for each request an attained value there, using only shorter lengths, and set unused bits to zero. The first stage starts with an empty fixed prefix.

Run the clocked machine on the printed challenge $`u_n`$. On prefix queries and fixed zeros give the fixed answers. For every queried variable position supply its default, preparing a fresh matched pair or table entry if needed. Repeated probes see the same answer. There are at most $T$ probes and no query extends beyond this interval. At this point the simulation has one actual transcript and a list of defaults. Its output is a bit $b$.

Choose $`j=1-b`$. Apply the many-observation procedure of Section 4 in world $j$ to exactly the variable positions observed by the machine. Discard all unused defaults. Complete the retained graph with unmatched vertices of colour $j$. Retain all recorded table values. In increasing order of length give unassigned unrequired slots arbitrary bits and unassigned required slots attained values. The recorded required slots are already justified. Their verifications see exactly the bits in their traces, so by deterministic replay they remain valid. This establishes (1) in the interval with common index $j$ for each address length there. The completed oracle preserves the machine's entire execution and forces the opposite answer on its challenge. Subsequent stages cannot affect either claim.

All choices can be made by finite ordered search, including verification of the finite conditional records and packings. Use a computable enumeration, increasing stage boundaries and the explicit size bounds above. The resulting binary oracle is recursive. Unused lengths and entries cause no gaps in (1).

For two opposite promised inputs of the same length, coordinate $`i_m`$ of the menu differs. Yet no single clocked machine works on all explicit promised descriptions with these oracle gates. This includes a machine trying to infer the index via constants, complementary predicates, other encodings, different padded lengths, joint instances or arbitrary adaptive queries to both menu bits. The proof made no promise of coherence of mixed answers across different requests. It supplied every required slot with an individually verified attained answer, including when that answer depends on other table entries.

## Scope of the counterexample

This is a separation for a canonical pair relative to a **single shared oracle**. Neither an ordinary complexity class separation nor a separation for unrelativized constant-locality circuits follows. A proof for the latter settings may exploit the internal implementation of a gate or a uniform menu in a way that fails on arbitrary oracle gates. The construction does not cover any hypothesis imposing a common witness across the answers to all different predicates. Such a hypothesis would change the verification requirement for the menu itself.
