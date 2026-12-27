# Positive catalogues and positive replies are different resources

Use the [query model and source](queries.md). Write $`B=\bigcup_M B_M`$ for the actual oracle. There are two distinct readings of a positive-catalogue budget.

* For **each call**, use the log size of the set that would return YES at that length, even on a call answered NO. The projection proof works for unrestricted use of the reply.
* Count only words **actually answered YES**. There is a stronger result for positive Turing reductions, and a real failure of the naive proof in the unrestricted case.

## Positive Turing reductions

Use monotonicity in the **oracle set**. For each input, if the machine accepts with a suboracle $`B'\subseteq B`$, it must accept with $`B`$. It suffices to have this implication for the suboracles used below. The standard global definition quantifies over all nested oracle sets, as in [E. Hemaspaandra, Definition 1.1, following Selman](https://arxiv.org/pdf/cs/9906028#page=3). For example, nonadaptive queries with a monotone Boolean accept rule have the implication.

Suppose actual query lengths are at most $`N^C`$ on the donor paths counted. Give all lengths with $`|B_M|\le N`$ free retention. For a run let $`E`$ be the set of **distinct** positively answered words at the other lengths, across the whole run. Define

```math
J_+=\sum_{y\in E}\lceil\log |B_{|y|}|\rceil .
```

For any $`r_n=o(S\log S)`$, the probability of $`J_+\le r_n`$ and fewer than $`c NS`$ work moves on the last quarter is at most $`2^{-\Omega(Sn)}`$ for some $`c\gt0`$. There is no charge here for the number of NO calls, the number of repeats or a reply transcript in bits. All writes, queries and work steps still count in actual time.

**Proof.** Given $`E`$, keep only

```math
B' = E\ \cup\!
\bigcup_{\substack{M\le N^C\\[0pt]|B_M|\le N}} B_M .
```

This is a fixed genuine oracle for all inputs at this source length. On a donor that selected it, all queries have the same true replies by induction from the start of the computation. In particular its pre-cut configuration is reproduced. If we discarded earlier positive calls, even the configuration at the three-quarter cut could change. Every acceptance with this suboracle is sound for the actual oracle by monotonicity. Halting on other inputs with the suboracle is unnecessary.

For this one suboracle $`|E|\le r_n/n`$ and every per-query log catalogue is $`O(n)`$. The [finite bound (1)](queries.md) only needs the counted accepting paths and soundness of all accepting replays. It works on an arbitrary subset of successful seeds, using the original denominator. In (2) the entire query charge is $`O(nV)`$ by incidence. This gives mass at most $`2^{-d}`$ for sufficiently small fixed $`c`$, with $`d=\Theta(Sn)`$. Equivalently recognize the fixed polynomial-size list of polynomial-length words by a prefix tree, reverting to its root at each submission. This analysis permits size-dependent finite state in the records. It gives no free data structure to the reduction.

List $`E`$ in canonical order. For each entry encode a continuation flag, a length with $`\lceil\log(\lfloor N^C\rfloor+1)\rceil`$ bits and its rank among that length's positives. Terminate with one flag. Each charged rank uses more than $`n`$ bits. Thus the list takes $`1+O_C(J_+)`$ bits. A union bound over all such lists of cost at most $`r_n`$ proves the assertion. The suboracle can depend on the donor only **before** taking this union.

**All-positive transcript.** If a run has no negative replies, this last result on that subset does not require monotonicity. For a fixed chosen list use the same suboracle and abort whenever it would return NO. All accepting paths now use only genuine YES replies. No unrestricted accepting path with a negative reply has been justified this way.

## What goes wrong when replies change

**Adaptive order.** First ask $`a`$. On YES ask $`b`$, otherwise ask $`c`$. Return the second bit. As a function of a scripted pair the rule is monotone. With three distinct words the suboracle $`\{c\}`$ accepts while $`\{a,c\}`$ rejects. More positive replies available in the oracle can change which word is asked. A concrete input to the failed thinning inference is a machine that accepts when the first answer is NO or the second answer is YES. Take one donor that asks a word absent from the true oracle and a hybrid that asks $`a`$ present there before asking an absent $`b`$. The empty suboracle accepts both. Thinning loses soundness on the hybrid.

**Repeated word.** Ask the same word twice and accept precisely for replies $`(0,1)`$. This machine is set-monotone since it never accepts with any genuine oracle. Allowing arbitrary false NO guesses while forcing each YES to be true would let it accept on a word in $`B`$. The suboracle proof preserves consistency even for repeated words assembled from different donors.

**One cheap negative.** Take a one-call test on a length-$`M`$ word that copies it to a query and returns the complement of membership. Its work head can stay still. For the actual target $`Y_m(0)`$ with $`m\ge2`$, the only positives are the two constants and $`m`$ variables. The $`2^M-m-2`$ negative words share one reply. Put a single one in the first half for one donor and in the second half for another. Each has Hamming weight one, so each is negative. Splice the two zero halves. The result is a positive constant, and the reply has flipped despite equal lengths, constant control at the cut and the same donor reply. This test decides a different language. It refutes the claimed transcript replay rule, without asserting a fast reduction from the full source.

The local obstruction can be much larger. Fix a small rational $`0\lt\nu\lt\mu`$ and $`s=\lfloor M^\nu\rfloor`$. The middle identity of [Li v3, 8 November, Lemma 5 and (9)](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) applies in exactly the [gate model](queries.md), with the fixed increasing order. For an index set $`I`$ it gives prefixes $`u_i`$ and suffixes $`v_j`$ with $`u_i v_j\in Y_m(s)`$ exactly for $`i=j`$ and

```math
\log |I|\ge s\log s-O_\nu(s\log m),
```

with the constant depending only on the exponent. One can also repeat [the direct packing and conflict argument](../tape-scale-stream/cut.md) with no tail budget, since the estimates there need only a fixed exponent strictly between zero and one. Suppose a label depends only on the first half and permits its arbitrary replacement by an equally labeled first half on **every negative reference word**. If $`i\ne j`$ have equal labels, replace $`u_i`$ by $`u_j`$ on $`u_i v_j`$. That changes the answer to YES. All these prefixes have negative completions. Thus this kind of label needs at least that many bits in the worst case, even for one negative call. The upper estimate is $`s\log s+O(s)`$ by [the gate count](../tape-scale-stream/cut.md) and the outside label. The comparison is about context-independent fragment labels. It allows other proof methods or certificates depending on both halves.

**Ignored output.** A machine may stream the whole input as a query, take the identical local transition on either reply and decide a separate property. Omitting the indifference flag's label as in [the record](queries.md) makes its projection cost zero. The physical writes still take time. Counting all raw bits as necessary information in an oracle would overstate this example.

## Another price for unrestricted negative calls

For a named query $`i`$ with negative answer, fix its common pre-cut positions. Let $`\tau_i`$ be the fewest additional positions of the actual word that suffice to rule out all positives at that length. This is the size of a zero certificate for the remaining predicate, in the sense of [the definition of a certificate](https://cs.uwaterloo.ca/~s4bendav/files/CS867QIC890S22QueryBasics.pdf#page=8). The choice of certificate can see the entire reference word. It is an analysis device.

Instead of the projection label for this query, choose such a certificate and specify its positions and values **only to their owners**. Use one mode flag for each query appearing at a visit boundary. Each incident packet with nonempty $`U_{ip}`$ encodes the number of marked bits there in $`\lceil\log(M_i+1)\rceil`$ bits and the list of their coordinates and values in at most $`c_i=\lceil\log(M_i+1)\rceil+1`$ bits per mark. The count is at most $`M_i`$. The fixed fields tell the decoder which lists to expect. Matching local records forces every certified bit to survive. An empty certificate uses only flags and counts. No tuple of negative words needs to be listed.

Choose the cheaper mode separately for each negative query on the reference path, with fixed tie breaking. The mode and count fields cost $`O_C(nV)`$ in total by incidence. The remaining price can be bounded by

```math
\sum_{i\ \mathrm{positive}}\min(w_i,p_i h_i)
+\sum_{i\ \mathrm{negative}}\min(w_i,p_i h_i,c_i\tau_i).
```

Both sums here run over named queries. With $`F`$ enlarged by a constant factor in [the finite event (1)](queries.md), this expression may replace $`H`$. The same power-scale movement bound follows, for instance, if the sum of the log catalogue prices on positive calls is $`o(Sn)`$ and the total number of marked bits on the negative calls is $`o(N/n)`$. Ignored calls can be dropped by the earlier indifference rule. All these are sufficient conditions. The identity obstruction concerns the context-independent rule. A certificate chosen jointly from the entire word may be cheaper.
