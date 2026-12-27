# Coarse first times at one recursive oracle

CLOCK · [precision criterion](precision.md) · candidate

Fix a unary polynomial-time precision function $h$. Put $`b(j)=\min(j,h(j))`$ and $`g(x)=\max_{1\le j\le x} b(j)`$. Assume $`\liminf_{x\to\infty}g(x)/x=0`$. We construct **one recursive oracle** $A$ at which a weak compiler exists with error (1) of [the precision note](precision.md), while no effective compiler preserves every inclusive answer. The original question is the instance $`h=0`$.

This part gives the short certificates, their consistency and the weak compiler. The [deterministic diagonal](diagonal.md) specifies the remaining bits of the same oracle and defeats all inclusive compilers, including ones with no computable degree bound.

## Access and free data

Use exactly the [charged interface](../logic-clock-recoding/oracle.md#interface) at `12dd9ae980e52c73252746e6fb130cfc373ff185`. The compiler, map, source, verifier and any inspector may all use the same membership oracle. Start a question empty, append at most one bit per step, and use a separate reply step that clears and resets it. The pending word is otherwise unreadable. Charge writes, the origin, the cell reached after writing and terminal destinations. The two-head verifier must obey **both** the original unit squared-logarithmic gap and a separate $`L(m)^2`$ limit on visited question cells on every word of length $m$. It receives no length or overflow signal. No ordinary verifier is assumed to have this access.

Call powers of two $`\ell\ge64`$ levels. We use two disjoint kinds of address, returning zero on other strings. All data below are finite at a fixed index, although the arrays may be very large.

* **Raw words** start with zero. At certain levels $k$ called stages, a column $i$ has one potential word of each length $`m\in[2^k,2^{k+1})`$ beginning $`0\,1^i0`$. Each remaining suffix is sampled independently and uniformly. At such a stage the raw choice activates at most one of its potential words, making only that one return yes. Other lengths outside the stage intervals have no active raw words. The [stage schedule](diagonal.md#stages-and-programs) is computable from $h$ before sampling.
* **Certificate arrays** occupy addresses

```math
 1\,1^\ell0\,z\,y\,r,\qquad
 |z|=w_\ell=1+\log_2\ell+g(\ell)+1,\quad
 |y|=\ell^2,\quad |r|=16\ell .
```

For each $`(\ell,z,y)`$ sample the $`2^{16\ell}`$ bits indexed by $r$ uniformly subject to even parity, independently across triples. Use independent fair bits for all but the last entry, then set that entry to balance the rest. At level $`\ell`$ choose an independent uniform key $`Y_\ell`$ of length $`\ell^2`$ and position $`R_\ell`$ of length $`16\ell`$. All samples are independent of raw data. A **label** $`v_\ell`$ is a string of length $`w_\ell`$. For the zero label leave the level unchanged. For any other label flip just the bit with $`(z,y,r)=(v_\ell,Y_\ell,R_\ell)`$. Thus only the named pair of label and key has odd parity, if any. There is no separate table of answers in the oracle.

The label values will depend on the computations with this very oracle. First we work with arbitrary choices of labels and raw activations. All probability estimates concern the initial fair bits. We will choose a recursive fixing by excluding finite bad events.

## The required labels

Enumerate all unrestricted blank oracle machines by natural numbers, with invalid syntax replaced by a rejecting machine. At level $`\ell=2^u`$ assign the machine with index $`e=\nu_2(u+1)`$, the number of trailing binary zeros. For fixed $e$, consecutive assigned levels have ratio $`2^{2^{e+1}}`$. The first such level is computable. If the preceding assigned level is $p$, the current block of times is

```math
 2^p-2\lt t\le 2^\ell-2.
```

Use $p=0$ at the first assignment, so time zero is included. These blocks partition all finite times for the fixed machine.

At level $`\ell`$ look at the actual least accepting time through $`2^\ell-2`$ with the current oracle. Return the zero label if there is no such time or it is in a previous block. Otherwise encode a leading one, $`j-1`$ in $`\log_2\ell`$ bits for $`j=L(t)`$, then the first $`g(\ell)+1`$ bits of the canonical numeral for $`t+1`$, extending by trailing zeros if necessary. Since $`1\le j\le\ell`$, this has the prescribed length. The target at a level is computed from just one **least** time. Different levels need not agree on a full vector of exact accepting times.

## Stability under a change of label

At each $`\ell`$ impose the following finite requirement for **all** raw choices at stages $`k\le\ell`$ and **all** labels below $`\ell`$. With later labels zero, replacing the zero label at $`\ell`$ by any particular nonzero label must preserve the least time through $`2^a-2`$ of the assigned machine at **every** level $`a\le\ell`$, with absence also preserved. No raw word at a later stage is reachable in these computations.

Fix these choices and a replacement label. At either endpoint take one canonical earliest accepting path for every level $`a\le\ell`$ having a finite hit, for example the first in instruction-index order among the shortest. This selection depends only on the visible oracle at that endpoint. There are at most $`\ell 2^\ell\le2^{2\ell}`$ query occurrences per endpoint in total. If a tested first time changes, the earlier path at one endpoint has to query the flipped bit. Otherwise the identical adaptive history works at the other endpoint and contradicts minimality or absence. One must allow either endpoint to be earlier.

Condition on the key and the fixed choices. At the unchanged endpoint $`R_\ell`$ is uniform and independent of the entire visible oracle. At the changed endpoint it is **also** uniform and independent of that endpoint's oracle. For each fixed position, flipping it takes the uniform even row bijectively onto the uniform odd row. The rest of the table is independent. Thus even an accepting path chosen after seeing that endpoint has hit probability at most the number of its query occurrences divided by $`2^{16\ell}`$. A union bound at the two endpoints gives at most $`2^{1-14\ell}`$. Independence between the two oracles is unnecessary.

There are at most

```math
 \prod_{k\le\ell,\ k\ {\rm stage}}(2^k+1)
 \le 2^{3\ell}
 \qquad\text{and}\qquad
 2^{\sum_{a\le\ell,\ a\ {\rm level}}w_a}\le2^{4\ell}
```

raw and label choices respectively, since all levels are dyadic and $`w_a\le2a`$. This counts the replacement itself. Thus the probability that the finite requirement fails anywhere at level $`\ell`$ is at most $`2^{1-7\ell}`$. These are unconditional estimates. In particular they are taken **before** choosing the labels from the machine behavior or activating a raw word.

## Removing the apparent circularity

Suppose these requirements hold. For a fixed level $a$, its test in the presence of **arbitrary later labels** is unchanged if one sets all labels from $a$ onward to zero. Indeed only questions of length at most $`2^a-2`$ can be asked. Levels larger than that are already irrelevant, even to adaptive paths. Start there and turn off the remaining labels in decreasing order through $a$. At each change all still larger levels are off and the finite requirement applies at that changed level to the test at $a$. Earlier labels can have arbitrary values. No limits of simulated runs are involved.

Now for any raw choices define the labels by increasing levels. Compute the required label from the actual earlier labels and with all current and later labels zero. The test just proved guarantees the same required label with **all** final answers. Moreover the label at $a$ depends on raw activations only at stages $`k\lt a`$. Direct probes cannot reach lengths $`2^a`$ and above, and the earlier labels have the same property inductively. This restriction on activations holds for fixed sampled arrays. Their unmodified bits remain visible everywhere. The [remaining requirements](diagonal.md) make the fixing and the choices recursive.

## A single verifier for each source

Given a source, compute its index $e$ in the explicit enumeration. On a binary nonnegative argument $x$ a nondeterministic simultaneous procedure performs the following test. Guess an assigned level $`\ell`$ up to $`D_e L(x)`$ for an effective constant $`D_e`$ at least the first assigned level and the ratio of consecutive ones. Guess a width $`w\in[1,2\ell]`$, a nonzero label of that width in the positive format and a key $y$. Test that their row has odd parity by writing and asking each full address once, in order. Recover the indicated $j$, take the recorded leading bits through $j$ and complete any missing low bits by zeros. Check canonical syntax and require this numeral to equal $`x+1`$.

For an empty source all its labels are zero. For a nonempty one just one assigned level has a positive label, with just one odd row. The recovered integer $`x=q`$ satisfies $`L(q)=L(t)=j`$. Its level is in range because either it is the first assignment or $`j\gt p`$. If $`g(\ell)+1\ge j`$, then $q=t$. Otherwise, with $`h_0=g(\ell)`$,

```math
 0\le t-q\lt 2^{j-1-h_0}
 \le (t+1)2^{-h_0}
 \le (t+1)2^{-b(j)} .
```

In particular $`q\ge \lceil t/2\rceil`$ also holds just by retaining the highest bit. All branches have effective time $`2^{O_e(L(x))}`$ and space $`O_e(L(x)^2)`$. Each full question has length $`\ell+2+w+\ell^2+16\ell`$. Charge the origins and destinations too. Reuse question cells. Enumerating $`2^{16\ell}`$ addresses at polynomial time per address fits the time allowance.

**Computing widths.** The unary polynomial-time algorithm for $h$ might use more than quadratic space. This explains the width guess. Use exactly $w$ label bits followed by the fixed-width key and position. A wrong width gives only malformed questions at that level since the prefix fixes $`\ell`$ and both remaining lengths are fixed. All replies are then zero, so odd parity is impossible. Parse the number of retained bits from the successful width. No branch actually needs to compute $g$. The oracle construction itself can compute it in unrestricted finite time.

Apply the [literal timer and fill](../logic-clock-recoding/literal.md#three-interfaces-reused-from-the-clock-results) with the [charged extension](../logic-clock-recoding/oracle.md#interface). This gives one promised verifier with no accepted length or the singleton $`\{P_M(q)\}`$ for an effective strictly increasing polynomial $`P_M`$ independent of the raw choices. The timer absorbs constants for all initial cells, pending queries and final moves. In the history comparison the next pending cell is marked in the paid row and its shift or reset checked before an actual append or reply. Thus invalid prefixes cannot force an overlong question. The all-word head bound and halting apply also off the unique length.

Return the literal unary map $`F(n)=P_M(n)`$, including the cost of writing its output. Its first positive translated bound is exactly $q$, proving (1). The timer even gives $`P_M(q)\ge2q\ge t`$. The same compiler works for every raw choice with the prescribed labels. The construction gives the verifier a nondeterministic way, via its input words, to certify a coarse time. It gives the caller no direct readout of a label.
