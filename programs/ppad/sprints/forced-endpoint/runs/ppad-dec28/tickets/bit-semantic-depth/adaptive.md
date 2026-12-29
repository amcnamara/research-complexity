# A matching lower bound for adaptive single-bit probes

**Candidate theorem.** For fixed locality $K=3$ the deterministic exact worst-case depth for the forced endpoint colour is $`\Theta(m\log m)`$ when one probe names a map, a vertex and an output coordinate. This holds for adaptive trees and fixed lists, even restricting to one other endpoint. The lower bound uses the [hidden chain family](family.md), where every nontrivial component consists of the same number of path steps in every instance of a given length. The argument permits queries at every vertex, with no printed access and free computation. It gives no superpolynomial lower bound in the printed length.

The key choice in the proof is **which row to activate next**. It must be consistent with old answers. It also needs to be a possible parent for many more rows, even after another batch of probes. A row by itself may pass the first test and fail the second.

## Parameters and signatures

Take $k\ge 11$, $`n=2^{2k}`$ and $b=n/8$. We keep two opposite completions through $kb$ adaptive queries. Time starts at the seed's $`u_0=2`$. Reserve $k+1$ disjoint consecutive windows in increasing order in $`\{3,\ldots,n+2\}`$, each containing $`2^k+1`$ times. We use the inequalities

```math
(k+1)(2^k+1)\le n,\qquad 2k+2\le b,\qquad (2k+3)2^k\lt b/8.
```

Indeed $`64(2k+3)\lt 2^k`$ holds starting at $k=11$ and propagates by doubling. The first two inequalities follow from the same estimate.

The [signature test](family.md#what-a-past-probe-can-exclude) uses $`A_i(p)`$ for the data supplied at position $p$ on successor probes of hidden row $i$, and $`B_i(u)`$ for the supplied clock bit at $u+1$ on predecessor probes of that row. Call a row light if it has received at most $k$ such probes in total. At most $b$ rows are heavy in the entire budget. On a light row, either signature has at most $`2^k`$ values. In particular there are two times $`d\lt u`$ of the next window with $`B_i(d)=B_i(u)`$. No previous time needs to be guessed by the tree or the adversary.

## Many choices of the next parent

Use ordinary positions $p\in[n]$ as columns. In light row $i$, call column $p$ bad if

```math
\#\{a\in[n]:A_i(a)=A_i(p)\}\le 2k+3.
```

There are at most $`(2k+3)2^k`$ bad columns per light row, by counting the small signature classes. Consequently the number of bad incidences across light rows is less than $`nb/8=b^2`$. In **any** set of at least $b$ candidate columns, some column is bad in fewer than $b$ light rows. Otherwise just those columns contribute at least $`b^2`$. Choosing this column as the next row index will leave many options when it in turn becomes a parent.

## The adaptive transcript

After $j$ batches the adversary has committed $j$ active rows, with one distinct unused index reserved per row. On probes so far the replies equal those of this partial chain interpreted as a completed instance, with all uncommitted rows inactive. In addition at least $b$ rows are available for the next step. An available row $i$ is light, is neither active nor reserved, and satisfies

```math
\#\{a\in[n]: A_i(a)=A_i(p_j)\}\gt 2k+3 .
```

Initially all rows are available, since even the seed column has the empty signature on all rows.

1. Choose an available index $i$ that is bad as a column in fewer than $b$ light rows. The preceding count applies to the available set, even though it depends on the complete transcript.
2. In row $i$ choose an unused index $a$ with $`A_i(a)=A_i(p_j)`$, avoiding the $2j$ previously used positions and $i$ itself. Take $`d\lt u`$ with equal time signatures from window $j+1$. Set $`p_{j+1}=i`$ and use $a,d,u$ for its unused index, auxiliary time and birth. The previous birth precedes the whole window. By the signature test the new completed instance gives **exactly the same previous answers**. No other row's function changes.
3. When $j\lt k$, answer the next $b$ probes with this instance. The tree may choose them one at a time, knowing every earlier response. Discard from consideration the at most $b$ rows heavy before this batch, the fewer than $b$ light rows in which the chosen column was bad, the at most $b$ rows touched by this batch, and the $`2(j+1)\le b`$ active or reserved positions. The others remain light and have unchanged signatures in their own rows. The class of the new parent there still has more than $2k+3$ members. This leaves at least $n-4b\ge b$ available rows for the next step.

At $j=k$ use just the first two steps. Stopping without this last addition gives colour $k\bmod 2$. Making the addition gives $`(k+1)\bmod 2`$. Both completions are source-valid and have exactly one other endpoint, and they give identical answers to every probe. They also agree with every earlier prefix of this transcript. One may pad an early stop with ignored probes. This proves a depth strictly greater than $`kb=n\log_2(n)/16`$. The batches limit how often the adversary changes the completion. They impose no round restriction on the tree.

## Length and ceiling

The family uses $m=6n+4$. For every sufficiently large requested length choose the largest $`n=4^k`$ that fits and set every extra output of both maps to zero, leaving the old coordinates unchanged. All mutual edges then have zero padding at both ends. Arbitrary padded probes reveal just a fixed zero or an original bit. Since the next scale is four times larger in $n$, this gives the lower bound for all sufficiently large $m$. A [separate two-row argument](family.md#an-independent-fixed-list-lower-bound) gives $`n\lceil\log_2(n-1)\rceil`$ for fixed lists already on chains of length one or two.

For comparison, any two distinct Boolean functions each depending on at most $K$ coordinates differ on some assignment to at most $2K$ coordinates. A family of $`O_K(\log(m+1))`$ masks can cover every such assignment. A fixed assignment on at most $2K$ bits has probability at most $`(1-2^{-2K})^q`$ to be missed in $q$ independent uniform masks, and there are at most $`\sum_{i=0}^{2K}\binom mi 2^i`$ assignments to cover. This proves existence of one fixed list before the input. See [Bshouty and Costa, v1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6) for the universal-set argument. Applying these masks to every one of the $2m$ output coordinates gives the matching deterministic nonadaptive ceiling. Equal transcripts imply identical maps and therefore the same forced colour on promise. No cost of evaluating a leaf label is included.

Thus single-bit depth reaches the information ceiling at fixed locality. In particular the gap left by [bit-access](../bit-access/access.md#consequences-for-the-full-promise) at `17772ebda14ba30a4e0bccdc0f7b4d987c61187a` closes also at locality six by inclusion. Its public evaluation order was a special restriction. Here the rows with a matching data signature and the time pairs can be chosen after the prior probes. An implementation reading the whole binary description can still read every bit within linear input cost.

## Stronger probe used in the formal proof

[Adaptive.lean](Adaptive.lean) proves `HiddenRows.sharp` for all $k\ge11$, including the scale inequalities. It numbers ordinary rows from zero through $n-1$ and uses $n$ for the seed. At a row a query may specify three independent Boolean masks $A,B,G$. An inactive row returns two zeros. On a row with parent $p$, unused index $a$, and auxiliary and activation times $d,u$, the response is

```math
\bigl((A(p)\oplus A(a))G(u),\ B(d)\oplus B(u)\bigr).
```

For a successor data probe use the supplied data including the seed for $A$ and the preceding clock bits for $G$. The first response bit is the requested bit. For a predecessor data probe use the following clock bits for $B$. AND the supplied current bit with the complement of the second reply. All other output probes can be answered from the probe string alone. This simulation is pointwise, so arbitrary strings and adaptive addresses are allowed. The two bits in the formal reply charge one test to their row and contribute at most one bit each to the two signatures. The proof above still applies.

The recursive predicate `survives` permits the adversary to replace its current legal completion at each probe while keeping every logged reply equal. At depth zero it requires a second legal completion with the opposite length parity. This is enough for a lower bound on ordinary trees because every answer used to choose a later query is unchanged in both final completions. The graph semantics are specified separately in [family.md](family.md) at `be22640864be1959c9e475858a4ce2b97db067ec`.
