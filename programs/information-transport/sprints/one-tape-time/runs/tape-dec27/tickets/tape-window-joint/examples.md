# Testing the joint charge on actual paths

Use the notation and finite laws of [the price identity](joint.md). All costs below include stalls and the final answer. The first two examples have a separate pausable read-only one-way input and one initially blank work tape with a fixed alphabet. Every cut specifies time, state, heads, current input symbol and the finite work region in use. Binary work cells suffice by representing a logical cell with a fixed-length block, blank all zero. Read and rewrite the full block and return to the designated boundary in a fixed number of steps per action, padding by stays and advancing input only on the last microstep. Under this coding all the stated seam equivalences are unchanged.

## Shared string with independently variable private bits

For $`m\ge3`$ take a header $`1^m0`$ followed by exactly $m$ blocks. Block $i$, numbered from one, is $`0v_i u`$ for odd $i$ and $`0v_i u^{\mathrm{rev}}`$ for even $i$. Here $u$ and $v$ are arbitrary binary strings of length $m$. Then

```math
N=m^2+3m+1,\qquad h=\log_2|Y|=2m .
```

The language is the union over these parameters. Length determines $m$ uniquely. This extends the [alternating control](../../../../../../BASELINE.md) by the independent bits, delimiters and exact count.

One fixed deterministic machine writes a row of $m$ cells during the unary header, marks its endpoints and returns to the first cell with input paused. Check the terminator and the lower bound on $m$. At each block require zero and consume one arbitrary bit, with identical actions on either value. Traverse the row once with one input symbol per cell, writing $u$ on the first traversal and checking each later symbol against the stored one. Stay at the end to reverse. On a separate track mark the first unmarked cell encountered on each traversal. Reject if a traversal found none. On the end marker at a block boundary, scan the row once to ensure every cell is marked and give the sole decision. This enforces exactly $m$ traversals. Check for a missing header, delimiter, private bit or data symbol at its point of use. An incomplete header takes only the steps to read it. The return and final scans each cost at most a constant times the header length. Every other sweep step is charged to the current block, including partial traversals. This proves linear time on malformed strings too.

Sample uniformly at the stated length. Cut just before the delimiter of each block after the first. The header goes with the first block and the final check with the last. Nothing in the schedule depends on a private bit. At each cut the input symbol is zero, the stored row is $u$, and the marks and ports apart from the data track are fixed by length and cut index. Give a slot both of its incident cuts where present. **Each local record and the joint vector are equivalent to** $u$. For any reference, the local donor set has size two. To realize any of the $`2^m`$ hybrids, take for each slot a donor with the same $u$ and the desired $`v_i`$, ignoring the other private bits. Adjacent complete configurations match on the recorded data, including the symbol under the paused input head. The combined word has the chosen private vector and the same $u$, so all choices are accepted, with the very same record.

Each block individually recovers $u$ and its private bit. Thus, writing $D$ for the sum of fixed projection entropies,

```math
D=m(m+1),\quad H(R)=m,\quad B=m,\quad H(A)=2m,\quad
D-H(A)=m(m-1).
```

The uncorrected comparison $`D\le h+H(R)`$ fails already at $m=3$. The corrected bound $`D\le H(R)+B+D-H(A)`$ is exact. Equivalently the sum of local entropy losses is $`m^2`$ and one description costs only $m$. The whole discrepancy is the shared payload. The catalogue comparison with $`B\le h`$ alone gives zero, whereas retaining the true $B$ gives the actual $m$ bits. Neither calculation forces repeated transport of fresh information. The machine simply uses the same stored row again.

## Independent pairs and marks chosen from the run

Use a header $`1^k0`$ and $k$ frames $`0a_i00b_i`$ for $`k\ge1`$, with independent fair $`a_i,b_i`$. A fixed machine can count frames with a row of $k$ marks from the header, returning one cell per frame, and check the constant shape by finite control. Consume all variable bits in fixed time. A frame starts and ends with no variable data kept from other frames. Frame boundaries and one interior cut per frame give two slots per frame. Include the header in the first slot. The full catalogue at this length has log size $`2k`$.

**Fixed cut.** Cut after $`0a_i`$ and retain $`a_i`$ in the scanned work cell through that cut, erasing it at a fixed step before leaving the frame. Each adjacent slot sees the same bit. The first slot's local tuple is fixed. The second supplies either value of $`b_i`$. The independent product keeps every $`a_i`$ and chooses all the $`b_i`$ freely. Thus $`D_f=D_s=D_\times=2k`$, $`H(R)=B=k`$ and there is no overlap. One joint price is exact even though the sum of individual record entropies is $`2k`$.

**Post hoc cut.** Ignore both bits in the machine. In the analysis choose the cut after $`0a_i`$ if they agree, after $`0a_i0`$ otherwise. Both cut positions see a zero. No bit-dependent tape or state survives at either cut. The record and partition are equivalent to the vector of parities. Conditional on either parity each slot still has two values. In a frame of parity $p$, take the first part from the pair $`(a,a\oplus p)`$ and the second from $`(b\oplus p,b)`$. This produces any desired $`(a,b)`$ with the reference cut, including pairs of the other parity. All frames can be varied simultaneously. The analysis might place a different cut on this new run.

Here the same credits and joint entropy coexist with $`B=2k`$. Every box is all of $Y$ and each word is covered $`2^k`$ times. Both $`H(R\mid Z)`$ in (1) and $`\mathrm{TC}(V\mid R)`$ in (2) are $k$ bits. All other slacks on the first line of (1) and in (2) vanish. This saturates the multiplicity bound. The inputs were independent before revealing the mark. Even determinism plus exact replay does not justify disjointness for an ex post choice of cut.

## Bias from pricing selected values under fresh marginals

Let $`X=T^k`$ denote $k$ copies of a bit with $`\Pr[T=1]=p=1/4`$, $`k\ge2`$. A deterministic one-way check of equal bits recognizes the support. Assign one bit per slot when $T=1$, and all coordinates to the first slot with the others empty when $T=0$. Each local set of positions already identifies $T$. Use those sets as records. Each local tuple is then fixed and replay can keep the reference. Put $`b=H(T)`$. Direct substitution gives

```math
\begin{aligned}
H(A)&=H(R)=b,\qquad D_s=B=0,\\[0pt]
D_f&=(kp+1-p)b,\\[0pt]
D_\times&=kp\log(1/p)+(1-p)\log(1/(1-p)),\\[0pt]
D_\times-D_f&=(k-1)p(1-p)\log((1-p)/p).
\end{aligned}
```

The partition costs less than a bit in expectation. Using the fresh correction for selected prior surprises nonetheless loses a quantity linear in the number of slots. Counting raw tuple entropies here gives $kb$, entirely due to the selection encoded by the tuple or its length. The catalogue has size two, independently of $k$.

## Replay

Run `python3 -B checks.py` in this directory. [The check](checks.py) constructs the logical tape seams, enumerates all local products for $`m=3,4,5`$, and checks all one-bit edits, a truncation and an extra block per accepted word at these sizes. It tests both rules for $`k=1,2,4`$ frames and the bias for $`k=2,8,100`$. It also randomizes the partition and marks on two biased independent coordinates, where the tagged entropy exceeds word entropy by one and the moment in (7) is exactly one half. Counts, probability masses and the moment are rational. Entropies and divergence comparisons use floating point. The tests operate on logical symbols and sets, with the machine implementations and unbounded families justified by the arguments above.
