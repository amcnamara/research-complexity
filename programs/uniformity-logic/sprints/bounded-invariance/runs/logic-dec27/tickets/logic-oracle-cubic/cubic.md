# The cubic ordinary space bound suffices for separation

**Yes.** There is a single recursive membership oracle $A$ with a uniform deterministic inspector running in polynomial time per description for the smaller space bound and no such inspector for the larger bound. No unrelativized separation is assumed. The [finite path argument](prefix.md) is the new step. It permits a witness with just $h$ vertex labels of $`O(h)`$ bits apiece, even against short computations of width $`2^{h^2}`$ using either sign of any edge any number of times.

The [space boundary](boundary.md) includes sparse increases of the hard limit and a converse under explicit computability assumptions. The [unary consequence](unary.md) uses one additional type of summary. See the [formal coverage](formal.md), [finite tests](checks.md) and [prior results](prior.md). Independent review should check in particular the translation at reply boundaries and the two inductions on summary addresses.

## Model and quantitative statement

Use [the pinned model](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/short.md#exact-models-and-claim). A source has a finite explicit transition list, blank one-sided ordinary tapes starting at cell zero and no input. Each head moves by at most one. Each step may write at most one bit onto a single unreadable append-only query tape. A separate charged step submits its contents for a membership reply and clears it. There is no length feedback or nesting on that tape. Writing may be nondeterministic. Acceptance halts the branch.

On $`(M,c,1^n)`$ with positive integer $c$ ask whether any branch accepts at actual time $`t\le n`$, possibly zero, meeting the following bounds through that acceptance. Put $`L(t)=\lceil\log_2(t+2)\rceil`$.

* Every submitted word and every pending prefix, including the unfinished word at acceptance, has length at most $`cL(t)^2`$.
* On each ordinary tape count the origin and every visited cell, including after the terminal step. For problem $`S_p`$ the limit is $`cL(t)^p`$. Compare $p=2$ with $p=3$.

Both tests use the **final** $t$ throughout. Invalid descriptions give no. Each inspector is one deterministic program, exact on all inputs, paying for all operations including writing on the same membership interface. It has no other query or space bound. Its polynomial in $n+2$ may depend arbitrarily on the description $`(M,c)`$, including in degree.

The constructed $A$ gives one-query inspectors for both problems, in time

```math
2^{O_{M,c}(L(n)^{p/2})}.
```

For every correct inspector for $`S_3`$ there is one fixed description that **never accepts** and on which, for arbitrarily large $N$, the inspector takes at least
```math
T=2^h,\qquad h=\lfloor\sqrt{L(N)^3}\rfloor
```
steps at every horizon $`N\le n\le T`$. At $n=N$ this matches the order of the logarithm of the upper bound. A separately selected algorithm could hardwire the answer on that one slice. The result concerns uniform inspection.

## Graph data and the one source per inspector

Reserve $00z$ for a fixed recursive background $Z$, which may be empty. Words

```math
01\,1^i0\,1^h0\,a\,b\,x\,y
```

represent edges of block $`(i,h)`$, where $`0\le i\le h`$ and $`h\ge8`$. The graph has $k=h$ parts. The two $h$-bit fields $a,b$ are part indices in increasing order starting at zero. The two $`16h+1`$-bit labels $x,y$ name vertices in those parts. Each possible cross edge has one address of length $`35h+i+6\le37h`$. Return no for malformed or unused addresses and absent edges.

For column $i$ the fixed template $`M_i`$ guesses $`h\ge\max\{i,8\}`$ and one label per part. It stores the labels, then writes each pair query deterministically from the list. It rejects upon any negative reply. After the last positive reply it may idle for any finite number of steps and accept. Only a transversal clique in its own column can cause acceptance.

An absolute integer $`c_*\ge40`$ suffices for all templates. For example, keep one consecutive list with delimiters and endmarkers, occupying at most $`h(16h+2)+2`$ cells. Keep unary $h$, the loop indices, fields, markers and copies on separate tapes, each with at most $`O(h)`$ cells with absolute constants. Emit the column prefix from control, testing $`h\ge i`$ by a scan with $i$ in control. Reserve slack for the initial cells, turnarounds and final moves. These explicit tape bounds admit a computable common $`c_*`$ giving at most $`c_*h^2`$ cells per tape. Even rescanning the whole list for each pair takes polynomial time in $h$ for fixed $i$. The pre-idle work on positive replies can have label-independent timing by fixed-width scans.

At the displayed choice of $h$ the graph work plus acceptance eventually fits by $N$. We can test this at each proposed $N$ by a finite timing run with zero labels and all positive replies. The ordinary bound holds because $`h^2\le L(N)^3`$. The word bound holds because $`h\le L(N)^2`$. Thus any clique in this block gives a qualifying acceptance at **exactly** $N$ by choosing the idle duration. This one branch qualifies for every larger horizon.

## Storing both inspection answers

Use canonical self-delimiting binary headers $H$ beginning in one with a tag for $p$, then fields encoding $M,c,n$, the last two in canonical binary. A field $u$ can be written $`1^{|u|}0u`$. Pad by zeros to the following length.

```math
s=cL(n)^p,\qquad
e=\left\lceil\sqrt{a_M s}\right\rceil,\qquad
\lambda=\max\{n+2,2^{|H|},2^e\}.
```

Here $`a_M`$ is a computable positive integer. Choose it so that $`a_Ms`$ bits suffice for a state, the first $s$ cells of each ordinary tape with a head flag at each position, **two** times up to $n$, and tags including dedicated start and finish names. Fixed fields for tape symbols and state suffice since $`s\ge L(n)`$. The word currently being written is absent from these names.

Store the actual $`S_p`$ answer at that address relative to this same oracle. For any completion of the graph blocks the definition is by increasing address length. Every query on a candidate branch has length at most $`n\lt\lambda`$. Test by finite enumeration for each proposed final $`t\le n`$, imposing the bounds for this $t$ on each step, including a possible acceptance on a reply and any last unfinished word. The padding and malformed-address conventions give unique bits. A fixed description gives $`2^{|H|}=O_{M,c}((n+2)^2)`$. Computing the fields and writing the padding with binary counters takes time polynomial in the address length on that slice. This proves the promised upper bounds.

## Why shorter summaries cannot reveal the change

Fix a fresh block $`(i,h)`$, set $`T=2^h`$, and hold all other graph words fixed. A summary of length less than $T$ has header length less than $h$, so there are fewer than $T$ such addresses in total. For **either** tag of such an address,

```math
n+2\lt T,\qquad a_M cL(n)^p\le e^2\lt h^2.
```

Even a short cubic summary might directly query this block. Both kinds are therefore treated as programs on the edge bits.

### From replies to transitions

Order accessible summaries by increasing length. For each one, supply the answers of earlier summaries as constants provisionally. Apart from the current block all remaining replies are fixed. Model each candidate accepting computation by a layered nondeterministic program.

1. Start with a choice of final time $`t\le n`$, folded into the first transition. At a boundary after a reply record $t$, elapsed time and the ordinary configuration. The query tape is empty.
2. A transition represents one possible stretch of source steps through the next reply. Enumerate every such stretch with its duration, charged appends, head moves, query length, and successor after the reply. Keep the correct response to a constant question. For a current block question attach the edge literal of the selected sign. Allow parallel transitions for all choices within a stretch.
3. Allow a terminal stretch without another reply, ending at acceptance exactly at $t$, checking the unfinished word. This accounts for zero replies, initial acceptance and a zero-length tail after a reply that accepts. No stretch continues through a halt.
4. Enforce the ceilings at the recorded $t$ in every stretch, checking head positions before and after moves. Starting at cell zero and moving by at most one makes the test of staying inside the prescribed initial interval equivalent to the total visited-cell test. This prevents a reset of the space charge at a boundary.
5. There are at most $n+1$ stretches. Pad at the dedicated finish by free transitions to give exactly $T$ steps. These state names give width at most $`W=2^{h^2}`$.

Cutting at replies gives such a path from any qualifying computation. Conversely the agreement of elapsed time, final time and ordinary configurations, together with the empty query tape at each join, lets one concatenate stretches into an actual branch. The endpoint bounds and a consistent choice of graph give precisely the source answers. Constructing this finite representation need not be efficient.

### Preserve positive paths and control every negative answer

Begin with no frozen block literals. Process the summaries in the stated order, using the earlier recorded answers. Throughout, each recorded bit must be correct on **every** $`(h-1)`$-colorable graph extending the assignment so far.

For either tag, if some such graph supports an accepting path in its program, record yes and freeze all its current-block literals. This costs at most $T$ literals and leaves that graph as a legal extension. Otherwise record no. The invariant follows by induction since only shorter summaries can be queried. All tests are finite. After processing, put every unassigned edge to zero to obtain $G$. Its positive edges are a subgraph of a legal extension. Fewer than $`T^2`$ literals have been frozen.

In addition protect any list of at most $`T^2`$ direct block probes at their answers on $G$. Remove from consideration all vertices incident with a protected or frozen question of **either** sign. Fewer than $`4T^2`$ vertices are lost. Of the $`2^{16h+1}`$ labels per part choose $`D=T^{16}`$ fresh ones. These vertices are isolated in $G$.

For each recorded no, hardwire the recorded earlier answers and fix all edges except the pairs within these fresh pools to their values in $G$. This program rejects every $`(h-1)`$-colorable graph on the pools. The union with $G$ would be colorable by disjointness of positive supports and would extend the assignment when the no was recorded. The [finite bound](prefix.md#parameters-for-the-oracle) now puts the fraction of pure transversal cliques on the pools that this program accepts below $`T^{-4}`$.

Choose one tuple outside the union of all these exceptional sets, possible since there are fewer than $T$ addresses. Let $G^+$ be $G$ together with just this clique. Every direct protected probe agrees. To check the actual summary answers at $G^+$, induct again by length. The earlier answers now agree by induction. A yes retains its frozen path. A no remains false by the choice of tuple applied to exactly that history. This second induction covers calls from cubic to square summaries, the reverse calls and repeated alternation. We have used no prior assumption that the answers on an uncolorable graph stay fixed.

## One recursive completion

Enumerate the deterministic oracle inspectors as programs $`I_0,I_1,\ldots`$, without clocks. At stage $`j=1,2,\ldots`$ take $i$ to be the exponent of two in $j$. Every column recurs infinitely often. Choose the least $N$ passing the source timing test and

```math
h=\lfloor\sqrt{L(N)^3}\rfloor\ge\max\{8,i,jL(N)\},
\qquad h\gt T_{\rm old},\qquad N\lt T=2^h ,
```

where the previous cap starts at zero. The ratio $`h/L(N)`$ tends to infinity, and polynomial work in $h$ eventually fits by $N$. Retain the older blocks and leave all other blocks provisionally empty. Obtain $G$ for the new block as above.

For every $`N\le n\le T`$ simulate $`I_i(M_i,c_*,1^n)`$ for at most $T-1$ transitions at the provisional completion with $G$. Protect all direct block probes on these runs, including on timeouts. There are at most $`T^2`$ such probes. If any trial returned no, install $G^+$, and otherwise install $G$. Use deterministic first choices for the finite searches.

All these transcripts persist. The trials cannot write a word of length $T$. The shorter summaries and direct probes agree under the change. Future graph addresses are longer than $T$, hence cannot affect any relevant summary by induction on length. Determinism gives the same trials step by step. To evaluate any word, compute stages until the cap exceeds its length and evaluate that provisional completion. Each stage uses only finite searches and decreasing-length evaluation with a recursive background. This is a recursive oracle.

If $`I_i`$ is correct for $`S_3`$, no timely no in column $i$ is possible. It would have installed a clique giving a qualifying acceptance at $N$ and preserved the no at some $`n\ge N`$. Hence every graph in that column is colorable with one fewer color than its number of parts, or empty. Its one fixed source never accepts. Correctness therefore demands no on every trial, and all those replies must take at least $T$ steps. Infinitely many trials have $`h\ge jL(N)`$ with unbounded $j$ on this very description. This defeats every slice polynomial.

The earlier [workspace refinement](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/workspace.md#two-bounded-workspaces) required an unbounded extra factor above the cubic space limit. Only the number of jointly stored labels caused that loss. The argument above also supplies a time upper bound for the cubic problem by storing its own answers with padding charged to their configuration widths.
