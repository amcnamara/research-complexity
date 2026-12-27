# Short queries can separate the two inspection problems

**Yes.** A single recursive membership oracle permits polynomial inspection per description with the ordinary tape bound and prevents it without that bound, even though both sources are limited to the same squared-logarithmic query lengths. The result holds for nondeterministic writing. Even the hard unrestricted sources write deterministically after making their guesses. No ordinary class separation is assumed.

The [path lemma](splice.md) handles a succession of short probes, including negative replies and arbitrary replays. The [controls](controls.md) describe the logarithmic boundary and a background where polynomial time equals nondeterministic polynomial time. [Ordinary workspace bounds](workspace.md) give a smaller hard-side budget and a unary consequence. [Comparisons](prior.md) and [verification](verification.md) separate prior results and checks from the argument.

## Exact models and claim

Use the [earlier write interface at a fixed revision](https://github.com/amcnamara/research-complexity/blob/fbc9567621a0235acbf5a324fdf031fac45f57eb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-write/write.md#model-and-bounds). A source starts blank, has a finite explicit transition list and finitely many one-sided ordinary tapes with heads initially at zero. A transition moves each head by at most one. It can append at most one bit to an unreadable query tape. A separate one-step query receives the answer and clears the tape. There is no length feedback, nesting or input. Writing may involve nondeterministic choices. Acceptance halts the branch.

Write $`L(t)=\lceil\log_2(t+2)\rceil`$. For the ticket put $`q(t)=L(t)^2`$. We prove more generally the following result for **each** fixed total computable integer function $`q\ge0`$ with $`q(t)/L(t)`$ unbounded. The oracle may depend on $q$.

On input $`(M,c,1^n)`$ with positive integer $c$, ask whether there is a branch accepting at some actual time $`0\le t\le n`$. For that branch every submitted word and the unfinished word at acceptance must have length at most $`c q(t)`$. Since the tape only grows between replies, this also bounds every pending prefix through that time.

* For $`S^A`$ additionally require at most $`cL(t)^2`$ visited cells per ordinary tape, counting cell zero.
* For $`U^A`$ ordinary space is unrestricted.

Malformed descriptions give no. Both inspectors must be deterministic and correct on all inputs. There is one membership oracle $A$ shared with the sources. Inspectors pay for every step and write, with no added query or space cap. Polynomial time per description means one algorithm with a polynomial bound in $n+2$ on each fixed $`(M,c)`$, allowing arbitrary dependence, including that of the degree.

The oracle below gives a one-query polynomial inspector for $`S^A`$. For every correct $`U^A`$ inspector there is one fixed source with $c=40$, never accepting, on which at arbitrarily large $N$ the time is at least

```math
T=2^h,\qquad h=\min\{q(N),L(N)^2\}
```

at **every** bound $`N\le n\le T`$. Along these choices $`h/L(N)`$ tends to infinity. In particular for the ticket the lower bound at $n=N$ is $`2^{L(N)^2}`$. There is also an unrestricted inspector with time $`2^{O_{M,c}(L(n)^2)}`$ for the ticket. These statements concern a uniform inspector tested on one of its slices. A separate algorithm for one description in isolation could hardwire its first qualifying bound, if it exists.

## The graph blocks

Fix any recursive background set $Z$, possibly empty. Words $00z$ return membership of $z$ in $Z$. Graph words have form

```math
01\,1^i0\,1^h0\,a\,b\,x\,y.
```

For $`h\ge8`$ and $`0\le i\le h`$, this block is a graph with $`k=h^2`$ parts, numbered from zero. The $h$-bit fields $a,b$ name parts in increasing order, and $x,y$ are vertex labels of $16h+1$ bits each. There is one word per potential cross edge. Its length is $`35h+i+6\le37h`$. Malformed words, absent edges and all other uncoded words return no.

For column $i$ make a fixed source $`M_i`$. Guess a permissible $h$, then one label in every part. Store the list. Check every pair in increasing part order by a fresh graph query. On any negative reply reject. After successful checking, allow any finite number of idle steps before acceptance. The query words are generated deterministically from stored data, so this source also works under the deterministic writing convention. No branch accepts without a transversal clique in its own column.

The pre-idle work for these choices has an effective polynomial bound in $h+2$ for fixed $i$. The list has $`O(h^3)`$ bits, and even a fresh scan for each of fewer than $`h^4`$ pairs costs polynomial time. Use fixed-length fields, scanning exactly the prescribed widths. An equally valid stage test is a finite timing run with zero labels and positive replies, using a template whose timing is independent of the labels. Whenever this work and the accepting step fit by $N$ and $`h\le q(N)`$, a planted clique gives a qualifying branch at **exactly** $N$ for $c=40$. There is no prefix-time test during the work.

## Store the two bits without changing the interface

A canonical binary header $H$ begins in one, includes the problem tag and self-delimiting encodings of the source, $c$ and $n$. Use $`1^{|u|}0u`$ for a field $u$ and canonical binary integers. Pad the header by zeros to length

```math
\lambda=\max\{n+2,\ 2^{|H|},\ 2^e\}.
```

Choose a positive computable $`a_M`$ such that, for $`s=cL(n)^2`$, at most $`2^{a_M s}`$ possibilities suffice to name an ordinary configuration together with two times at most $n$ and special start and finish nodes. Use fixed bits for the state, fixed symbol fields plus head flags in the first $s$ cells of each tape, two $L(n)$-bit counters and a constant tag. This works since $`s\ge L(n)`$. No pending query is in these names. Take

```math
e_S=\lceil\sqrt{a_M c}\rceil L(n),
\qquad e_U=\max_{0\le t\le n}\min\{t,c q(t)\}.
```

The address stores the indicated bit relative to this same completion of the graph data. Every source query through time $n$ has length at most $`n\lt\lambda`$, so induction on address length defines the answers uniquely. To evaluate them by finite search, fix the **final** time $t$ first and use its constant ceilings on the whole path of exactly $t$ steps. Shorter accepting branches are tested separately. On a one-sided tape, staying in the first $s$ cells is equivalent to visiting at most $s$ cells, since a head cannot skip a cell.

For each fixed description $`2^{|H|}=O_{M,c}((n+2)^2)`$. The restricted inspector computes its address by integer arithmetic and writes the padding in polynomial time, without computing $q$. For $`q=L^2`$, the unrestricted exponent is at most $`cL(n)^2`$ and is easy to compute. Even a polynomial overhead in the length of the address gives the stated unrestricted upper bound. Both inspectors parse malformed inputs separately.

## Keeping all accessible summaries unchanged

Fix one previously unused block $`(i,h)`$, $`T=2^h`$. For now all graph words outside that block have fixed answers. Consider every canonical address shorter than $T$. There are fewer than $T$ of them, since a header must have length less than $h$. An unrestricted address in this list has $`e_U\lt h`$, so **no qualifying branch** probes our block directly. It is legitimate to discard oversized branches before answering any oversized question. Restricted addresses have

```math
a_M cL(n)^2\le e_S^2\lt h^2,\qquad n+2\lt T.
```

### A short restricted summary is a layered program

For a given address, temporarily replace all calls to shorter summaries by constant answers. Other blocks and $Z$ are also constants. The only variables left are edges in the current block. Represent successful restricted computations as follows.

* A boundary following a reply stores the actual time so far, the proposed final time $`t\le n`$, and the ordinary configuration. Start and finish have dedicated names.
* One transition of the layered program represents the entire stretch from a boundary or the start through the next reply. Instantiate every possible source path in the stretch with its exact duration. Check the space and word ceilings at the proposed final $t$. For each allowed reply, use its actual successor. On a block question label this transition by the corresponding literal. On a constant question keep only the correct reply and use a free transition.
* A terminal stretch without another reply checks acceptance at exactly the proposed $t$ and checks the unfinished word. This includes immediate acceptance and a zero-length final stretch after an accepting reply. Do not continue the simulated computation past any halt. At the start allow any $t$ and then keep it unchanged, including when the path has no reply.
* Pad after reaching finish by free transitions at finish. There are at most $n+1$ stretches. Use exactly $T$ layers of transitions.

Every working path yields an actual branch by concatenation. At every internal boundary the query tape is empty and the elapsed and final times agree. No visited-cell budget can be reset by joining stretches because the same initial interval of cells is enforced everywhere. The reverse conversion just cuts a branch at its replies. Arbitrarily many nondeterministic writing choices within one stretch cost parallel transitions, with no increase in layer width. The bound above gives width at most $`2^{h^2}`$. The program is a finite representation of a bit, with no efficiency claim about constructing it.

### Fix the positive paths before choosing a clique

Process accessible addresses in order of increasing length, breaking ties arbitrarily. Maintain a partial assignment of edges of the current block, initially empty. Require that the positive edges admit a proper coloring with $`k-1`$ colors. The invariant is that every processed answer has its recorded value on **every** $`(k-1)`$-colorable extension of the partial assignment.

For an unrestricted address, all relevant answers are constants by the length bound and the invariant on earlier addresses. Record the resulting bit. For a restricted address, use the layered program with earlier answers fixed. If any colorable extension as above admits a working path, record yes and freeze all the path's block literals. There are at most $T$ of them. The extension witnessing the path still works. Otherwise record no. These steps preserve the invariant and are finite, including the test over extensions. Later choices may depend on the path chosen now.

Put all still-unassigned edges to zero. Call the resulting graph $G$. It is colorable as required, because deleting edges preserves a coloring. Fewer than $`T^2`$ block literals have been frozen. All recorded bits are correct at $G$.

### Add direct probes, then change an entire graph

Allow any further list of at most $`T^2`$ block probes to be protected at their $G$ values. Delete from consideration every vertex mentioned in any frozen literal or protected probe, including those with negative answers. Fewer than $`4T^2`$ vertices are removed. In each part choose $`D=2^{16h}`$ surviving labels from the $`2^{16h+1}`$ possibilities. These pools contain only isolated vertices of $G$. All frozen and protected answers are outside the new variable set.

For a recorded **no** of a restricted address, take its program with the recorded earlier constants. Fix all block edges except pairs between these pools at the values in $G$. The resulting program rejects every $`(k-1)`$-colorable graph on the pools. Indeed its union with $G$ is still colorable, since the positive vertex sets are disjoint. This is an allowed extension of the partial assignment at the time of that no. This argument does not presume the earlier bits stay fixed on uncolorable inputs.

By [splicing](splice.md), fewer than a $`T^{-4}`$ fraction of the pure cliques on the pools make that program accept. There are fewer than $T$ addresses. Some one tuple avoids **all** the exceptional sets. Find the first by finite enumeration. Write $G^+$ for $G$ together with its clique.

Now prove in increasing length order that the actual completion at $G^+$ gives every recorded answer. Shorter calls agree by induction. Unrestricted bits cannot directly see this block. A restricted yes keeps its frozen path. A restricted no keeps its value by the choice of tuple for its program with precisely those earlier constants. This proves stability without granting a source access to any other oracle.

## Diagonal and recursion

Enumerate all deterministic oracle programs as $`I_0,I_1,\ldots`$. At stage $j=1,2,\ldots$ take $i$ to be the largest exponent with $`2^i`$ dividing $j$. Thus every inspector has infinitely many trials on **the same** $`(M_i,40)`$. Let the last time cap be zero initially. Choose the first $N$ satisfying

```math
h=\min\{q(N),L(N)^2\}\ge\max\{8,i,j L(N)\},
\qquad h\gt T_{\mathrm{old}},
\qquad N\lt 2^h,
```

and the finite source timing test above. These searches end. Both $`L(N)`$ and the ratio $`q(N)/L(N)`$ can simultaneously exceed any fixed target infinitely often. The graph work is polynomial in $`h\le L(N)^2`$, hence eventually fits by $N$. This uses no regularity of $q$.

Keep earlier blocks and set all other blocks provisionally empty. At the current block build $G$ as above. For every $`N\le n\le T`$ simulate $`I_i(M_i,40,1^n)`$ for fewer than $T$ steps, using the completion at $G$. Protect all its direct block probes, even before a timeout. There are at most $`T^2`$ such probes across these bounds. If any trial returned no, keep $G^+$. Otherwise keep $G$. Use deterministic first choices in all searches.

Each capped transcript is permanent. The trial cannot write a word of length $T$. All direct answers in the block have been protected, and the stability proof covers all shorter summary addresses. Future graph words have length greater than $T$, so induction on length preserves all these answers. Induction on deterministic steps now gives the same transcript, even for adaptive calls to summaries containing other summaries.

The oracle is recursive. Stage computations use only finite graphs, bounded runs, known $Z$, the total function $q$ and evaluation of provisional summaries by decreasing length. To answer a word of length $r$, run stages until the current cap exceeds $r$ and evaluate the corresponding completion. Later stages cannot affect the result at that length.

If $`I_i`$ is correct, no trial in its column can return a timely no. That outcome would preserve the no but plant a qualifying acceptance at $N$ for the same bound $`n\ge N`$. Consequently its column contains only colorable graphs and empty blocks. Its source never accepts. Every tested bound therefore demands no, forcing time at least $T$. Since $`h\ge jL(N)`$ and the same $i$ recurs with unbounded $j$, no polynomial on this fixed slice suffices. No enumeration or estimation of the inspector's degrees was used.
